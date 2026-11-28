import os


RERANKER_PROVIDER = os.getenv("RERANKER_PROVIDER", "none").strip().lower()
RERANKER_MODEL = os.getenv("RERANKER_MODEL", "").strip()
RERANKER_TOP_K = int(os.getenv("RERANKER_TOP_K", "30"))
RERANKER_WEIGHT = float(os.getenv("RERANKER_WEIGHT", "0.25"))
RERANKER_LOCAL_FILES_ONLY = (
    os.getenv("RERANKER_LOCAL_FILES_ONLY", "true").strip().lower()
    in {"1", "true", "yes"}
)

_RERANKER = None


def _enabled() -> bool:
    return RERANKER_PROVIDER in {"local", "cross-encoder"} and bool(RERANKER_MODEL)


def _get_reranker():
    global _RERANKER
    if _RERANKER is None:
        from sentence_transformers import CrossEncoder

        _RERANKER = CrossEncoder(
            RERANKER_MODEL,
            local_files_only=RERANKER_LOCAL_FILES_ONLY,
        )
    return _RERANKER


def _normalize(scores):
    if not scores:
        return []
    minimum = min(scores)
    maximum = max(scores)
    if maximum == minimum:
        return [0.0 for _ in scores]
    return [
        (score - minimum) / (maximum - minimum)
        for score in scores
    ]


def apply_reranker(query: str, candidate_rows: list[dict]) -> None:
    if not _enabled() or not candidate_rows:
        return

    rerank_rows = candidate_rows[:RERANKER_TOP_K]
    model = _get_reranker()
    pairs = [
        [query, row.get("evidence_snippet") or row.get("summary") or ""]
        for row in rerank_rows
    ]
    raw_scores = model.predict(pairs, show_progress_bar=False)
    normalized_scores = _normalize([float(score) for score in raw_scores])

    for row, score in zip(rerank_rows, normalized_scores):
        row["rerank_score"] = score
