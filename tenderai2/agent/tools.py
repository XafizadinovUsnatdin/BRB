import re
import os

from sqlalchemy import text

from database.db import open_connection
from search.semantic import search


SEARCH_TOOL_LIMIT = int(os.getenv("SEARCH_TOOL_LIMIT", "6"))
SEARCH_TOOL_SUMMARY_CHARS = int(os.getenv("SEARCH_TOOL_SUMMARY_CHARS", "900"))


DISALLOWED_SQL_PATTERNS = [
    r"\binsert\b",
    r"\bupdate\b",
    r"\bdelete\b",
    r"\bdrop\b",
    r"\balter\b",
    r"\bcreate\b",
    r"\btruncate\b",
    r"\bgrant\b",
    r"\brevoke\b",
    r"\bcopy\b",
    r"--",
    r"/\*",
]


def semantic_search_tool(query: str, limit: int | None = None):
    result_limit = min(limit or SEARCH_TOOL_LIMIT, SEARCH_TOOL_LIMIT)
    rows = search(query, limit=result_limit)
    return [
        {
            "id": row.id,
            "product_name": row.product_name,
            "category_name": row.category_name,
            "deal_cost": row.deal_cost,
            "currency": row.currency,
            "region": row.region,
            "customer_name": row.customer_name,
            "provider_name": row.provider_name,
            "deal_date": row.deal_date,
            "procedure_type": row.procedure_type,
            "source_url": row.source_url,
            "score": round(row.score, 6),
            "extracted_specs": row.extracted_specs,
            "evidence_snippet": row.evidence_snippet,
            "summary": row.summary[:SEARCH_TOOL_SUMMARY_CHARS],
        }
        for row in rows
    ]


def _normalize_sql(sql: str) -> str:
    cleaned = sql.strip()
    if cleaned.endswith(";"):
        cleaned = cleaned[:-1].strip()
    return cleaned


def _validate_sql(sql: str) -> str:
    cleaned = _normalize_sql(sql)
    lowered = cleaned.lower()

    if ";" in cleaned:
        raise ValueError("Only one SQL statement is allowed.")
    if not (lowered.startswith("select") or lowered.startswith("with")):
        raise ValueError("Only SELECT queries are allowed.")
    if "tender_evidences" not in lowered:
        raise ValueError("SQL must query public.tender_evidences.")

    for pattern in DISALLOWED_SQL_PATTERNS:
        if re.search(pattern, lowered):
            raise ValueError("Unsafe SQL detected.")

    if not re.search(r"\blimit\s+\d+\b", lowered) and not re.search(
        r"\b(count|avg|min|max|sum)\s*\(",
        lowered,
    ):
        cleaned = f"{cleaned} LIMIT 20"

    return cleaned


def sql_query_tool(sql: str):
    safe_sql = _validate_sql(sql)

    with open_connection() as conn:
        result = conn.execute(text(safe_sql))
        columns = list(result.keys())
        rows = result.fetchall()

    return {
        "sql": safe_sql,
        "row_count": len(rows),
        "columns": columns,
        "rows": [
            {column: value for column, value in zip(columns, row)}
            for row in rows
        ],
    }
