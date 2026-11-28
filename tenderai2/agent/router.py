import json
import re
from concurrent.futures import ThreadPoolExecutor

from agent.tools import semantic_search_tool, sql_query_tool
from config import ROUTER_MODE
from llm.client import ask
from llm.prompt import (
    ANSWER_SYSTEM_PROMPT,
    ROUTER_SYSTEM_PROMPT,
    build_answer_prompt,
    build_router_prompt,
)


def _extract_json_object(text: str):
    match = re.search(r"\{.*\}", text, flags=re.DOTALL)
    if not match:
        raise ValueError("Planner did not return JSON.")
    return json.loads(match.group(0))


def _heuristic_plan(question: str, memory_turns):
    lowered = question.lower().strip()
    memory_hint = memory_turns[-1]["content"] if memory_turns else ""
    resolved_question = question if len(lowered) > 3 else f"{memory_hint} {question}".strip()

    use_sql = any(
        keyword in lowered
        for keyword in [
            "eng qimmat",
            "eng arzon",
            "narx",
            "narxi",
            "price",
            "цена",
            "стоимость",
            "qancha",
            "count",
            "soni",
            "nechta",
            "average",
            "avg",
            "max",
            "min",
        ]
    )
    descriptive_query = any(
        keyword in lowered
        for keyword in [
            "xarakter",
            "характер",
            "spec",
            "spetsifik",
            "texnik",
            "техник",
            "model",
            "marka",
            "brand",
            "turi",
            "turlari",
        ]
    )
    aggregate_query = any(
        keyword in lowered
        for keyword in ["count", "soni", "nechta", "average", "avg", "max", "min"]
    )
    use_semantic = descriptive_query or not aggregate_query

    sql = ""

    return {
        "resolved_question": resolved_question,
        "use_semantic_search": use_semantic,
        "semantic_query": resolved_question if use_semantic else "",
        "use_sql_query": use_sql,
        "sql": sql,
        "reason": "Heuristic fallback planner.",
    }


def _plan_tools(question: str, memory_turns):
    heuristic_plan = _heuristic_plan(question, memory_turns)

    if ROUTER_MODE == "heuristic":
        return heuristic_plan
    if ROUTER_MODE == "auto" and (
        not heuristic_plan.get("use_sql_query") or bool((heuristic_plan.get("sql") or "").strip())
    ):
        return heuristic_plan

    prompt = build_router_prompt(question, memory_turns)
    try:
        raw = ask(prompt, system_prompt=ROUTER_SYSTEM_PROMPT, temperature=0)
    except Exception:
        return heuristic_plan

    try:
        plan = _extract_json_object(raw)
    except Exception:
        return heuristic_plan

    required_keys = {
        "resolved_question",
        "use_semantic_search",
        "semantic_query",
        "use_sql_query",
        "sql",
        "reason",
    }
    if not required_keys.issubset(plan):
        return heuristic_plan
    return plan


def _run_tools(plan: dict):
    semantic_results = []
    sql_results = {"sql": "", "row_count": 0, "columns": [], "rows": []}

    futures = {}
    with ThreadPoolExecutor(max_workers=2) as executor:
        if plan.get("use_semantic_search"):
            futures["semantic"] = executor.submit(
                semantic_search_tool,
                plan.get("semantic_query") or plan.get("resolved_question") or "",
            )
        if plan.get("use_sql_query") and (plan.get("sql") or "").strip():
            futures["sql"] = executor.submit(sql_query_tool, plan["sql"])

        for name, future in futures.items():
            try:
                result = future.result()
            except Exception as exc:
                result = {"error": str(exc)}

            if name == "semantic":
                semantic_results = result
            elif name == "sql":
                sql_results = result

    return semantic_results, sql_results


class ConversationMemory:
    def __init__(self, max_turns: int = 8):
        self.max_turns = max_turns
        self.turns = []

    def add_user(self, content: str):
        self.turns.append({"role": "user", "content": content})
        self.turns = self.turns[-self.max_turns:]

    def add_assistant(self, content: str):
        self.turns.append({"role": "assistant", "content": content})
        self.turns = self.turns[-self.max_turns:]

    def recent(self):
        return list(self.turns[-self.max_turns:])


def answer_question(question: str, memory: ConversationMemory):
    recent_turns = memory.recent()
    plan = _plan_tools(question, recent_turns)
    semantic_results, sql_results = _run_tools(plan)

    answer_prompt = build_answer_prompt(
        original_question=question,
        resolved_question=plan.get("resolved_question", question),
        memory_turns=recent_turns,
        plan=plan,
        semantic_results=semantic_results,
        sql_results=sql_results,
    )
    answer = ask(answer_prompt, system_prompt=ANSWER_SYSTEM_PROMPT, temperature=0)

    memory.add_user(question)
    memory.add_assistant(answer)

    return {
        "answer": answer,
        "plan": plan,
        "semantic_results": semantic_results,
        "sql_results": sql_results,
    }
