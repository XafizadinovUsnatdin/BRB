from __future__ import annotations

import argparse
import json
import os
import re
import time
from pathlib import Path
from typing import Any

# 🔥 IMPORTANT FIXES
os.environ["FLAGS_use_mkldnn"] = "0"
os.environ["FLAGS_enable_pir_api"] = "0"
os.environ["PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK"] = "True"

DEFAULT_PDF_PATH = Path(r"D:\BRB\OCR\books\Qaraqalpaq folklori. 1-tom. Qaraqalpaq xaliq ertekleri (1977).pdf")
DEFAULT_DPI = 200
DEFAULT_LANG = "ru"


# ---------------------------
# Utils
# ---------------------------
def _slugify(name: str) -> str:
    return re.sub(r"[^\w\-]+", "_", name).strip("_")


def cyrillic_to_latin(text: str) -> str:
    mapping = {
        "а": "a", "б": "b", "в": "v", "г": "g", "ғ": "g'", "д": "d",
        "е": "e", "ё": "yo", "ж": "j", "з": "z", "и": "i", "й": "y",
        "к": "k", "қ": "q", "л": "l", "м": "m", "н": "n", "ң": "ng",
        "о": "o", "ө": "o'", "п": "p", "р": "r", "с": "s", "т": "t",
        "у": "u", "ў": "o'", "ү": "u", "ф": "f", "х": "x", "ҳ": "h",
        "ц": "ts", "ч": "ch", "ш": "sh", "щ": "sh", "ъ": "", "ы": "i",
        "ь": "", "э": "e", "ю": "yu", "я": "ya", "і": "i", "ә": "a",
    }

    out = []
    for ch in text:
        low = ch.lower()
        if low in mapping:
            rep = mapping[low]
            out.append(rep.capitalize() if ch.isupper() else rep)
        else:
            out.append(ch)
    return "".join(out)


# ---------------------------
# PDF → PNG
# ---------------------------
def render_pdf(pdf_path: Path, out_dir: Path, dpi: int):
    import fitz  # PyMuPDF

    out_dir.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(pdf_path)

    zoom = dpi / 72
    mat = fitz.Matrix(zoom, zoom)

    paths = []

    for i in range(doc.page_count):
        path = out_dir / f"page_{i+1:04d}.png"

        if path.exists():
            paths.append(path)
            continue

        page = doc[i]
        pix = page.get_pixmap(matrix=mat)
        pix.save(path)
        paths.append(path)

    return paths


# ---------------------------
# OCR
# ---------------------------
def run_ocr(images, lang="ru", device="auto"):
    import paddle
    from paddleocr import PaddleOCR

    print("CUDA available:", paddle.device.is_compiled_with_cuda())

    if device == "auto":
        device = "gpu" if paddle.device.is_compiled_with_cuda() else "cpu"

    use_gpu = device == "gpu"

    print(f"OCR running on: {device}")

    ocr = PaddleOCR(
        use_angle_cls=True,
        lang=lang,
        use_gpu=use_gpu
    )

    pages = []
    start = time.time()

    for i, img in enumerate(images):
        print(f"Page {i+1}/{len(images)}")

        result = ocr.ocr(str(img), cls=True)

        texts_cyr = []
        texts_lat = []

        if result and result[0]:
            for line in result[0]:
                text = line[1][0]
                texts_cyr.append(text)
                texts_lat.append(cyrillic_to_latin(text))

        pages.append({
            "page": i + 1,
            "image": img.name,
            "cyrillic": texts_cyr,
            "latin": texts_lat
        })

    print("OCR time:", round(time.time() - start, 2), "sec")

    return pages


# ---------------------------
# Save JSON
# ---------------------------
def save_json(data: Any, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# ---------------------------
# MAIN
# ---------------------------
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", default=str(DEFAULT_PDF_PATH))
    parser.add_argument("--out", default="out")
    parser.add_argument("--dpi", type=int, default=DEFAULT_DPI)
    parser.add_argument("--lang", default=DEFAULT_LANG)
    parser.add_argument("--device", default="auto")

    args = parser.parse_args()

    pdf = Path(args.pdf)
    out_dir = Path(args.out)

    if not pdf.exists():
        print("PDF not found")
        return

    book_id = _slugify(pdf.stem)

    render_dir = out_dir / "images" / book_id

    print("Rendering PDF...")
    t0 = time.time()
    images = render_pdf(pdf, render_dir, args.dpi)
    print("Render time:", round(time.time() - t0, 2), "sec")

    pages = run_ocr(images, args.lang, args.device)

    result = {
        "book": book_id,
        "pages": pages
    }

    save_json(result, out_dir / f"{book_id}.json")

    print("DONE ✅")


if __name__ == "__main__":
    main()