'''import httpx

OLLAMA_URL = "http://127.0.0.1:11434"
MODEL = "nomic-embed-text"


def generate_embedding(text: str):
    response = httpx.post(
        f"{OLLAMA_URL}/api/embeddings",
        json={
            "model": MODEL,
            "prompt": text
        },
        timeout=180
    )

    response.raise_for_status()

    data = response.json()

    return data["embedding"]'''


import os
import httpx
from dotenv import load_dotenv

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434")
MODEL = "nomic-embed-text"


def generate_embedding(text: str):
    response = httpx.post(
        f"{OLLAMA_URL}/api/embeddings",
        json={
            "model": MODEL,
            "prompt": text
        },
        timeout=None
    )

    response.raise_for_status()
    return response.json()["embedding"]