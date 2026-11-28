from search import search_chunks
from llm import ask_llm


question = input(
    "Savol yozing: "
)

results = search_chunks(
    question,
    top_k=3
)

print("\nTOPILGAN MANBALAR:\n")

for r in results:

    print("----------------")

    print(r["title"])

    print(r["url"])

    print("FINAL SCORE:", r["final_score"])

    print()


context = "\n\n".join(
    [
        r["chunk_text"][:700]
        for r in results
    ]
)

answer = ask_llm(
    question,
    context
)

print("\n======================")
print("AI JAVOB")
print("======================\n")

print(answer)