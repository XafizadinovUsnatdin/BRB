import json
import os

from sqlalchemy import text

from database.db import open_connection
from database.tender_evidences import (
    ensure_search_schema,
    ensure_vector_index,
    has_embedding_vector_column,
    refresh_summaries,
    sync_missing_summaries,
)
from embedding.embed import get_document_embeddings, get_embedding_metadata
from embedding.vector_utils import EMBEDDING_DIM, embedding_to_vector_literal


BATCH_SIZE = int(os.getenv("PGVECTOR_MIGRATION_BATCH_SIZE", "1000"))
DROP_INDEX_BEFORE_REBUILD = (
    os.getenv("PGVECTOR_DROP_INDEX_BEFORE_REBUILD", "true").strip().lower()
    in {"1", "true", "yes"}
)


def _embedding_length_sql(column_name: str = "embedding") -> str:
    return (
        f"CASE WHEN jsonb_typeof({column_name}) = 'array' "
        f"THEN jsonb_array_length({column_name}) END"
    )


def _current_metadata_params() -> dict:
    metadata = get_embedding_metadata()
    return {
        "embedding_provider": metadata["provider"],
        "embedding_model": metadata["model"],
        "embedding_version": metadata["version"],
        "embedding_dim": EMBEDDING_DIM,
    }


def _is_current_embedding_sql() -> str:
    return f"""
        embedding IS NOT NULL
        AND {_embedding_length_sql()} IS NOT DISTINCT FROM :embedding_dim
        AND embedding_provider IS NOT DISTINCT FROM :embedding_provider
        AND embedding_model IS NOT DISTINCT FROM :embedding_model
        AND embedding_dim IS NOT DISTINCT FROM :embedding_dim
        AND embedding_version IS NOT DISTINCT FROM :embedding_version
    """


def _needs_repair_sql() -> str:
    return f"""
        embedding IS NULL
        OR {_embedding_length_sql()} IS DISTINCT FROM :embedding_dim
        OR embedding_provider IS DISTINCT FROM :embedding_provider
        OR embedding_model IS DISTINCT FROM :embedding_model
        OR embedding_dim IS DISTINCT FROM :embedding_dim
        OR embedding_version IS DISTINCT FROM :embedding_version
    """


def _count_rows_needing_repair(conn) -> int:
    return conn.execute(text(f"""
        SELECT COUNT(*)
        FROM public.tender_evidences
        WHERE COALESCE(NULLIF(summary, ''), '') <> ''
          AND {_needs_repair_sql()}
    """), _current_metadata_params()).scalar() or 0


def _drop_vector_index(conn) -> None:
    conn.execute(text("""
        DROP INDEX IF EXISTS public.tender_evidences_embedding_vector_hnsw_idx
    """))
    conn.commit()


def _repair_stale_embeddings(conn) -> int:
    rows = conn.execute(text(f"""
        SELECT id, summary
        FROM public.tender_evidences
        WHERE COALESCE(NULLIF(summary, ''), '') <> ''
          AND {_needs_repair_sql()}
        ORDER BY id
        LIMIT :batch_size
    """), {
        **_current_metadata_params(),
        "batch_size": BATCH_SIZE,
    }).fetchall()

    if not rows:
        return 0

    metadata = get_embedding_metadata()
    embeddings = get_document_embeddings([row.summary for row in rows])
    updates = []
    for row, embedding in zip(rows, embeddings):
        updates.append({
            "id": row.id,
            "embedding": json.dumps(embedding),
            "embedding_vector": embedding_to_vector_literal(embedding),
            "embedding_provider": metadata["provider"],
            "embedding_model": metadata["model"],
            "embedding_version": metadata["version"],
            "embedding_dim": EMBEDDING_DIM,
        })

    conn.execute(text("""
        UPDATE public.tender_evidences
        SET embedding = CAST(:embedding AS jsonb),
            embedding_vector = CAST(:embedding_vector AS vector),
            embedding_provider = :embedding_provider,
            embedding_model = :embedding_model,
            embedding_dim = :embedding_dim,
            embedding_version = :embedding_version
        WHERE id = :id
    """), updates)
    conn.commit()
    return len(updates)


def _backfill_vector_column(conn) -> int:
    rows = conn.execute(text(f"""
        SELECT id, embedding
        FROM public.tender_evidences
        WHERE {_is_current_embedding_sql()}
          AND embedding_vector IS NULL
        ORDER BY id
        LIMIT :batch_size
    """), {
        **_current_metadata_params(),
        "batch_size": BATCH_SIZE,
    }).fetchall()

    if not rows:
        return 0

    updates = [
        {
            "id": row.id,
            "embedding_vector": embedding_to_vector_literal(row.embedding),
        }
        for row in rows
    ]

    conn.execute(text("""
        UPDATE public.tender_evidences
        SET embedding_vector = CAST(:embedding_vector AS vector)
        WHERE id = :id
    """), updates)
    conn.commit()
    return len(updates)


def _print_stats(conn, label: str) -> None:
    stats = conn.execute(text(f"""
        SELECT
            COUNT(*) AS total_rows,
            COUNT(*) FILTER (WHERE COALESCE(NULLIF(summary, ''), '') <> '') AS rows_with_summary,
            COUNT(*) FILTER (WHERE embedding IS NOT NULL) AS rows_with_embedding,
            COUNT(*) FILTER (
                WHERE {_is_current_embedding_sql()}
            ) AS rows_with_valid_embedding,
            COUNT(*) FILTER (WHERE embedding_vector IS NOT NULL) AS rows_with_embedding_vector
        FROM public.tender_evidences
    """), _current_metadata_params()).mappings().one()

    print(label)
    for key, value in stats.items():
        print(f"{key}={value}")


def main() -> None:
    with open_connection() as conn:
        ensure_search_schema(conn)
        if not has_embedding_vector_column(conn):
            raise RuntimeError(
                "pgvector is not ready. Install the PostgreSQL vector extension first."
            )

        sync_missing_summaries(conn, limit=None)
        _print_stats(conn, "before")

        stale_count = _count_rows_needing_repair(conn)
        print(f"rows_needing_repair={stale_count}", flush=True)
        if stale_count and DROP_INDEX_BEFORE_REBUILD:
            _drop_vector_index(conn)
        if stale_count:
            refreshed = refresh_summaries(conn, limit=None)
            print(f"refreshed_summaries={refreshed}", flush=True)

        repaired_total = 0
        while True:
            repaired = _repair_stale_embeddings(conn)
            if not repaired:
                break
            repaired_total += repaired
            print(f"repaired_embeddings={repaired_total}", flush=True)

        vector_total = 0
        while True:
            backfilled = _backfill_vector_column(conn)
            if not backfilled:
                break
            vector_total += backfilled
            print(f"backfilled_vectors={vector_total}", flush=True)

        ensure_vector_index(conn)
        _print_stats(conn, "after")


if __name__ == "__main__":
    main()
