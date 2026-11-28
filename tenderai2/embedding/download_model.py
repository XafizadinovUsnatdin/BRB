import argparse
import os
import time


os.environ.setdefault("HF_HUB_DISABLE_XET", "1")

from sentence_transformers import SentenceTransformer
from sentence_transformers import CrossEncoder


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "model",
        nargs="?",
        default=os.getenv("LOCAL_EMBEDDING_MODEL", "intfloat/multilingual-e5-small"),
    )
    parser.add_argument(
        "--local-files-only",
        action="store_true",
        help="Only validate an already downloaded model.",
    )
    parser.add_argument(
        "--cross-encoder",
        action="store_true",
        help="Download or validate a CrossEncoder reranker model.",
    )
    args = parser.parse_args()

    start = time.perf_counter()
    if args.cross_encoder:
        model = CrossEncoder(args.model, local_files_only=args.local_files_only)
        score = model.predict([[
            "tp-link kommutator xarakteristikasi",
            "TP-Link TL-SG1024D 24 port gigabit switch",
        ]], show_progress_bar=False)[0]
        print(f"model={args.model}")
        print(f"reranker_score={float(score):.6f}")
    else:
        model = SentenceTransformer(args.model, local_files_only=args.local_files_only)
        vectors = model.encode(
            [
                "query: tp-link kommutator xarakteristikasi",
                "passage: TP-Link kommutator 8 port gigabit switch",
            ],
            normalize_embeddings=True,
            show_progress_bar=False,
        )
        print(f"model={args.model}")
        print(f"dimension={len(vectors[0])}")
    print(f"seconds={time.perf_counter() - start:.2f}")


if __name__ == "__main__":
    main()
