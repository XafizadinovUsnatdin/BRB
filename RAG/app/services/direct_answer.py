from __future__ import annotations

import re


def maybe_direct_answer(question: str, chunks: list[dict]) -> str | None:
    if not _is_contact_question(question):
        return None

    contact_chunk = next(
        (
            c
            for c in chunks
            if isinstance(c, dict)
            and isinstance(c.get("chunk_text"), str)
            and isinstance(c.get("url"), str)
            and ("/kontakty" in c["url"] or "/boglanish" in c["url"])
        ),
        None,
    )
    if not contact_chunk:
        return None

    lang = "ru" if _has_cyrillic(question) else "uz"
    return _format_contact_answer(contact_chunk.get("chunk_text") or "", lang=lang)


def _has_cyrillic(text: str) -> bool:
    return bool(re.search(r"[А-Яа-яЁё]", text or ""))


def _is_contact_question(question: str) -> bool:
    q = (question or "").lower()
    needles = (
        "telefon",
        "телефон",
        "контакт",
        "kontakt",
        "aloqa",
        "bog'lan",
        "boglan",
        "manzil",
        "адрес",
        "pochta",
        "почта",
        "email",
        "e-mail",
        "fax",
        "факс",
        "mfo",
        "мфо",
        "inn",
        "инн",
        "swift",
    )
    return any(n in q for n in needles)


def _format_contact_answer(text: str, lang: str) -> str:
    # Stop before the branch table to keep it short.
    lines = []
    for raw in (text or "").splitlines():
        line = raw.strip()
        if not line:
            continue
        if (
            line.startswith("№")
            or line.startswith("№ |")
            or line.startswith("ą |")
            or "BXO" in line
            or "BXM" in line
        ):
            break
        if line.lower().startswith("контакты"):
            continue
        if line.lower().startswith("bog'lanish") or line.lower().startswith("boglanish"):
            continue
        lines.append(line)

    # Prefer field-based extraction (stable, language-neutral output).
    joined = "\n".join(lines)
    if lang == "uz":
        fields = {
            "contact_center": _m(joined, r"Aloqa markazi:\s*(.+)"),
            "short_number": _m(joined, r"([0-9]{3,6})\s*qisqa\s+raqami"),
            "trust_phone": _m(joined, r"Ishonch telefoni:\s*(.+)"),
            "fax": _m(joined, r"Faks:\s*(.+)"),
            "email": _m(joined, r"(?:E-?mail):\s*([\w.+-]+@[\w.-]+)"),
            "address": _m(joined, r"Manzil:\s*(.+)"),
            "mfo": _m(joined, r"MFO:\s*([0-9]{3,10})"),
            "stir": _m(joined, r"STIR:\s*([0-9]{3,20})"),
            "swift": _m(joined, r"SWIFT:\s*([A-Z0-9]{6,20})"),
        }
    else:
        fields = {
            "contact_center": _m(joined, r"Контактный центр:\s*(.+)"),
            "short_number": _m(joined, r"короткий номер:\s*([0-9]{3,6})"),
            "trust_phone": _m(joined, r"Телефон доверия:\s*(.+)"),
            "fax": _m(joined, r"Факс:\s*(.+)"),
            "email": _m(joined, r"Электронная почта:\s*([\w.+-]+@[\w.-]+)"),
            "address": _m(joined, r"Адрес:\s*(.+)"),
            "mfo": _m(joined, r"МФО:\s*([0-9]{3,10})"),
            "inn": _m(joined, r"ИНН:\s*([0-9]{3,20})"),
            "swift": _m(joined, r"SWIFT:\s*([A-Z0-9]{6,20})"),
        }
        if fields["contact_center"]:
            cleaned = re.sub(
                r"\s*или\s+короткий\s+номер:.*$",
                "",
                fields["contact_center"],
                flags=re.IGNORECASE,
            ).strip()
            if cleaned:
                fields["contact_center"] = cleaned

    if lang == "uz":
        out = []
        if fields["contact_center"]:
            out.append(f"Aloqa markazi: {fields['contact_center']}")
        if fields["short_number"]:
            out.append(f"Qisqa raqam: {fields['short_number']}")
        if fields["trust_phone"]:
            out.append(f"Ishonch telefoni: {fields['trust_phone']}")
        if fields["fax"]:
            out.append(f"Faks: {fields['fax']}")
        if fields["email"]:
            out.append(f"Email: {fields['email']}")
        if fields["address"]:
            out.append(f"Manzil: {fields['address']}")
        if fields["mfo"]:
            out.append(f"MFO: {fields['mfo']}")
        if fields.get("stir"):
            out.append(f"STIR: {fields['stir']}")
        if fields["swift"]:
            out.append(f"SWIFT: {fields['swift']}")
        return "\n".join(out).strip() or _fallback_contact(lines)

    # ru (default)
    out = []
    if fields["contact_center"]:
        out.append(f"Контактный центр: {fields['contact_center']}")
    if fields["short_number"]:
        out.append(f"Короткий номер: {fields['short_number']}")
    if fields["trust_phone"]:
        out.append(f"Телефон доверия: {fields['trust_phone']}")
    if fields["fax"]:
        out.append(f"Факс: {fields['fax']}")
    if fields["email"]:
        out.append(f"Электронная почта: {fields['email']}")
    if fields["address"]:
        out.append(f"Адрес: {fields['address']}")
    if fields["mfo"]:
        out.append(f"МФО: {fields['mfo']}")
    if fields["inn"]:
        out.append(f"ИНН: {fields['inn']}")
    if fields["swift"]:
        out.append(f"SWIFT: {fields['swift']}")
    return "\n".join(out).strip() or _fallback_contact(lines)


def _m(text: str, pattern: str) -> str | None:
    m = re.search(pattern, text, flags=re.IGNORECASE)
    if not m:
        return None
    return (m.group(1) or "").strip()


def _fallback_contact(lines: list[str]) -> str:
    # As a safe fallback, return the first few lines (already trimmed).
    return "\n".join(lines[:12]).strip()
