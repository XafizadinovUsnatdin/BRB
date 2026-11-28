import json

from sqlalchemy import text

from database.db import open_connection
from database.tender_evidences import (
    ensure_search_schema,
    has_embedding_vector_column,
    sync_missing_summaries,
)
from embedding.embed import get_document_embedding, get_embedding_metadata
from embedding.vector_utils import EMBEDDING_DIM, embedding_to_vector_literal

with open_connection() as conn:
    ensure_search_schema(conn)
    sync_missing_summaries(conn, limit=500)
    vector_ready = has_embedding_vector_column(conn)
    metadata = get_embedding_metadata()

    rows = conn.execute(text("""
    select id, summary
    from public.tender_evidences
    where coalesce(nullif(summary, ''), '') <> ''
      and embedding is null
    order by id
    """))

    for row in rows:
        emb = get_document_embedding(
            row.summary
        )

        if vector_ready:
            conn.execute(
                text("""
                update public.tender_evidences
                set embedding = cast(:emb as jsonb),
                    embedding_vector = cast(:emb_vector as vector),
                    embedding_provider = :embedding_provider,
                    embedding_model = :embedding_model,
                    embedding_dim = :embedding_dim,
                    embedding_version = :embedding_version
                where id=:id
                """),
                {
                    "emb": json.dumps(emb),
                    "emb_vector": embedding_to_vector_literal(emb),
                    "embedding_provider": metadata["provider"],
                    "embedding_model": metadata["model"],
                    "embedding_dim": EMBEDDING_DIM,
                    "embedding_version": metadata["version"],
                    "id": row.id
                }
            )
        else:
            conn.execute(
                text("""
                update public.tender_evidences
                set embedding = cast(:emb as jsonb),
                    embedding_provider = :embedding_provider,
                    embedding_model = :embedding_model,
                    embedding_dim = :embedding_dim,
                    embedding_version = :embedding_version
                where id=:id
                """),
                {
                    "emb": json.dumps(emb),
                    "embedding_provider": metadata["provider"],
                    "embedding_model": metadata["model"],
                    "embedding_dim": EMBEDDING_DIM,
                    "embedding_version": metadata["version"],
                    "id": row.id
                }
            )

    conn.commit()
