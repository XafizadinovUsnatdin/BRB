from embedding import generate_embedding

vector = generate_embedding("Avtokredit haqida ma'lumot")
print("VECTOR LENGTH:", len(vector))
print(vector[:5])