from db import get_connection
from embedding import generate_embedding


IMPORTANT_WORDS = [
    "milliy",
    "avto",
    "avtokredit",
    "foiz",
    "stavka",
    "ipoteka",
    "mikroqarz",
    "depozit",
]


def rerank_score(
    question,
    title,
    chunk
):

    combined = f"""
{title}
{chunk}
""".lower()

    question = question.lower()

    score = 0

    for word in IMPORTANT_WORDS:

        if word in question:

            if word in combined:

                score += 0.2

    return score


def search_chunks(
    question,
    top_k=5
):

    question_vector = generate_embedding(question)

    vector_str = "[" + ",".join(
        str(x)
        for x in question_vector
    ) + "]"

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            id,
            title,
            url,
            chunk_text,
            1 - (embedding <=> %s::vector)
            AS similarity
        FROM brb_chunks
        ORDER BY embedding <=> %s::vector
        LIMIT 20
        """,
        (
            vector_str,
            vector_str
        )
    )

    rows = cursor.fetchall()

    results = []

    for row in rows:

        (
            chunk_id,
            title,
            url,
            chunk_text,
            similarity
        ) = row

        rerank = rerank_score(
            question,
            title,
            chunk_text
        )

        final_score = similarity + rerank

        results.append({
            "id": chunk_id,
            "title": title,
            "url": url,
            "chunk_text": chunk_text,
            "similarity": similarity,
            "rerank": rerank,
            "final_score": final_score
        })

    cursor.close()
    conn.close()

    results.sort(
        key=lambda x: x["final_score"],
        reverse=True
    )

    return results[:top_k]


if __name__ == "__main__":

    question = input("Savol yozing: ")

    results = search_chunks(question)

    for r in results:

        print("\n======================")

        print("TITLE:", r["title"])

        print("URL:", r["url"])

        print("SIMILARITY:", r["similarity"])

        print("RERANK:", r["rerank"])

        print("FINAL:", r["final_score"])

        print(
            r["chunk_text"][:700]
        )