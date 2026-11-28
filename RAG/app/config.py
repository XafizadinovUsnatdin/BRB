from __future__ import annotations

from functools import lru_cache
from os import getenv

from dotenv import load_dotenv

load_dotenv()


class Settings:
    DB_HOST: str = getenv("DB_HOST", "localhost")
    DB_PORT: str = getenv("DB_PORT", "5432")
    DB_USER: str = getenv("DB_USER", "postgres")
    DB_PASSWORD: str = getenv("DB_PASSWORD", "")
    DB_NAME: str = getenv("DB_NAME", "rag_chatbot")

    SECRET_KEY: str = getenv("SECRET_KEY", "change-me")

    OLLAMA_URL: str = getenv("OLLAMA_URL", "http://127.0.0.1:11434")
    EMBED_MODEL: str = getenv("EMBED_MODEL", "qwen3-embedding:8b")
    EMBED_DIMENSIONS: int = int(getenv("EMBED_DIMENSIONS", "4096"))
    CHAT_MODEL: str = getenv("CHAT_MODEL", "qwen3:8b")

    OPENROUTER_API_KEY: str | None = getenv("OPENROUTER_API_KEY")
    OPENROUTER_BASE_URL: str = getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
    OPENROUTER_MODEL: str = getenv("OPENROUTER_MODEL", "google/gemini-2.0-flash-001")

    RAG_TOP_K: int = int(getenv("RAG_TOP_K", "10"))
    RAG_RERANK_TOP: int = int(getenv("RAG_RERANK_TOP", "5"))
    RAG_TEMPERATURE: float = float(getenv("RAG_TEMPERATURE", "0.1"))
    RAG_SIMILARITY_THRESHOLD: float = float(getenv("RAG_SIMILARITY_THRESHOLD", "0.3"))
    RAG_MAX_CHUNKS_PER_URL: int = int(getenv("RAG_MAX_CHUNKS_PER_URL", "2"))
    RAG_RERANK_MODE: str = getenv("RAG_RERANK_MODE", "heuristic")
    RAG_GENERATION_MODE: str = getenv("RAG_GENERATION_MODE", "auto")  # auto|llm|extractive

    @property
    def DATABASE_URL(self) -> str:
        return (
            f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()
