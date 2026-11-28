import httpx
import trafilatura
from embedding import generate_embedding
url = "https://brb.uz"

response = httpx.get(url, timeout=30, follow_redirects=True)
html = response.text

text = trafilatura.extract(html) # HtMl dagi kerakli matnni ajratib oladi. keraksiz Css kodlari, skriptlar va boshqalarni olib tashlaydi.

print(text[:3000])


def chunk_text(text, chunk_size=800, overlap=100):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]

        chunks.append(chunk)

        start = end - overlap

    return chunks


chunks = chunk_text(text)

print("Chunklar soni:", len(chunks))

for i, chunk in enumerate(chunks[:3], start=1):
    print("\n======================")
    print(f"CHUNK {i}")
    print("======================")
    print(chunk)

    first_chunk = chunks[0]

vector = generate_embedding(first_chunk)

print("\nVECTOR LENGTH:")
print(len(vector))

print("\nFIRST 10 VALUES:")
print(vector[:10])

import json
from db import get_connection

conn = get_connection()
cursor = conn.cursor()

for chunk in chunks:
    vector = generate_embedding(chunk)

    cursor.execute(
        """
        INSERT INTO brb_chunks (url, title, chunk_text, embedding)
        VALUES (%s, %s, %s, %s)
        """,
        (
            url,
            "BRB homepage",
            chunk,
            json.dumps(vector)
        )
    )

conn.commit()
cursor.close()
conn.close()

print("✅ Chunklar PostgreSQL ga saqlandi")