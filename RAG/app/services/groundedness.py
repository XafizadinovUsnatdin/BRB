from __future__ import annotations

import re


_TOKEN_RE = re.compile(r"[\w\-']{2,}")


def is_grounded_answer(answer: str, chunks: list[dict], *, min_token_overlap: float = 0.18) -> bool:
    answer = (answer or "").strip()
    if not answer or not chunks:
        return False

    context = "\n".join((c.get("chunk_text") or "") for c in chunks if c.get("chunk_text"))
    if not context:
        return False

    # 1) Numeric sanity: any 3+ digit sequence in the answer should exist somewhere in the context.
    ans_nums = set(re.findall(r"\d{3,}", answer))
    if ans_nums:
        ctx_nums = set(re.findall(r"\d{3,}", context))
        if ans_nums - ctx_nums:
            return False

    # 2) Token overlap sanity (very cheap heuristic).
    ans_tokens = _tokenize(answer)
    if not ans_tokens:
        return False
    ctx_tokens = set(_tokenize(context))
    if not ctx_tokens:
        return False

    overlap = sum(1 for t in ans_tokens if t in ctx_tokens)
    return (overlap / max(1, len(ans_tokens))) >= float(min_token_overlap)


def _tokenize(text: str) -> list[str]:
    tokens = [t.lower() for t in _TOKEN_RE.findall(text or "")]
    tokens = [t.strip("-'") for t in tokens]
    # keep stable order and de-dup
    return list(dict.fromkeys(t for t in tokens if t))
