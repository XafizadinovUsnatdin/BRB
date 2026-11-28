import math
import os
import re
import time
from dataclasses import dataclass

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from database.db import open_connection
from database.tender_evidences import (
    ensure_search_schema,
    has_embedding_vector_column,
    sync_missing_summaries,
)
from embedding.embed import (
    get_document_embeddings,
    get_embedding_metadata,
    get_query_embedding,
)
from embedding.vector_utils import EMBEDDING_DIM, decode_embedding, embedding_to_vector_literal
from search.reranker import RERANKER_WEIGHT, apply_reranker
from search.specs import compact_specs, extract_specs


TRUE_VALUES = {"1", "true", "yes", "on"}


def _env_bool(name: str, default: str = "false") -> bool:
    return os.getenv(name, default).strip().lower() in TRUE_VALUES


SEARCH_SYNC_SUMMARIES_ON_QUERY = _env_bool("SEARCH_SYNC_SUMMARIES_ON_QUERY", "false")
SEARCH_SYNC_SUMMARIES_LIMIT = int(os.getenv("SEARCH_SYNC_SUMMARIES_LIMIT", "100"))
SEARCH_SYNC_INTERVAL_SECONDS = int(os.getenv("SEARCH_SYNC_INTERVAL_SECONDS", "60"))
SEMANTIC_ON_THE_FLY_RERANK = _env_bool("SEMANTIC_ON_THE_FLY_RERANK", "false")
SEMANTIC_VECTOR_READY_TTL_SECONDS = int(os.getenv("SEMANTIC_VECTOR_READY_TTL_SECONDS", "60"))

_LAST_SUMMARY_SYNC_AT = 0.0
_VECTOR_READY_CACHE = {"checked_at": 0.0, "ready": False}


STOPWORDS = {
    "menga",
    "shu",
    "kerak",
    "haqida",
    "uchun",
    "bilan",
    "turi",
    "turlari",
    "turlarini",
    "turlarining",
    "model",
    "modeli",
    "modellari",
    "xarakter",
    "xarakteristika",
    "xarakteristikasi",
    "характеристика",
    "характеристики",
    "нужно",
    "надо",
    "для",
    "про",
    "the",
    "and",
    "for",
    "with",
}


@dataclass
class SearchResult:
    id: int
    summary: str
    deal_cost: float | None
    currency: str | None
    region: str | None
    customer_name: str | None
    provider_name: str | None
    deal_date: str | None
    procedure_type: str | None
    score: float
    source_url: str | None
    product_name: str | None
    category_name: str | None
    extracted_specs: dict
    evidence_snippet: str


def _cosine_similarity(left, right) -> float:
    left_norm = math.sqrt(sum(item * item for item in left))
    right_norm = math.sqrt(sum(item * item for item in right))
    if not left_norm or not right_norm:
        return 0.0
    dot_product = sum(left_item * right_item for left_item, right_item in zip(left, right))
    return dot_product / (left_norm * right_norm)


def _fetch_vector_candidates(conn, query_vector: str, candidate_limit: int):
    metadata = get_embedding_metadata()
    return conn.execute(text("""
        SELECT
            id,
            summary,
            deal_cost,
            currency,
            region,
            customer_name,
            provider_name,
            deal_date,
            procedure_type,
            source_url,
            product_name,
            category_name,
            embedding,
            embedding_provider,
            embedding_model,
            embedding_dim,
            embedding_version,
            1 - (embedding_vector <=> CAST(:query_vector AS vector)) AS semantic_score,
            0.0 AS lexical_score
        FROM public.tender_evidences
        WHERE embedding_vector IS NOT NULL
          AND embedding_provider = :provider
          AND embedding_model = :model
          AND embedding_version = :version
          AND embedding_dim = :dim
          AND COALESCE(NULLIF(summary, ''), '') <> ''
        ORDER BY embedding_vector <=> CAST(:query_vector AS vector)
        LIMIT :candidate_limit
    """), {
        "query_vector": query_vector,
        "candidate_limit": candidate_limit,
        "provider": metadata["provider"],
        "model": metadata["model"],
        "version": metadata["version"],
        "dim": EMBEDDING_DIM,
    }).fetchall()


def _extract_keywords(query: str) -> list[str]:
    tokens = re.findall(r"[\w-]{2,}", query.lower(), flags=re.UNICODE)
    keywords = []
    seen = set()

    for token in tokens:
        variants = [token]
        for suffix in ("larning", "larini", "larning", "ning", "lari", "larni", "lar", "ini", "ni"):
            if token.endswith(suffix) and len(token) > len(suffix) + 3:
                variants.append(token[:-len(suffix)])

        if "-" in token:
            variants.extend([token.replace("-", " "), token.replace("-", "")])
        for variant in variants:
            if variant in STOPWORDS or len(variant) < 3:
                continue
            if variant.startswith("tur") or variant.startswith("xarakter"):
                continue
            if variant not in seen:
                keywords.append(variant)
                seen.add(variant)

    return keywords[:12]


def _wants_specifications(query: str) -> bool:
    lowered = query.lower()
    return any(
        marker in lowered
        for marker in [
            "xarakter",
            "характер",
            "spec",
            "spetsifik",
            "texnik",
            "техник",
            "turi",
            "turlari",
            "model",
        ]
    )


def _specification_boost(row, query_terms: list[str]) -> float:
    specs = compact_specs(extract_specs(
        row.get("summary") or "",
        row.get("product_name"),
        row.get("category_name"),
        query_terms=query_terms,
    ))
    matches = len(specs.get("models", [])) + len(specs.get("technical_values", []))
    return min(matches * 0.04, 0.28)


def _evidence_snippet(summary: str, specs: dict, max_chars: int = 700) -> str:
    evidence_lines = specs.get("evidence_lines") or []
    if evidence_lines:
        return " | ".join(evidence_lines)[:max_chars]
    return (summary or "")[:max_chars]


def _fetch_keyword_candidates(conn, query: str, candidate_limit: int):
    keywords = _extract_keywords(query)
    if not keywords:
        return []

    params = {"candidate_limit": candidate_limit}
    conditions = []
    score_parts = []
    for index, keyword in enumerate(keywords):
        param_name = f"keyword_{index}"
        params[param_name] = f"%{keyword}%"
        match_expr = (
            f"(summary ILIKE :{param_name} "
            f"OR product_name ILIKE :{param_name} "
            f"OR category_name ILIKE :{param_name})"
        )
        conditions.append(match_expr)
        score_parts.append(f"CASE WHEN {match_expr} THEN 1 ELSE 0 END")

    keyword_score_sql = " + ".join(score_parts)
    where_sql = " OR ".join(conditions)

    return conn.execute(text(f"""
        SELECT
            id,
            summary,
            deal_cost,
            currency,
            region,
            customer_name,
            provider_name,
            deal_date,
            procedure_type,
            source_url,
            product_name,
            category_name,
            embedding,
            embedding_provider,
            embedding_model,
            embedding_dim,
            embedding_version,
            NULL::float AS semantic_score,
            ({keyword_score_sql})::float AS lexical_score
        FROM public.tender_evidences
        WHERE COALESCE(NULLIF(summary, ''), '') <> ''
          AND ({where_sql})
        ORDER BY lexical_score DESC, id DESC
        LIMIT :candidate_limit
    """), params).fetchall()


def _fetch_lexical_candidates(conn, query: str, candidate_limit: int):
    rows = conn.execute(text("""
        WITH ranked AS (
            SELECT
                id,
                summary,
                deal_cost,
                currency,
                region,
                customer_name,
                provider_name,
                deal_date,
                procedure_type,
                source_url,
                product_name,
                category_name,
                embedding,
                embedding_provider,
                embedding_model,
                embedding_dim,
                embedding_version,
                NULL::float AS semantic_score,
                ts_rank_cd(
                    to_tsvector('simple', summary),
                    plainto_tsquery('simple', :query)
                ) AS lexical_score
            FROM public.tender_evidences
            WHERE COALESCE(NULLIF(summary, ''), '') <> ''
              AND to_tsvector('simple', summary) @@ plainto_tsquery('simple', :query)
        )
        SELECT *
        FROM ranked
        ORDER BY lexical_score DESC, id DESC
        LIMIT :candidate_limit
    """), {
        "query": query,
        "candidate_limit": candidate_limit,
    }).fetchall()

    if rows:
        return rows

    return conn.execute(text("""
        SELECT
            id,
            summary,
            deal_cost,
            currency,
            region,
            customer_name,
            provider_name,
            deal_date,
            procedure_type,
            source_url,
            product_name,
            category_name,
            embedding,
            embedding_provider,
            embedding_model,
            embedding_dim,
            embedding_version,
            NULL::float AS semantic_score,
            0.0 AS lexical_score
        FROM public.tender_evidences
        WHERE COALESCE(NULLIF(summary, ''), '') <> ''
          AND summary ILIKE :query_like
        ORDER BY id DESC
        LIMIT :candidate_limit
    """), {
        "query_like": f"%{query.strip()}%",
        "candidate_limit": candidate_limit,
    }).fetchall()


def _merge_candidate_rows(*row_groups):
    candidates = {}
    for rows in row_groups:
        for row in rows:
            data = dict(row._mapping)
            item = candidates.setdefault(row.id, {
                "id": data["id"],
                "summary": data["summary"],
                "deal_cost": data["deal_cost"],
                "currency": data.get("currency"),
                "region": data.get("region"),
                "customer_name": data.get("customer_name"),
                "provider_name": data.get("provider_name"),
                "deal_date": data.get("deal_date"),
                "procedure_type": data.get("procedure_type"),
                "source_url": data["source_url"],
                "product_name": data["product_name"],
                "category_name": data["category_name"],
                "embedding": data["embedding"],
                "embedding_provider": data.get("embedding_provider"),
                "embedding_model": data.get("embedding_model"),
                "embedding_dim": data.get("embedding_dim"),
                "embedding_version": data.get("embedding_version"),
                "semantic_score": None,
                "lexical_score": 0.0,
            })

            semantic_score = data.get("semantic_score")
            if semantic_score is not None:
                semantic_score = float(semantic_score)
                if item["semantic_score"] is None:
                    item["semantic_score"] = semantic_score
                else:
                    item["semantic_score"] = max(item["semantic_score"], semantic_score)

            lexical_score = float(data.get("lexical_score") or 0.0)
            item["lexical_score"] = max(item["lexical_score"], lexical_score)

    return list(candidates.values())


def _has_current_embedding(row, metadata: dict) -> bool:
    return (
        row.get("embedding") is not None
        and row.get("embedding_provider") == metadata["provider"]
        and row.get("embedding_model") == metadata["model"]
        and row.get("embedding_version") == metadata["version"]
        and row.get("embedding_dim") == EMBEDDING_DIM
    )


def _fill_missing_semantic_scores(candidate_rows, query_embedding) -> None:
    metadata = get_embedding_metadata()
    rerank_rows = []
    rerank_indexes = []

    for index, row in enumerate(candidate_rows):
        if row["semantic_score"] is not None:
            continue

        stored_embedding = None
        if _has_current_embedding(row, metadata):
            stored_embedding = decode_embedding(row["embedding"])
            if stored_embedding is not None and len(stored_embedding) == len(query_embedding):
                row["semantic_score"] = _cosine_similarity(query_embedding, stored_embedding)
                continue

        rerank_rows.append(row)
        rerank_indexes.append(index)

    if not rerank_rows:
        return

    try:
        document_embeddings = get_document_embeddings([row["summary"] for row in rerank_rows])
    except Exception:
        return

    for index, document_embedding in zip(rerank_indexes, document_embeddings):
        if len(document_embedding) == len(query_embedding):
            candidate_rows[index]["semantic_score"] = _cosine_similarity(
                query_embedding,
                document_embedding,
            )


def _safe_query_embedding(query: str):
    try:
        return get_query_embedding(query)
    except Exception:
        return None


def _maybe_sync_missing_summaries(conn) -> None:
    global _LAST_SUMMARY_SYNC_AT
    if not SEARCH_SYNC_SUMMARIES_ON_QUERY:
        return

    now = time.monotonic()
    if now - _LAST_SUMMARY_SYNC_AT < SEARCH_SYNC_INTERVAL_SECONDS:
        return

    sync_missing_summaries(conn, limit=SEARCH_SYNC_SUMMARIES_LIMIT)
    _LAST_SUMMARY_SYNC_AT = now


def _has_ready_embedding_vectors(conn) -> bool:
    now = time.monotonic()
    if now - _VECTOR_READY_CACHE["checked_at"] < SEMANTIC_VECTOR_READY_TTL_SECONDS:
        return bool(_VECTOR_READY_CACHE["ready"])

    ready = False
    if has_embedding_vector_column(conn):
        metadata = get_embedding_metadata()
        try:
            ready = bool(conn.execute(text("""
                SELECT EXISTS (
                    SELECT 1
                    FROM public.tender_evidences
                    WHERE embedding_vector IS NOT NULL
                      AND embedding_provider = :provider
                      AND embedding_model = :model
                      AND embedding_version = :version
                      AND embedding_dim = :dim
                    LIMIT 1
                )
            """), {
                "provider": metadata["provider"],
                "model": metadata["model"],
                "version": metadata["version"],
                "dim": EMBEDDING_DIM,
            }).scalar())
        except SQLAlchemyError:
            conn.rollback()
            ready = False

    _VECTOR_READY_CACHE["checked_at"] = now
    _VECTOR_READY_CACHE["ready"] = ready
    return ready


def search(query: str, limit: int = 5, candidate_limit: int = 80):
    cleaned_query = query.strip()
    if not cleaned_query:
        return []

    with open_connection() as conn:
        ensure_search_schema(conn)
        _maybe_sync_missing_summaries(conn)
        vector_ready = _has_ready_embedding_vectors(conn)
        query_embedding = None
        vector_rows = []

        if vector_ready:
            query_embedding = _safe_query_embedding(cleaned_query)
            if query_embedding is not None:
                try:
                    vector_rows = _fetch_vector_candidates(
                        conn,
                        embedding_to_vector_literal(query_embedding),
                        candidate_limit,
                    )
                except SQLAlchemyError:
                    conn.rollback()
                    vector_rows = []

        lexical_rows = _fetch_lexical_candidates(conn, cleaned_query, candidate_limit)
        keyword_rows = _fetch_keyword_candidates(conn, cleaned_query, candidate_limit)
        candidate_rows = _merge_candidate_rows(vector_rows, lexical_rows, keyword_rows)

    if not candidate_rows:
        return []

    if SEMANTIC_ON_THE_FLY_RERANK:
        if query_embedding is None and any(row["embedding"] is not None for row in candidate_rows):
            query_embedding = _safe_query_embedding(cleaned_query)
        if query_embedding is not None:
            _fill_missing_semantic_scores(candidate_rows, query_embedding)
    apply_reranker(cleaned_query, candidate_rows)

    wants_specifications = _wants_specifications(cleaned_query)
    query_terms = _extract_keywords(cleaned_query)
    ranked_results = []
    for row in candidate_rows:
        lexical_score = float(row["lexical_score"] or 0.0)
        semantic_score = row["semantic_score"]
        final_score = lexical_score

        if semantic_score is not None:
            final_score = (semantic_score * 0.85) + (lexical_score * 0.15)
        if row.get("rerank_score") is not None:
            final_score = (final_score * (1 - RERANKER_WEIGHT)) + (
                float(row["rerank_score"]) * RERANKER_WEIGHT
            )
        if wants_specifications:
            final_score += _specification_boost(row, query_terms)

        specs = compact_specs(extract_specs(
            row["summary"],
            row["product_name"],
            row["category_name"],
            query_terms=query_terms,
        ))

        ranked_results.append(SearchResult(
            id=row["id"],
            summary=row["summary"],
            deal_cost=row["deal_cost"],
            currency=row["currency"],
            region=row["region"],
            customer_name=row["customer_name"],
            provider_name=row["provider_name"],
            deal_date=row["deal_date"],
            procedure_type=row["procedure_type"],
            score=final_score,
            source_url=row["source_url"],
            product_name=row["product_name"],
            category_name=row["category_name"],
            extracted_specs=specs,
            evidence_snippet=_evidence_snippet(row["summary"], specs),
        ))

    ranked_results.sort(key=lambda item: item.score, reverse=True)
    return ranked_results[:limit]
