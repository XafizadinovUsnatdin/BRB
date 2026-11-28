import json
import os
import time

from sqlalchemy import text

from database.db import open_connection
from database.tender_evidences import (
    ensure_search_schema,
    has_embedding_vector_column,
    sync_missing_summaries,
)
from embedding.embed import get_document_embeddings, get_embedding_metadata
from embedding.vector_utils import EMBEDDING_DIM, embedding_to_vector_literal


EMBEDDING_BATCH_SIZE = int(os.getenv("EMBEDDING_BATCH_SIZE", "500"))
SUMMARY_SYNC_BATCH_SIZE = int(
    os.getenv("SUMMARY_SYNC_BATCH_SIZE", str(EMBEDDING_BATCH_SIZE))
)
EMBEDDING_IDLE_SLEEP_SECONDS = float(os.getenv("EMBEDDING_IDLE_SLEEP_SECONDS", "3"))
EMBEDDING_BUSY_SLEEP_SECONDS = float(os.getenv("EMBEDDING_BUSY_SLEEP_SECONDS", "0.2"))


def process():
    with open_connection() as conn:
        ensure_search_schema(conn)
        sync_missing_summaries(conn, limit=SUMMARY_SYNC_BATCH_SIZE)

        rows = conn.execute(text("""
            SELECT id, summary
            FROM public.tender_evidences
            WHERE COALESCE(NULLIF(summary, ''), '') <> ''
              AND embedding IS NULL
            ORDER BY id
            LIMIT :batch_size
        """), {
            "batch_size": EMBEDDING_BATCH_SIZE
        }).fetchall()

        if not rows:
            return 0

        vector_ready = has_embedding_vector_column(conn)
        metadata = get_embedding_metadata()
        embeddings = get_document_embeddings([row.summary for row in rows])
        updates = []
        for row, emb in zip(rows, embeddings):
            update = {
                "emb": json.dumps(emb),
                "id": row.id,
                "embedding_provider": metadata["provider"],
                "embedding_model": metadata["model"],
                "embedding_version": metadata["version"],
                "embedding_dim": EMBEDDING_DIM,
            }
            if vector_ready:
                update["emb_vector"] = embedding_to_vector_literal(emb)
            updates.append(update)

        if vector_ready:
            conn.execute(text("""
                UPDATE public.tender_evidences
                SET embedding = CAST(:emb AS jsonb),
                    embedding_vector = CAST(:emb_vector AS vector),
                    embedding_provider = :embedding_provider,
                    embedding_model = :embedding_model,
                    embedding_dim = :embedding_dim,
                    embedding_version = :embedding_version
                WHERE id = :id
            """), updates)
        else:
            conn.execute(text("""
                UPDATE public.tender_evidences
                SET embedding = CAST(:emb AS jsonb),
                    embedding_provider = :embedding_provider,
                    embedding_model = :embedding_model,
                    embedding_dim = :embedding_dim,
                    embedding_version = :embedding_version
                WHERE id = :id
            """), updates)

        conn.commit()
        return len(updates)

if __name__ == "__main__":

    print("Embedding worker started...")

    while True:
        try:
            processed = process()
        except RuntimeError as exc:
            raise SystemExit(str(exc))
        time.sleep(
            EMBEDDING_BUSY_SLEEP_SECONDS if processed else EMBEDDING_IDLE_SLEEP_SECONDS
        )
