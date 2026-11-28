import re

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from embedding.vector_utils import EMBEDDING_DIM


_SCHEMA_READY = False


def _text_source_sql(alias: str) -> str:
    return (
        f"COALESCE(NULLIF({alias}.search_text, ''), "
        f"NULLIF({alias}.raw_text, ''), "
        f"NULLIF({alias}.product_name, ''))"
    )


def _summary_sql(alias: str) -> str:
    text_source = _text_source_sql(alias)
    return f"""
    TRIM(CONCAT_WS(E'\\n',
        CASE
            WHEN NULLIF({alias}.product_name, '') IS NOT NULL
            THEN 'Product: ' || {alias}.product_name
        END,
        CASE
            WHEN NULLIF({alias}.category_name, '') IS NOT NULL
            THEN 'Category: ' || {alias}.category_name
        END,
        CASE
            WHEN {alias}.deal_cost IS NOT NULL
            THEN 'Deal cost: ' || {alias}.deal_cost::text
                 || COALESCE(' ' || NULLIF({alias}.currency, ''), '')
        END,
        CASE
            WHEN NULLIF({alias}.region, '') IS NOT NULL
            THEN 'Region: ' || {alias}.region
        END,
        CASE
            WHEN NULLIF({alias}.customer_name, '') IS NOT NULL
            THEN 'Customer: ' || {alias}.customer_name
        END,
        CASE
            WHEN NULLIF({alias}.provider_name, '') IS NOT NULL
            THEN 'Provider: ' || {alias}.provider_name
        END,
        CASE
            WHEN NULLIF({alias}.deal_date, '') IS NOT NULL
            THEN 'Deal date: ' || {alias}.deal_date
        END,
        CASE
            WHEN NULLIF({alias}.procedure_type, '') IS NOT NULL
            THEN 'Procedure type: ' || {alias}.procedure_type
        END,
        CASE
            WHEN NULLIF({alias}.source_url, '') IS NOT NULL
            THEN 'Source: ' || {alias}.source_url
        END,
        CASE
            WHEN {text_source} IS NOT NULL
            THEN 'Details: ' || LEFT({text_source}, 5000)
        END
    ))
    """


def ensure_search_schema(conn) -> None:
    global _SCHEMA_READY
    if _SCHEMA_READY:
        return

    conn.execute(text("""
        ALTER TABLE public.tender_evidences
        ADD COLUMN IF NOT EXISTS summary text
    """))
    conn.execute(text("""
        ALTER TABLE public.tender_evidences
        ADD COLUMN IF NOT EXISTS embedding jsonb
    """))
    conn.execute(text("""
        ALTER TABLE public.tender_evidences
        ADD COLUMN IF NOT EXISTS embedding_provider text
    """))
    conn.execute(text("""
        ALTER TABLE public.tender_evidences
        ADD COLUMN IF NOT EXISTS embedding_model text
    """))
    conn.execute(text("""
        ALTER TABLE public.tender_evidences
        ADD COLUMN IF NOT EXISTS embedding_dim integer
    """))
    conn.execute(text("""
        ALTER TABLE public.tender_evidences
        ADD COLUMN IF NOT EXISTS embedding_version text
    """))
    conn.execute(text("""
        CREATE INDEX IF NOT EXISTS tender_evidences_summary_tsv_idx
        ON public.tender_evidences
        USING gin (to_tsvector('simple', summary))
    """))
    conn.commit()

    try:
        conn.execute(text("CREATE EXTENSION IF NOT EXISTS pg_trgm"))
        conn.execute(text("""
            CREATE INDEX IF NOT EXISTS tender_evidences_summary_trgm_idx
            ON public.tender_evidences
            USING gin (summary gin_trgm_ops)
        """))
        conn.execute(text("""
            CREATE INDEX IF NOT EXISTS tender_evidences_product_name_trgm_idx
            ON public.tender_evidences
            USING gin (product_name gin_trgm_ops)
        """))
        conn.execute(text("""
            CREATE INDEX IF NOT EXISTS tender_evidences_category_name_trgm_idx
            ON public.tender_evidences
            USING gin (category_name gin_trgm_ops)
        """))
    except SQLAlchemyError:
        conn.rollback()
    else:
        conn.commit()

    try:
        conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        vector_dim = get_embedding_vector_dimension(conn)
        if vector_dim is not None and vector_dim != EMBEDDING_DIM:
            conn.execute(text("""
                DROP INDEX IF EXISTS public.tender_evidences_embedding_vector_hnsw_idx
            """))
            conn.execute(text("""
                ALTER TABLE public.tender_evidences
                DROP COLUMN embedding_vector
            """))
            vector_dim = None
        if vector_dim is None:
            conn.execute(text(f"""
                ALTER TABLE public.tender_evidences
                ADD COLUMN embedding_vector vector({EMBEDDING_DIM})
            """))
        conn.commit()
    except SQLAlchemyError:
        conn.rollback()

    _SCHEMA_READY = True


def get_embedding_vector_dimension(conn) -> int | None:
    formatted_type = conn.execute(text("""
        SELECT format_type(attribute.atttypid, attribute.atttypmod)
        FROM pg_attribute AS attribute
        JOIN pg_class AS class ON class.oid = attribute.attrelid
        JOIN pg_namespace AS namespace ON namespace.oid = class.relnamespace
        WHERE namespace.nspname = 'public'
          AND class.relname = 'tender_evidences'
          AND attribute.attname = 'embedding_vector'
          AND NOT attribute.attisdropped
    """)).scalar()
    if not formatted_type:
        return None
    match = re.search(r"vector\((\d+)\)", formatted_type)
    if not match:
        return None
    return int(match.group(1))


def has_embedding_vector_column(conn) -> bool:
    return bool(conn.execute(text("""
        SELECT EXISTS (
            SELECT 1
            FROM information_schema.columns
            WHERE table_schema = 'public'
              AND table_name = 'tender_evidences'
              AND column_name = 'embedding_vector'
        )
    """)).scalar())


def ensure_vector_index(conn) -> None:
    conn.execute(text("""
        CREATE INDEX IF NOT EXISTS tender_evidences_embedding_vector_hnsw_idx
        ON public.tender_evidences
        USING hnsw (embedding_vector vector_cosine_ops)
        WHERE embedding_vector IS NOT NULL
    """))
    conn.commit()


def sync_missing_summaries(conn, limit: int | None = None) -> int:
    if limit is None:
        result = conn.execute(text(f"""
            UPDATE public.tender_evidences AS te
            SET summary = {_summary_sql("te")}
            WHERE COALESCE(NULLIF(te.summary, ''), '') = ''
              AND {_text_source_sql("te")} IS NOT NULL
        """))
        conn.commit()
        return result.rowcount or 0

    result = conn.execute(text(f"""
        WITH candidate_rows AS (
            SELECT src.id
            FROM public.tender_evidences AS src
            WHERE COALESCE(NULLIF(src.summary, ''), '') = ''
              AND {_text_source_sql("src")} IS NOT NULL
            ORDER BY src.id
            LIMIT :limit
        )
        UPDATE public.tender_evidences AS te
        SET summary = {_summary_sql("te")}
        FROM candidate_rows
        WHERE te.id = candidate_rows.id
    """), {"limit": limit})
    conn.commit()
    return result.rowcount or 0


def refresh_summaries(conn, limit: int | None = None) -> int:
    if limit is None:
        result = conn.execute(text(f"""
            UPDATE public.tender_evidences AS te
            SET summary = {_summary_sql("te")}
            WHERE {_text_source_sql("te")} IS NOT NULL
        """))
        conn.commit()
        return result.rowcount or 0

    result = conn.execute(text(f"""
        WITH candidate_rows AS (
            SELECT src.id
            FROM public.tender_evidences AS src
            WHERE {_text_source_sql("src")} IS NOT NULL
            ORDER BY src.id
            LIMIT :limit
        )
        UPDATE public.tender_evidences AS te
        SET summary = {_summary_sql("te")}
        FROM candidate_rows
        WHERE te.id = candidate_rows.id
    """), {"limit": limit})
    conn.commit()
    return result.rowcount or 0
