import json
import os


EMBEDDING_DIM = int(os.getenv("EMBEDDING_DIM", os.getenv("LOCAL_HASH_DIM", "768")))


def decode_embedding(value):
    if value is None:
        return None
    if isinstance(value, str):
        return json.loads(value)
    return value


def embedding_to_vector_literal(embedding, expected_dim: int = EMBEDDING_DIM) -> str:
    values = decode_embedding(embedding)
    if values is None:
        raise ValueError("Embedding is empty.")
    if len(values) != expected_dim:
        raise ValueError(
            f"Embedding dimension mismatch: expected {expected_dim}, got {len(values)}."
        )
    return "[" + ",".join(f"{float(value):.9g}" for value in values) + "]"
