'''import httpx

OLLAMA_URL = "http://127.0.0.1:11434"
#MODEL = "llama3.2:3b"
MODEL = "qwen2.5:0.5b-instruct"
#MODEL = "all-minilm"

def ask_llm(
    question,
    context
):

    prompt = f"""
Sen BRB bank AI yordamchisan.

Faqat CONTEXT ichidagi
ma'lumotlardan foydalan.

Agar javob bo'lmasa:
"Bu ma'lumot topilmadi"
deb yoz.

Qisqa va aniq
o'zbek tilida javob ber.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""

    response = httpx.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0,
                "num_predict": 120
            }
        },
        timeout=600
    )

    response.raise_for_status()

    return response.json()["response"]
    '''



import httpx
import os

from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


MODEL = "gemini-2.5-flash"  # "gemini-2-flash" "gemini-2.5-pro" "gemini-2.5-flash" "gemini-2-flash-lite"


def ask_llm(question, context):

    prompt = f"""
Sen BRB bank AI yordamchisan.

Faqat CONTEXT ichidagi ma'lumotlardan foydalan.

Agar ma'lumot topilmasa:
"Bu ma'lumot topilmadi"
deb yoz.

Qisqa va aniq o'zbek tilida javob ber.

CONTEXT:
{context}

QUESTION:
{question}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text