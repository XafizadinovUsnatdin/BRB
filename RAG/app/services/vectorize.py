from __future__ import annotations

from typing import Any

import httpx

from app.config import get_settings


def generate_embedding(text: str, *, task: str = "query") -> list[float] | None:
    settings = get_settings()
    text = text.strip()
    if not text:
        return None

    try:
        text = _apply_task_prefix(text, task=task)
        if settings.OPENROUTER_API_KEY:
            embedding = _openrouter_embedding(text)
            if embedding is not None:
                return embedding
        return _ollama_embedding(text)
    except Exception:
        return None
    return None


def _apply_task_prefix(text: str, *, task: str) -> str:
    settings = get_settings()
    model = (settings.EMBED_MODEL or "").lower()
    task = (task or "query").lower().strip()
    if task not in ("query", "document"):
        task = "query"

    # Nomic embedding models require explicit task prefixes for retrieval.
    if model.startswith("nomic-embed-text"):
        prefix = "search_query: " if task == "query" else "search_document: "
        if not text.lower().startswith(prefix.strip()):
            return prefix + text

    return text


def _ollama_embedding(text: str) -> list[float] | None:
    settings = get_settings()
    resp = httpx.post(
        f"{settings.OLLAMA_URL}/api/embed",
        json={"model": settings.EMBED_MODEL, "input": text, "truncate": True},
        timeout=120,
    )
    resp.raise_for_status()
    data: dict[str, Any] = resp.json()
    embeddings = data.get("embeddings") or data.get("embedding")
    if isinstance(embeddings, list) and embeddings and isinstance(embeddings[0], list):
        return embeddings[0]
    if isinstance(embeddings, list) and embeddings and isinstance(embeddings[0], (int, float)):
        return embeddings  # type: ignore[return-value]
    return None


def _openrouter_embedding(text: str) -> list[float] | None:
    settings = get_settings()
    resp = httpx.post(
        f"{settings.OPENROUTER_BASE_URL}/embeddings",
        headers={"Authorization": f"Bearer {settings.OPENROUTER_API_KEY}"},
        json={
            "model": settings.EMBED_MODEL,
            "input": text,
            "dimensions": settings.EMBED_DIMENSIONS,
            "encoding_format": "float",
        },
        timeout=120,
    )
    resp.raise_for_status()
    data: dict[str, Any] = resp.json()
    items = data.get("data")
    if isinstance(items, list) and items:
        emb = items[0].get("embedding") if isinstance(items[0], dict) else None
        if isinstance(emb, list) and emb and isinstance(emb[0], (int, float)):
            return emb  # type: ignore[return-value]
    return None
