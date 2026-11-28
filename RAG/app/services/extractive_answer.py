from __future__ import annotations

import re


_STOPWORDS = {
    # Common Uzbek fillers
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
    # Common Russian fillers
    "банк",
    "банка",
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
    "условия",
    "правила",
    # English fillers
    "brb",
    "bank",
    "what",
    "how",
    "where",
    "is",
    "are",
    "the",
    "a",
    "an",
}


def extractive_answer(question: str, chunks: list[dict], *, max_chars: int = 900, max_lines: int = 14) -> str | None:
    question = (question or "").strip()
    if not chunks:
        return None

    tokens = _tokens(question)
    preferred_lang = "ru" if _has_cyrillic(question) else "uz"

    candidates: list[tuple[float, str]] = []
    for chunk in chunks:
        text = (chunk.get("chunk_text") or "").strip()
        if not text:
            continue

        if preferred_lang == "uz" and _has_cyrillic(text[:400]):
            # Prefer non-cyrillic chunks for Uzbek questions when possible.
            continue
        if preferred_lang == "ru" and not _has_cyrillic(text[:400]):
            continue

        score = float(chunk.get("similarity") or 0.0)
        lex = chunk.get("lexical_score")
        if isinstance(lex, (int, float)):
            score += float(lex) / 6.0

        title_low = (chunk.get("title") or "").lower()
        url_low = (chunk.get("url") or "").lower()
        text_low = text.lower()
        if tokens:
            hits_text = sum(1 for t in tokens if t in text_low)
            hits_title = sum(1 for t in tokens if t in title_low)
            hits_url = sum(1 for t in tokens if t in url_low)
            score += 0.15 * hits_text + 0.35 * hits_title + 0.6 * hits_url

        candidates.append((score, text))

    # Fallback to all chunks if language filter removed everything.
    if not candidates:
        for chunk in chunks:
            text = (chunk.get("chunk_text") or "").strip()
            if not text:
                continue
            score = float(chunk.get("similarity") or 0.0)
            lex = chunk.get("lexical_score")
            if isinstance(lex, (int, float)):
                score += float(lex) / 20.0
            candidates.append((score, text))

    candidates.sort(key=lambda x: x[0], reverse=True)
    best_text = candidates[0][1]

    lines = [ln.strip() for ln in best_text.splitlines() if ln.strip()]
    if not lines:
        return best_text[:max_chars].strip()

    if not tokens:
        return _join_trim(lines[:max_lines], max_chars=max_chars)

    picked: list[str] = []
    for ln in lines:
        low = ln.lower()
        if any(t in low for t in tokens):
            picked.append(ln)
        if len(picked) >= max_lines:
            break

    if not picked:
        picked = lines[:max_lines]

    return _join_trim(picked, max_chars=max_chars)


def _join_trim(lines: list[str], *, max_chars: int) -> str:
    out = "\n".join(lines).strip()
    if len(out) <= max_chars:
        return out
    return (out[: max_chars - 1].rstrip() + "…").strip()


def _tokens(text: str) -> list[str]:
    tokens = [t.lower() for t in re.findall(r"[\w\-']{2,}", text or "")]
    tokens = [t.strip("-'") for t in tokens]
    tokens = [t for t in tokens if t and t not in _STOPWORDS]
    # Keep stable order, de-dupe
    return list(dict.fromkeys(tokens))[:12]


def _has_cyrillic(text: str) -> bool:
    return any("\u0400" <= ch <= "\u04FF" for ch in (text or ""))
