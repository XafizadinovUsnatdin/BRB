from __future__ import annotations

import re


def normalize_text(text: str) -> str:
    if not text:
        return ""

    text = text.replace("\r", "")
    text = text.replace("\xad", "")
    text = text.replace("\xa0", " ")
    text = text.replace("\u200b", "")

    text = re.sub(r"[ \t]+", " ", text)

    lines = [line.strip() for line in text.splitlines()]
    text = "\n".join(lines)

    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

