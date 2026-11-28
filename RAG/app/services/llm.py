from __future__ import annotations

from collections.abc import Generator
from typing import Any

import httpx

from app.config import get_settings


def generate_response(messages: list[dict[str, Any]], temperature: float = 0.1) -> str:
    settings = get_settings()
    if settings.OPENROUTER_API_KEY:
        return _openrouter_chat(messages, temperature=temperature)
    return _ollama_chat(messages, temperature=temperature)


def stream_response(
    messages: list[dict[str, Any]],
    temperature: float | None = None,
) -> Generator[str, None, None]:
    settings = get_settings()
    temperature = settings.RAG_TEMPERATURE if temperature is None else temperature

    # Demo streaming: call non-stream API and emit small chunks for SSE.
    try:
        content = generate_response(messages, temperature=temperature)

        for part in [content[i : i + 4] for i in range(0, len(content), 4)]:
            yield part
    except httpx.ConnectError:
        yield "[Error: LLM service unavailable]"
    except httpx.ReadTimeout:
        yield "[Error: Response timed out]"


def _ollama_chat(messages: list[dict[str, Any]], temperature: float) -> str:
    settings = get_settings()
    resp = httpx.post(
        f"{settings.OLLAMA_URL}/api/chat",
        json={
            "model": settings.CHAT_MODEL,
            "messages": messages,
            "stream": False,
            "options": {"temperature": temperature, "num_predict": 1536, "repeat_penalty": 1.5},
        },
        timeout=300,
    )
    resp.raise_for_status()
    return (resp.json().get("message", {}).get("content") or "").strip()


def _openrouter_chat(messages: list[dict[str, Any]], temperature: float) -> str:
    settings = get_settings()
    resp = httpx.post(
        f"{settings.OPENROUTER_BASE_URL}/chat/completions",
        headers={"Authorization": f"Bearer {settings.OPENROUTER_API_KEY}"},
        json={
            "model": settings.OPENROUTER_MODEL,
            "messages": messages,
            "temperature": temperature,
            "stream": False,
            "max_tokens": 1536,
        },
        timeout=300,
    )
    resp.raise_for_status()
    data = resp.json()
    return (data.get("choices", [{}])[0].get("message", {}).get("content") or "").strip()
