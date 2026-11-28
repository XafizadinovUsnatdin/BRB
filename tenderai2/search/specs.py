import re


MODEL_CANDIDATE_RE = re.compile(
    r"\b(?=[A-Z0-9/-]{3,32}\b)(?=[A-Z0-9/-]*[A-Z])(?=[A-Z0-9/-]*\d)"
    r"[A-Z0-9]{1,12}(?:[-/][A-Z0-9]{2,12}){0,4}\b"
)
MEASUREMENT_RE = re.compile(
    r"\b\d+(?:[.,]\d+)?\s*(?:[a-zA-Z%\"/]+)\b"
)
QUANTITY_RE = re.compile(
    r"\b(?:miqdor|quantity|количество)\s*:?\s*(\d+(?:[.,]\d+)?)",
    flags=re.IGNORECASE,
)
UNIT_PRICE_RE = re.compile(
    r"\b(?:birlik narx|unit price|цена)\s*:?\s*([\d\s.,]+)",
    flags=re.IGNORECASE,
)
DATE_LIKE_RE = re.compile(r"^\d{4}[-/]\d{2}")
LONG_NUMBER_RE = re.compile(r"^\d{7,}$")
CATALOG_CODE_RE = re.compile(r"^\d{2}(?:\.\d{2}){2,}\.\d{3}-\d{5}$|^\d{3,4}-\d{5}$")
GENERIC_UNITS = {
    "%",
    "bit",
    "bits",
    "bps",
    "cm",
    "db",
    "dona",
    "dpi",
    "gb",
    "gb/s",
    "gbps",
    "ghz",
    "gts",
    "hz",
    "inch",
    "kg",
    "khz",
    "kw",
    "l",
    "m",
    "mb",
    "mb/s",
    "mbps",
    "mhz",
    "mm",
    "ms",
    "nm",
    "pcs",
    "port",
    "ports",
    "ppm",
    "s",
    "ta",
    "tb",
    "v",
    "w",
    "x",
}


def _clean(value: str) -> str:
    return " ".join((value or "").split())


def _unique(values):
    result = []
    seen = set()
    for value in values:
        cleaned = _clean(value)
        key = cleaned.lower()
        if cleaned and key not in seen:
            result.append(cleaned)
            seen.add(key)
    return result


def _segments(text: str):
    raw_segments = re.split(r"(?<=[.!?])\s+|\s+\|\s+|\n+", text or "")
    return [_clean(segment) for segment in raw_segments if _clean(segment)]


def _model_candidates(text: str):
    candidates = []
    for match in MODEL_CANDIDATE_RE.finditer(text or ""):
        value = match.group(0)
        parts = re.split(r"[-/]", value)
        if (
            DATE_LIKE_RE.match(value)
            or LONG_NUMBER_RE.match(value)
            or CATALOG_CODE_RE.match(value)
            or all(part.isdigit() for part in parts)
        ):
            continue
        candidates.append(value)
    return _unique(candidates)[:12]


def _technical_values(text: str):
    values = []
    for match in MEASUREMENT_RE.finditer(text or ""):
        value = _clean(match.group(0))
        unit_part = re.sub(r"^[\d\s.,]+", "", value).strip()
        if not unit_part or LONG_NUMBER_RE.match(value):
            continue
        compact_match = re.match(r"^\d+(?:[.,]\d+)?([A-Za-z]+)\b", value)
        if compact_match and len(compact_match.group(1)) == 1:
            continue
        normalized_unit = unit_part.lower().strip().rstrip(".,;:")
        if normalized_unit not in GENERIC_UNITS:
            continue
        values.append(value)
    return _unique(values)[:20]


def _query_terms(query_terms):
    return {
        _clean(term).lower()
        for term in (query_terms or [])
        if _clean(term)
    }


def _focused_segments(text: str, query_terms=None, include_after: int = 2):
    terms = _query_terms(query_terms)
    segments = _segments(text)
    if not terms:
        return segments

    selected = []
    selected_indexes = set()
    for index, segment in enumerate(segments):
        lowered = segment.lower()
        if not any(term in lowered for term in terms):
            continue
        for selected_index in range(index, min(len(segments), index + include_after + 1)):
            if selected_index not in selected_indexes:
                selected.append(segments[selected_index])
                selected_indexes.add(selected_index)
    return selected or segments


def _focused_text(text: str, query_terms=None):
    return " ".join(_focused_segments(text, query_terms))


def _evidence_lines(summary: str, models: list[str], technical_values: list[str], query_terms=None):
    evidence = []
    terms = _query_terms(query_terms)
    needles = {item.lower() for item in models[:8] + technical_values[:10]}

    for segment in _focused_segments(summary, query_terms):
        lowered = segment.lower()
        has_query_term = any(term in lowered for term in terms)
        has_model = any(needle and needle in lowered for needle in needles)
        has_measurement = bool(MEASUREMENT_RE.search(segment))
        if has_query_term or has_model or (not terms and has_measurement):
            evidence.append(segment)
        if len(evidence) >= 5:
            break

    if not evidence:
        evidence = _segments(summary)[:3]
    return evidence


def extract_specs(
    summary: str,
    product_name: str | None = None,
    category_name: str | None = None,
    query_terms=None,
):
    text = _clean(" ".join([product_name or "", category_name or "", summary or ""]))
    focused = _focused_text(text, query_terms)
    models = _model_candidates(focused)
    technical_values = _technical_values(focused)

    return {
        "models": models,
        "technical_values": technical_values,
        "quantities": _unique(QUANTITY_RE.findall(focused))[:10],
        "unit_prices": _unique(UNIT_PRICE_RE.findall(focused))[:10],
        "evidence_lines": _evidence_lines(summary or "", models, technical_values, query_terms),
    }


def compact_specs(specs: dict) -> dict:
    return {
        key: value
        for key, value in specs.items()
        if value
    }
