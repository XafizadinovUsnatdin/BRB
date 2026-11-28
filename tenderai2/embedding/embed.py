import os
import re
import sys
from hashlib import blake2b

from dotenv import load_dotenv
from openai import APIStatusError, OpenAI


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
load_dotenv()


OPENROUTER_CLIENT = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

EMBEDDING_PROVIDER = os.getenv("EMBEDDING_PROVIDER", "local-hash").strip().lower()
OPENROUTER_EMBEDDING_MODEL = os.getenv(
    "OPENROUTER_EMBEDDING_MODEL",
    "openai/text-embedding-3-small",
).strip()
LOCAL_EMBEDDING_MODEL = os.getenv(
    "LOCAL_EMBEDDING_MODEL",
    "hashing-v1",
).strip()
LOCAL_HASH_DIM = int(os.getenv("LOCAL_HASH_DIM", "768"))
LOCAL_EMBEDDING_LOCAL_FILES_ONLY = (
    os.getenv("LOCAL_EMBEDDING_LOCAL_FILES_ONLY", "false").strip().lower()
    in {"1", "true", "yes"}
)
LOCAL_EMBEDDING_BATCH_SIZE = int(os.getenv("LOCAL_EMBEDDING_BATCH_SIZE", "64"))
LOCAL_EMBEDDING_DEVICE = os.getenv("LOCAL_EMBEDDING_DEVICE", "").strip() or None
EMBEDDING_VERSION = os.getenv("EMBEDDING_VERSION", "v1").strip()

_LOCAL_MODEL = None
_SENTENCE_TRANSFORMER_CLASS = None
_SENTENCE_TRANSFORMER_IMPORT_ERROR = None
_FALLBACK_NOTICE_SHOWN = False


def _get_sentence_transformer_class():
    global _SENTENCE_TRANSFORMER_CLASS, _SENTENCE_TRANSFORMER_IMPORT_ERROR
    if _SENTENCE_TRANSFORMER_CLASS is not None:
        return _SENTENCE_TRANSFORMER_CLASS
    if _SENTENCE_TRANSFORMER_IMPORT_ERROR is not None:
        raise RuntimeError(
            "sentence-transformers is not available in this environment."
        ) from _SENTENCE_TRANSFORMER_IMPORT_ERROR

    try:
        from sentence_transformers import SentenceTransformer
    except Exception as exc:  # pragma: no cover - optional local backend
        _SENTENCE_TRANSFORMER_IMPORT_ERROR = exc
        raise RuntimeError(
            "sentence-transformers is not available in this environment."
        ) from exc

    _SENTENCE_TRANSFORMER_CLASS = SentenceTransformer
    return _SENTENCE_TRANSFORMER_CLASS


def _get_local_model():
    global _LOCAL_MODEL
    if _LOCAL_MODEL is None:
        SentenceTransformer = _get_sentence_transformer_class()
        kwargs = {"local_files_only": LOCAL_EMBEDDING_LOCAL_FILES_ONLY}
        if LOCAL_EMBEDDING_DEVICE:
            kwargs["device"] = LOCAL_EMBEDDING_DEVICE
        _LOCAL_MODEL = SentenceTransformer(LOCAL_EMBEDDING_MODEL, **kwargs)
    return _LOCAL_MODEL


def _uses_e5_prefixes() -> bool:
    return "e5" in LOCAL_EMBEDDING_MODEL.lower()


def _prepare_local_text(text: str, input_type: str) -> str:
    cleaned = " ".join((text or "").split())
    if not _uses_e5_prefixes():
        return cleaned

    lowered = cleaned.lower()
    if lowered.startswith("query:") or lowered.startswith("passage:"):
        return cleaned

    prefix = "query: " if input_type == "query" else "passage: "
    return prefix + cleaned


def _to_float_list(vector):
    if hasattr(vector, "tolist"):
        vector = vector.tolist()
    return [float(value) for value in vector]


def _get_local_embeddings(texts, input_type: str):
    model = _get_local_model()
    prepared = [_prepare_local_text(text, input_type) for text in texts]
    vectors = model.encode(
        prepared,
        batch_size=LOCAL_EMBEDDING_BATCH_SIZE,
        normalize_embeddings=True,
        show_progress_bar=False,
    )
    return [_to_float_list(vector) for vector in vectors]


def _get_local_embedding(text: str, input_type: str):
    return _get_local_embeddings([text], input_type)[0]


def _normalize_text(text: str) -> str:
    return " ".join(text.lower().split())


def _token_features(text: str):
    normalized = _normalize_text(text)
    word_tokens = re.findall(r"\w+", normalized, flags=re.UNICODE)
    char_ngrams = [
        normalized[index:index + 3]
        for index in range(max(0, len(normalized) - 2))
        if not normalized[index:index + 3].isspace()
    ]

    features = list(word_tokens)
    features.extend(
        f"{word_tokens[index]}::{word_tokens[index + 1]}"
        for index in range(max(0, len(word_tokens) - 1))
    )
    features.extend(char_ngrams[:2000])
    return features or [normalized]


def _get_hash_embedding(text: str):
    vector = [0.0] * LOCAL_HASH_DIM
    for feature in _token_features(text):
        digest = blake2b(feature.encode("utf-8"), digest_size=8).digest()
        bucket = int.from_bytes(digest[:4], "big") % LOCAL_HASH_DIM
        sign = 1.0 if digest[4] % 2 == 0 else -1.0
        weight = 1.0 + (digest[5] / 255.0)
        vector[bucket] += sign * weight

    norm = sum(value * value for value in vector) ** 0.5
    if not norm:
        return vector
    return [value / norm for value in vector]


def _get_openrouter_embeddings(texts):
    response = OPENROUTER_CLIENT.embeddings.create(
        model=OPENROUTER_EMBEDDING_MODEL,
        input=texts,
    )
    return [
        item.embedding
        for item in sorted(response.data, key=lambda item: getattr(item, "index", 0))
    ]


def _get_openrouter_embedding(text: str):
    return _get_openrouter_embeddings([text])[0]


def _notice_local_fallback():
    global _FALLBACK_NOTICE_SHOWN
    if _FALLBACK_NOTICE_SHOWN:
        return
    print(
        "OpenRouter embedding credits not available. Falling back to local embeddings "
        f"with {EMBEDDING_PROVIDER}.",
        file=sys.stderr,
    )
    _FALLBACK_NOTICE_SHOWN = True


def get_embedding_metadata() -> dict:
    if EMBEDDING_PROVIDER in {"local-hash", "hash"}:
        model = LOCAL_EMBEDDING_MODEL
    elif EMBEDDING_PROVIDER in {"local", "local-sbert"}:
        model = LOCAL_EMBEDDING_MODEL
    else:
        model = OPENROUTER_EMBEDDING_MODEL

    return {
        "provider": EMBEDDING_PROVIDER,
        "model": model,
        "version": EMBEDDING_VERSION,
    }


def get_embeddings(texts, input_type: str = "document"):
    if EMBEDDING_PROVIDER in {"local-hash", "hash"}:
        return [_get_hash_embedding(text) for text in texts]

    if EMBEDDING_PROVIDER in {"local", "local-sbert"}:
        return _get_local_embeddings(texts, input_type)

    try:
        return _get_openrouter_embeddings(texts)
    except APIStatusError as exc:
        if exc.status_code == 402:
            _notice_local_fallback()
            return [_get_hash_embedding(text) for text in texts]
        raise


def get_embedding(text: str, input_type: str = "document"):
    return get_embeddings([text], input_type=input_type)[0]


def get_document_embedding(text: str):
    return get_embedding(text, input_type="document")


def get_document_embeddings(texts):
    return get_embeddings(texts, input_type="document")


def get_query_embedding(text: str):
    return get_embedding(text, input_type="query")


def get_query_embeddings(texts):
    return get_embeddings(texts, input_type="query")


def get_legacy_embedding(text: str):
    if EMBEDDING_PROVIDER in {"local-hash", "hash"}:
        return _get_hash_embedding(text)

    if EMBEDDING_PROVIDER in {"local", "local-sbert"}:
        return _get_local_embedding(text, input_type="document")

    try:
        return _get_openrouter_embedding(text)
    except APIStatusError as exc:
        if exc.status_code == 402:
            _notice_local_fallback()
            return _get_hash_embedding(text)
        raise
