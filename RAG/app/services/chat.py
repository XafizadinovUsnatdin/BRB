from __future__ import annotations

import json
import os
import re
from typing import Any

# Avoid OpenBLAS thread allocation issues on some Windows setups.
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

import httpx
import numpy as np
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.config import get_settings

# Lightweight stopword set for Uzbek/Russian/English queries.
_STOPWORDS = {
    "brb",
    "bank",
    "banka",
    "банк",
    "банка",
    "nima",
    "qanday",
    "qayerda",
    "qayerdan",
    "qaysi",
    "qancha",
    "necha",
    "bormi",
    "bor",
    "haqida",
    "uchun",
    "bilan",
    "menga",
    "men",
    "siz",
    "iltimos",
    "shartlari",
    "sharti",
    "qoidalari",
    "qoidasi",
    "sayt",
    "please",
    "what",
    "how",
    "where",
    "is",
    "are",
    "the",
    "a",
    "an",
    "когда",
    "где",
    "как",
    "какой",
    "какая",
    "какие",
    "что",
    "это",
    "про",
    "ли",
    "есть",
    "узнать",
    "можно",
    "пожалуйста",
}

SYSTEM_PROMPT = (
    "You are a strict factual assistant for the BRB Bank knowledge base.\n"
    "RULES:\n"
    "1. Answer ONLY using the provided CONTEXT. Never use outside knowledge.\n"
    "2. If the context lacks information, say: 'Информация не найдена в базе знаний.'\n"
    "3. Do NOT invent or assume information not present in the context.\n"
    "4. Respond in the language the user wrote in.\n"
    "5. Use plain text only. No markdown formatting.\n"
    "6. Keep your answer concise and factual."
)


def retrieve_chunks(
    session: Session,
    question: str,
    query_embedding: list[float] | None,
    top_k: int | None = None,
) -> list[dict]:
    settings = get_settings()
    top_k = top_k or settings.RAG_TOP_K
    threshold = settings.RAG_SIMILARITY_THRESHOLD
    max_per_url = max(1, int(getattr(settings, "RAG_MAX_CHUNKS_PER_URL", 2)))

    boosted = _retrieve_boosted(session, question, query_embedding=query_embedding, limit=3)

    lexical = _retrieve_lexical(session, question, limit=min(50, top_k * 6))
    if query_embedding is None:
        items = _dedupe_by_chunk_id(boosted + lexical)
        items = _cap_per_url(items, cap=max_per_url)
        return items[:top_k]

    dense = _retrieve_embedding_python(
        session,
        question=question,
        query_embedding=query_embedding,
        top_k=min(50, top_k * 6),
        threshold=threshold,
    )
    fused = _rrf_fuse(dense, lexical, top_k=top_k * 3)
    items = _dedupe_by_chunk_id(boosted + fused)
    items = _cap_per_url(items, cap=max_per_url)
    return items[:top_k]


def _dedupe_by_chunk_id(items: list[dict]) -> list[dict]:
    seen: set[int] = set()
    out: list[dict] = []
    for it in items:
        try:
            cid = int(it.get("chunk_id"))
        except Exception:
            continue
        if cid in seen:
            continue
        seen.add(cid)
        out.append(it)
    return out


def _cap_per_url(items: list[dict], cap: int) -> list[dict]:
    cap = max(1, int(cap))
    per: dict[str, int] = {}
    out: list[dict] = []
    for it in items:
        url = str(it.get("url") or "").strip()
        if not url:
            url = f"content:{it.get('content_id')}"
        n = per.get(url, 0) + 1
        per[url] = n
        if n > cap:
            continue
        out.append(it)
    return out


def _is_contact_question(question: str) -> bool:
    q = (question or "").lower()
    needles = (
        "telefon",
        "телефон",
        "контакт",
        "kontakt",
        "aloqa",
        "bog'lan",
        "boglan",
        "manzil",
        "адрес",
        "pochta",
        "почта",
        "email",
        "e-mail",
        "fax",
        "факс",
        "mfo",
        "мфо",
        "inn",
        "инн",
        "swift",
    )
    return any(n in q for n in needles)


def _retrieve_boosted(
    session: Session,
    question: str,
    query_embedding: list[float] | None,
    limit: int,
) -> list[dict]:
    # Heuristic shortcut for common BRB Bank questions.
    # Helps when embeddings are cross-lingual-noisy (e.g., Uzbek question -> RU contacts page).
    if not _is_contact_question(question):
        return []

    prefer_uz = not _has_cyrillic(question)
    prefer_pattern = "%/boglanish%" if prefer_uz else "%/ru/kontakty%"

    rows = session.execute(
        text(
            """
            SELECT
                ch.id,
                ch.content_id,
                ch.chunk_text,
                c.title,
                c.url,
                ch.embedding
            FROM wde.lv_content_chunks ch
            JOIN wde.lv_extracted_content c ON c.id = ch.content_id
            WHERE c.url ILIKE :pat
            ORDER BY ch.id ASC
            LIMIT :lim
            """
        ),
        {"pat": prefer_pattern, "lim": max(1, int(limit))},
    ).fetchall()

    if not rows:
        rows = session.execute(
            text(
                """
                SELECT
                    ch.id,
                    ch.content_id,
                    ch.chunk_text,
                    c.title,
                    c.url,
                    ch.embedding
                FROM wde.lv_content_chunks ch
                JOIN wde.lv_extracted_content c ON c.id = ch.content_id
                WHERE (
                    c.url ILIKE '%/ru/kontakty%'
                    OR c.url ILIKE '%/boglanish%'
                )
                ORDER BY ch.id ASC
                LIMIT :lim
                """
            ),
            {"lim": max(1, int(limit))},
        ).fetchall()

    boosted: list[dict] = []
    for r in rows:
        sim = 0.0
        if query_embedding is not None:
            sim = _cosine_similarity_from_json(query_embedding, r[5])
        boosted.append(
            {
                "chunk_id": r[0],
                "content_id": r[1],
                "chunk_text": r[2],
                "title": r[3],
                "url": r[4],
                "similarity": sim,
            }
        )
    return boosted


def _has_cyrillic(text: str) -> bool:
    return bool(re.search(r"[А-Яа-яЁё]", text or ""))


def _cosine_similarity_from_json(query_embedding: list[float], embedding_json: str | None) -> float:
    if not embedding_json:
        return 0.0
    try:
        q = np.asarray(query_embedding, dtype=np.float32)
        v = np.asarray(json.loads(embedding_json), dtype=np.float32)
        qn = float(np.linalg.norm(q))
        vn = float(np.linalg.norm(v))
        if qn == 0.0 or vn == 0.0:
            return 0.0
        return float(np.dot(q, v) / (qn * vn + 1e-8))
    except Exception:
        return 0.0


def _retrieve_embedding_python(
    session: Session,
    question: str,
    query_embedding: list[float],
    top_k: int,
    threshold: float,
) -> list[dict]:
    q = np.asarray(query_embedding, dtype=np.float32)
    qn = float(np.linalg.norm(q))
    if qn == 0.0:
        return _retrieve_lexical(session, question, limit=top_k)

    sql = text(
        """
        SELECT
            ch.id,
            ch.content_id,
            ch.chunk_text,
            c.title,
            c.url,
            ch.embedding
        FROM wde.lv_content_chunks ch
        JOIN wde.lv_extracted_content c ON c.id = ch.content_id
        WHERE ch.embedding IS NOT NULL
          AND c.url NOT ILIKE '%/saytning-xaritasi%'
          AND c.url NOT ILIKE '%/ru/karta-saita%'
        """
    )

    rows = session.execute(sql).fetchall()
    scored: list[dict[str, Any]] = []
    for r in rows:
        emb_raw = r[5]
        if not emb_raw:
            continue
        try:
            vec_list = json.loads(emb_raw)
            v = np.asarray(vec_list, dtype=np.float32)
            vn = float(np.linalg.norm(v))
            if vn == 0.0:
                continue
            sim = float(np.dot(q, v) / (qn * vn + 1e-8))
        except Exception:
            continue

        if sim < threshold:
            continue
        scored.append(
            {
                "chunk_id": r[0],
                "content_id": r[1],
                "chunk_text": r[2],
                "title": r[3],
                "url": r[4],
                "similarity": sim,
            }
        )

    scored.sort(key=lambda x: x["similarity"], reverse=True)
    return scored[:top_k]


def _retrieve_lexical(session: Session, question: str, limit: int) -> list[dict]:
    tokens = [t.lower() for t in re.findall(r"[\w\-']{2,}", question)]
    tokens = [t.strip("-'") for t in tokens]
    tokens = [t for t in tokens if t and t not in _STOPWORDS]
    tokens = list(dict.fromkeys(tokens))[:12]
    if not tokens:
        return []

    per_token_where = [
        f"(ch.chunk_text ILIKE :t{i} OR c.title ILIKE :t{i} OR c.url ILIKE :t{i})"
        for i in range(len(tokens))
    ]
    clauses = " OR ".join(per_token_where)

    score_parts: list[str] = []
    for i in range(len(tokens)):
        score_parts.append(f"(ch.chunk_text ILIKE :t{i})::int * 2")
        score_parts.append(f"(c.title ILIKE :t{i})::int * 3")
        score_parts.append(f"(c.url ILIKE :t{i})::int * 4")
    score_expr = " + ".join(score_parts) if score_parts else "0"

    sql = text(
        f"""
        SELECT
            ch.id,
            ch.content_id,
            ch.chunk_text,
            c.title,
            c.url,
            ({score_expr}) AS lexical_score
        FROM wde.lv_content_chunks ch
        JOIN wde.lv_extracted_content c ON c.id = ch.content_id
        WHERE ({clauses})
          AND c.url NOT ILIKE '%/saytning-xaritasi%'
          AND c.url NOT ILIKE '%/ru/karta-saita%'
        ORDER BY lexical_score DESC, ch.id ASC
        LIMIT :lim
        """
    )
    params: dict[str, Any] = {f"t{i}": f"%{tokens[i]}%" for i in range(len(tokens))}
    params["lim"] = limit

    rows = session.execute(sql, params).fetchall()
    return [
        {
            "chunk_id": r[0],
            "content_id": r[1],
            "chunk_text": r[2],
            "title": r[3],
            "url": r[4],
            "similarity": 0.0,
            "lexical_score": int(r[5]) if r[5] is not None else 0,
        }
        for r in rows
    ]


def _rrf_fuse(dense: list[dict], lexical: list[dict], top_k: int) -> list[dict]:
    # Reciprocal Rank Fusion: score(d) = Σ 1/(k + rank) across retrievers.
    k = 60
    scored: dict[int, dict[str, Any]] = {}

    def _add(items: list[dict], key: str) -> None:
        for rank, item in enumerate(items, start=1):
            cid = int(item["chunk_id"])
            base = scored.get(cid)
            if base is None:
                base = dict(item)
                base["_rrf_score"] = 0.0
                scored[cid] = base
            base["_rrf_score"] += 1.0 / (k + rank)
            # Keep best similarity if present
            if key == "dense":
                base["similarity"] = max(float(base.get("similarity") or 0.0), float(item.get("similarity") or 0.0))

    _add(dense, "dense")
    _add(lexical, "lexical")

    merged = list(scored.values())
    merged.sort(key=lambda x: float(x.get("_rrf_score") or 0.0), reverse=True)
    for m in merged:
        m.pop("_rrf_score", None)
    return merged[:top_k]


def rerank_chunks(chunks: list[dict], question: str, top_n: int | None = None) -> list[dict]:
    settings = get_settings()
    top_n = top_n or settings.RAG_RERANK_TOP
    if len(chunks) <= top_n:
        return chunks

    mode = (settings.RAG_RERANK_MODE or "heuristic").lower().strip()
    if mode == "llm":
        documents: list[str] = []
        for i, c in enumerate(chunks):
            preview = (c.get("chunk_text") or "")[:500].replace("\n", " ")
            documents.append(f"[{i}] {preview}")

        prompt = (
            "You are a relevance judge. Given a question and document snippets, "
            "return ONLY a JSON array of the indices most relevant to the question, "
            f"ranked by relevance. Return exactly {top_n} indices.\n\n"
            f"Question: {question}\n\n"
            "Documents:\n"
            + "\n".join(documents)
            + "\n\n"
            f"Return a JSON array of {top_n} integers, e.g. [2, 0, 4]. Nothing else."
        )

        indices = _call_rerank_llm(prompt)
        if indices:
            reranked: list[dict] = []
            for idx in indices:
                if isinstance(idx, int) and 0 <= idx < len(chunks):
                    reranked.append(chunks[idx])
            if reranked:
                return reranked

        return chunks[:top_n]

    # Default: deterministic rerank based on overlap + similarity.
    tokens = [t.lower() for t in re.findall(r"[\w\-']{2,}", question or "")]
    tokens = [t.strip("-'") for t in tokens]
    tokens = [t for t in tokens if t and t not in _STOPWORDS]
    tokens = list(dict.fromkeys(tokens))[:12]

    def _score(c: dict) -> float:
        score = float(c.get("similarity") or 0.0)
        lex = c.get("lexical_score")
        if isinstance(lex, (int, float)):
            score += float(lex) / 20.0

        text_low = (c.get("chunk_text") or "").lower()
        title_low = (c.get("title") or "").lower()
        url_low = (c.get("url") or "").lower()

        if tokens:
            hits = sum(1 for t in tokens if (t in text_low or t in title_low or t in url_low))
            if hits:
                score += 0.6 * hits
            else:
                score -= 0.5

        return score

    ranked = sorted(chunks, key=_score, reverse=True)
    return ranked[:top_n]


def _call_rerank_llm(prompt: str) -> list[int] | None:
    settings = get_settings()
    try:
        resp = httpx.post(
            f"{settings.OLLAMA_URL}/api/chat",
            json={
                "model": settings.CHAT_MODEL,
                "messages": [{"role": "user", "content": prompt}],
                "stream": False,
                "options": {"temperature": 0.0, "num_predict": 256},
            },
            timeout=120,
        )
        resp.raise_for_status()
        raw = (resp.json().get("message", {}).get("content") or "").strip()
        start = raw.find("[")
        end = raw.rfind("]") + 1
        if start >= 0 and end > start:
            parsed = json.loads(raw[start:end])
            if isinstance(parsed, list):
                return parsed  # type: ignore[return-value]
    except Exception:
        return None
    return None


def build_prompt(
    chunks: list[dict],
    question: str,
    history: list[dict] | None = None,
) -> list[dict]:
    messages: list[dict] = [{"role": "system", "content": SYSTEM_PROMPT}]

    if chunks:
        context_parts = [f"[{i}] {c['chunk_text']}" for i, c in enumerate(chunks, 1)]
        context = "\n\n".join(context_parts)
        messages.append({"role": "system", "content": f"CONTEXT:\n\n{context}"})
    else:
        messages.append({"role": "system", "content": "No relevant information found in the knowledge base."})

    if history:
        messages.extend(history[-12:])

    messages.append({"role": "user", "content": question})
    return messages
