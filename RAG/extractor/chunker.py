from __future__ import annotations

# These defaults are tuned for small/local embedding models like `all-minilm`
# (often ~256 token context). For large embedding models you can increase them.
MAX_CHARS = 1200
OVERLAP_CHARS = 150


def chunk_text(content_text: str, rubric: str = "", page_name: str = "") -> list[str]:
    prefix_parts = [p.strip() for p in [rubric, page_name] if p and p.strip()]
    prefix = "\n\n".join(prefix_parts).strip()
    prefix_str = f"{prefix}\n\n" if prefix else ""

    text = (content_text or "").strip()
    if not text:
        return [prefix] if prefix else [""]

    max_body = max(200, MAX_CHARS - len(prefix_str))
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]

    chunks: list[str] = []
    current = ""

    for paragraph in paragraphs:
        for piece in _split_long(paragraph, max_body):
            candidate = piece if not current else f"{current}\n\n{piece}"
            if len(candidate) > max_body and current:
                chunks.append((prefix_str + current).rstrip())
                overlap = current[-OVERLAP_CHARS:] if OVERLAP_CHARS else ""
                current = overlap.lstrip()
                candidate = piece if not current else f"{current}\n\n{piece}"

            # Still too big (single huge piece) -> hard cut
            if len(candidate) > max_body:
                for hard in _hard_slice(candidate, max_body):
                    if hard.strip():
                        chunks.append((prefix_str + hard.strip()).rstrip())
                current = ""
            else:
                current = candidate

    if current.strip():
        chunks.append((prefix_str + current).rstrip())

    return chunks


def _split_long(text: str, max_chars: int) -> list[str]:
    if len(text) <= max_chars:
        return [text]

    parts: list[str] = []
    start = 0
    n = len(text)

    while start < n:
        end = min(n, start + max_chars)
        if end < n:
            cut = text.rfind(" ", start, end)
            if cut <= start + 50:
                cut = end
            end = cut
        parts.append(text[start:end].strip())
        start = end
    return [p for p in parts if p]


def _hard_slice(text: str, max_chars: int) -> list[str]:
    return [text[i : i + max_chars] for i in range(0, len(text), max_chars)]

