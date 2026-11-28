from openai import OpenAI

from config import (
    MODEL,
    OPENROUTER_API_KEY,
    OPENROUTER_BASE_URL,
    OPENROUTER_MAX_TOKENS,
    OPENROUTER_TIMEOUT_SECONDS,
)

client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url=OPENROUTER_BASE_URL,
    timeout=OPENROUTER_TIMEOUT_SECONDS,
)


def chat(messages, model: str | None = None, temperature: float = 0):
    res = client.chat.completions.create(
        model=model or MODEL,
        messages=messages,
        temperature=temperature,
        max_tokens=OPENROUTER_MAX_TOKENS,
    )

    return res.choices[0].message.content or ""


def ask(prompt: str, system_prompt: str | None = None, temperature: float = 0):
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    return chat(messages, temperature=temperature)
