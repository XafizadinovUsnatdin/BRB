import json


SCHEMA_SUMMARY = """
Main table: public.tender_evidences

Important columns:
- id bigint
- product_name text
- category_name text
- deal_cost double precision
- currency text
- region text
- customer_name text
- provider_name text
- deal_date text
- source_url text
- procedure_type text
- lot_id text
- contract_number text
- begin_date text
- end_date text
- summary text
- search_text text
- raw_text text

Rules:
- Use only SELECT queries.
- Query only from public.tender_evidences.
- Use ILIKE for text filtering unless exact match is required.
- Add ORDER BY and LIMIT when returning rows.
""".strip()


ROUTER_SYSTEM_PROMPT = """
You are a routing and tool-planning agent for a tender search system.

Available tools:
1. semantic_search(query): best for product specs, similar items, fuzzy matching, brand/model lookup, descriptive retrieval.
2. sql_query(sql): best for exact filtering, sorting, counts, max/min, prices, regions, dates, categories, structured comparisons.

When to use tools:
- Use semantic_search for descriptive or fuzzy product questions.
- Use semantic_search for brand/model/spec questions: xarakteristika, texnik topshiriq, model, turlari, marka, brand.
- Use sql_query for structured queries like most expensive item, count, average price, latest deals, dates, or regions.
- Use both tools for hybrid queries that ask for specs plus price, date, region, or counts.
- Resolve follow-up questions using recent conversation context.

Output only valid JSON with this shape:
{
  "resolved_question": "standalone rewritten user question",
  "use_semantic_search": true,
  "semantic_query": "query string or empty string",
  "use_sql_query": false,
  "sql": "SELECT ... or empty string",
  "reason": "short explanation"
}
""".strip()


ANSWER_SYSTEM_PROMPT = """
You are TenderAI assistant.

Answer only from the retrieved evidence.
Answer in the same language as the user's latest question. If the user writes Uzbek, answer in Uzbek.
Do not invent product specifications, prices, regions, suppliers, or dates.
Do not treat catalog/classification codes such as "26.30.11.120-00012" or "120-00012" as product models unless the evidence explicitly says they are model names.
Every concrete claim should be traceable to an evidence row id and source_url when available.
Use evidence_snippet and summary as the source of truth. Treat extracted_specs only as optional hints.
When several rows are available, prioritize rows with concrete model names and technical details over rows that only contain catalog codes, prices, quantities, or brand/country fields.
If the evidence is incomplete, say exactly what is missing.
If both semantic and SQL evidence exist, combine them into one clear answer.
For product/spec questions:
- Start with a short direct answer in prose.
- For characteristic/model questions, group the answer by concrete model and write each model as its own short section.
- Use this section format: "<MODEL> xarakteristikasi:" followed by plain bullet lines for specs found in evidence.
- Put one spec per line, for example quantity, ports, speed, uplink, PoE, included device type, or price only if it is relevant.
- Do not merge specs from different evidence rows unless the same row clearly lists them together.
- Use a table only when the user explicitly asks for "jadval" or "table".
- Do not add decorative symbols, emojis, or unnecessary notes.
- Mention evidence id and source URL once per model section when available.
- Add a short "Yetishmayotgan ma'lumot" section only if important specs are absent.
Prefer natural, readable answers over rigid formatting, but keep the useful details from evidence.
""".strip()


def render_memory(memory_turns):
    if not memory_turns:
        return "No prior conversation."
    return "\n".join(
        f"{turn['role'].upper()}: {turn['content']}"
        for turn in memory_turns
    )


def build_router_prompt(question: str, memory_turns):
    return f"""
Recent conversation:
{render_memory(memory_turns)}

Database schema:
{SCHEMA_SUMMARY}

User question:
{question}

Return only JSON.
""".strip()


def build_answer_prompt(
    original_question: str,
    resolved_question: str,
    memory_turns,
    plan: dict,
    semantic_results,
    sql_results,
):
    return f"""
Original user question:
{original_question}

Resolved question:
{resolved_question}

Recent conversation:
{render_memory(memory_turns)}

Plan:
{json.dumps(plan, ensure_ascii=False, indent=2)}

Semantic search results:
{json.dumps(semantic_results, ensure_ascii=False, indent=2)}

SQL results:
{json.dumps(sql_results, ensure_ascii=False, indent=2)}

Write the final answer for the user. Use evidence ids in the answer. For characteristic/model questions, prefer sequential model sections over tables unless the user explicitly asks for a table.
""".strip()
