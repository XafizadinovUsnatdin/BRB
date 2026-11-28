from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import warnings
from dataclasses import dataclass
from pathlib import Path
from typing import Any

# Fix: OneDNN/PIR bug — ConvertPirAttribute2RuntimeAttribute not support
# pir::ArrayAttribute<pir::DoubleAttribute> (onednn_instruction.cc:118)
os.environ.setdefault("FLAGS_use_mkldnn", "0")
os.environ.setdefault("FLAGS_use_onednn", "0")
os.environ.setdefault("FLAGS_enable_pir_api", "0")  # PIR executor o'chir, eski executor ishlatilsin
os.environ.setdefault("FLAGS_enable_pir_in_executor", "0")
os.environ.setdefault("PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK", "True")  # tezroq start (offline ham ishlaydi)
os.environ.setdefault("PADDLE_PDX_ENABLE_MKLDNN_BYDEFAULT", "False")

# Reduce noisy warnings in CLI output
warnings.filterwarnings(
    "ignore",
    message=r".*No ccache found.*",
    category=UserWarning,
)

DEFAULT_PDF_PATH = Path(
    r"D:\BRB\OCR\books\Qaraqalpaq folklori. 1-tom. Qaraqalpaq xaliq ertekleri (1977).pdf"
)
DEFAULT_DPI = 300
DEFAULT_LANG = "ru"  # Cyrillic matnlar uchun odatda yaxshi
DEFAULT_PROFILE = "safe"


def _slugify(name: str) -> str:
    slug = re.sub(r"[^\w\-]+", "_", name, flags=re.UNICODE).strip("_")
    return slug or "book"


# Cyrillic -> Latin (sodda Uzbekcha/Karakalpakcha translit)
def cyrillic_to_latin(text: str) -> str:
    mapping = {
        "а": "a",
        "ә": "a",
        "б": "b",
        "в": "v",
        "г": "g",
        "ғ": "g'",
        "д": "d",
        "е": "e",
        "ё": "yo",
        "ж": "j",
        "з": "z",
        "и": "i",
        "й": "y",
        "к": "k",
        "қ": "q",
        "л": "l",
        "м": "m",
        "н": "n",
        "ң": "ng",
        "о": "o",
        "ө": "o'",
        "п": "p",
        "р": "r",
        "с": "s",
        "т": "t",
        "у": "u",
        "ү": "u",
        "ұ": "u",
        "ў": "o'",
        "ф": "f",
        "х": "x",
        "ҳ": "h",
        "ц": "ts",
        "ч": "ch",
        "ш": "sh",
        "щ": "sh",
        "ъ": "",
        "ы": "i",
        "ь": "",
        "э": "e",
        "ю": "yu",
        "я": "ya",
        "і": "i",
    }

    out_parts: list[str] = []
    for ch in text:
        low = ch.lower()
        repl = mapping.get(low)
        if repl is None:
            out_parts.append(ch)
            continue
        if ch.isupper() and repl:
            out_parts.append(repl[0].upper() + repl[1:])
        else:
            out_parts.append(repl)
    return "".join(out_parts)



def render_pdf_to_pngs(
    pdf_path: Path, *, render_dir: Path, dpi: int, max_pages: int | None
) -> list[Path]:
    try:
        import fitz  # PyMuPDF
    except ImportError as exc:
        raise RuntimeError(
            "PyMuPDF (fitz) topilmadi. O'rnatish:\n" "  python -m pip install pymupdf\n"
        ) from exc

    render_dir.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(str(pdf_path))
    page_count = doc.page_count
    limit = page_count if not max_pages else min(page_count, max_pages)

    zoom = dpi / 72.0
    mat = fitz.Matrix(zoom, zoom)

    out_paths: list[Path] = []
    for idx in range(limit):
        out_path = render_dir / f"page_{idx + 1:04d}.png"
        if out_path.is_file() and out_path.stat().st_size > 0:
            out_paths.append(out_path)
            continue

        page = doc.load_page(idx)
        pix = page.get_pixmap(matrix=mat, alpha=False)
        pix.save(str(out_path))
        out_paths.append(out_path)

    return out_paths


@dataclass(frozen=True)
class OcrRunResult:
    device: str
    init_s: float
    ocr_s: float
    pages: list[dict[str, Any]]


def _delete_paddlex_official_model(model_name: str) -> bool:
    model_dir = Path.home() / ".paddlex" / "official_models" / model_name
    if not model_dir.exists():
        return False
    try:
        import shutil

        shutil.rmtree(model_dir, ignore_errors=True)
        return True
    except Exception:
        return False


def _disable_paddlex_memory_optim() -> None:
    # Workaround (Windows / Paddle 3.x): paddlex enable_memory_optim() -> create_predictor crash:
    #   ValueError: Not find predictor_id 0 and pass_name memory_optimize_pass
    try:
        import paddle.inference as paddle_infer
    except Exception:
        return

    if not hasattr(paddle_infer.Config, "enable_memory_optim"):
        return

    def _noop_enable_memory_optim(self, *args, **kwargs):
        return None

    try:
        paddle_infer.Config.enable_memory_optim = _noop_enable_memory_optim  # type: ignore[assignment]
    except Exception:
        return


def run_ocr(
    image_paths: list[Path], *, lang: str, device: str = "auto", profile: str = DEFAULT_PROFILE
) -> OcrRunResult:
    try:
        import paddle
        from paddleocr import PaddleOCR
    except ImportError as exc:
        raise RuntimeError(
            "PaddleOCR/Paddle topilmadi. O'rnatish:\n"
            "  python -m pip install paddlepaddle paddleocr\n"
        ) from exc

    _disable_paddlex_memory_optim()

    # Set C++ flags directly (env vars alone are not reliable for paddle inference)
    try:
        paddle.set_flags(
            {
                "FLAGS_use_mkldnn": 0,
                "FLAGS_use_onednn": 0,
                "FLAGS_enable_pir_api": 0,
                "FLAGS_enable_pir_in_executor": 0,
            }
        )
    except Exception:
        pass

    has_cuda = paddle.device.is_compiled_with_cuda()
    if device == "auto":
        device = "gpu" if has_cuda else "cpu"
    elif device == "gpu" and not has_cuda:
        print(
            "Warning: GPU so'raldi lekin CUDA yo'q, CPU ishlatiladi "
            f"(python={sys.executable}, paddle={getattr(paddle, '__version__', '?')})"
        )
        device = "cpu"
    else:
        print(
            f"Env | python={sys.executable} | paddle={getattr(paddle, '__version__', '?')} "
            f"| cuda_compiled={has_cuda}"
        )

    paddle.device.set_device(device)

    # Fix: PP-OCRv5_server_det NEWIR_BLOCKLIST da yo'q, shuning uchun yangi PIR
    # executor + OneDNN kombinatsiyasi crash qiladi. Barcha OCR det/rec modellarini
    # blocklist ga qo'shamiz (bu eski, stabll executor ishlatishga majbur qiladi).
    try:
        from paddlex.inference.utils import new_ir_blocklist

        _patch = [
            "PP-OCRv5_server_det",
            "PP-OCRv5_mobile_det",
            "PP-OCRv5_server_rec",
            "PP-OCRv5_mobile_rec",
            "eslav_PP-OCRv5_mobile_rec",
            "PP-LCNet_x1_0_doc_ori",
            "PP-LCNet_x1_0_textline_ori",
            "UVDoc",
        ]
        for m in _patch:
            if m not in new_ir_blocklist.NEWIR_BLOCKLIST:
                new_ir_blocklist.NEWIR_BLOCKLIST.append(m)
    except Exception:
        pass

    print(f"\nOCR started | device={device} | pages={len(image_paths)} | lang={lang}")

    # PaddleOCR 3.x (PaddleX pipeline) has .predict(); PaddleOCR 2.x uses .ocr().
    is_v3 = hasattr(PaddleOCR, "predict")

    # NOTE: Windows/Paddle 3.x: PP-OCRv5_server_det + DocPreprocessor sometimes crashes
    # (access violation). `profile=safe` uses a stable mobile det/rec pair and disables
    # doc-preprocessing + orientation submodules.
    t0 = time.time()

    def _create_ocr(**kwargs: Any) -> Any:
        try:
            return PaddleOCR(show_log=False, **kwargs)
        except TypeError:
            return PaddleOCR(**kwargs)

    if is_v3:
        if profile == "safe" and lang.lower() == "ru":
            try:
                ocr = _create_ocr(
                    device=device,
                    enable_mkldnn=False,
                    enable_cinn=False,
                    use_textline_orientation=False,
                    use_doc_orientation_classify=False,
                    use_doc_unwarping=False,
                    text_detection_model_name="PP-OCRv5_mobile_det",
                    text_recognition_model_name="eslav_PP-OCRv5_mobile_rec",
                )
            except RuntimeError as exc:
                msg = str(exc)
                if "load_combine_op" in msg or "partial data" in msg or "fin.eof" in msg:
                    print("Warning: model cache buzilgan ko'rinadi, qaytadan yuklab ko'raman...")
                    _delete_paddlex_official_model("PP-OCRv5_mobile_det")
                    _delete_paddlex_official_model("eslav_PP-OCRv5_mobile_rec")
                    ocr = _create_ocr(
                        device=device,
                        enable_mkldnn=False,
                        enable_cinn=False,
                        use_textline_orientation=False,
                        use_doc_orientation_classify=False,
                        use_doc_unwarping=False,
                        text_detection_model_name="PP-OCRv5_mobile_det",
                        text_recognition_model_name="eslav_PP-OCRv5_mobile_rec",
                    )
                else:
                    raise
        else:
            ocr = _create_ocr(
                lang=lang,
                device=device,
                enable_mkldnn=False,
                enable_cinn=False,
                use_textline_orientation=(profile != "safe"),
                use_doc_orientation_classify=(profile != "safe"),
                use_doc_unwarping=(profile != "safe"),
            )
    else:
        # PaddleOCR 2.x
        ocr = _create_ocr(
            lang=lang,
            use_angle_cls=(profile != "safe"),
            use_gpu=(device == "gpu"),
        )
    init_s = time.time() - t0

    all_pages: list[dict[str, Any]] = []
    t1 = time.time()
    for i, img_path in enumerate(image_paths, start=1):
        print(f"Page {i}/{len(image_paths)}")
        if is_v3:
            if profile == "safe":
                results = list(
                    ocr.predict(
                        str(img_path),
                        use_textline_orientation=False,
                        use_doc_orientation_classify=False,
                        use_doc_unwarping=False,
                    )
                )
            else:
                results = list(ocr.predict(str(img_path)))
        else:
            results = ocr.ocr(str(img_path), cls=(profile != "safe"))
            if isinstance(results, list) and len(results) == 1 and isinstance(results[0], list):
                results = results[0]

        cyrillic_texts: list[str] = []
        latin_texts: list[str] = []
        for res in results:
            # PaddleOCR 2.x: [box, (text, score)]
            if (not is_v3) and isinstance(res, (list, tuple)) and len(res) >= 2:
                text_score = res[1]
                text = text_score[0] if isinstance(text_score, (list, tuple)) and text_score else str(text_score)
                cyrillic_texts.append(str(text))
                latin_texts.append(cyrillic_to_latin(str(text)))
                continue

            rec_texts: list[str] | None = None

            # PaddleX OCRResult is often dict-like: res["rec_texts"]
            if hasattr(res, "rec_texts"):
                rec_texts = list(res.rec_texts or [])
            elif isinstance(res, dict) and "rec_texts" in res:
                rec_texts = list(res.get("rec_texts") or [])
            elif hasattr(res, "get") and res.get("rec_texts") is not None:
                try:
                    rec_texts = list(res.get("rec_texts") or [])
                except Exception:
                    rec_texts = None

            if rec_texts is not None:
                for text in rec_texts:
                    cyrillic_texts.append(text)
                    latin_texts.append(cyrillic_to_latin(text))
                continue

            # fallback: eski list-of-lists format [[box, [text, score]], ...]
            for line in (res or []):
                if line and len(line) >= 2:
                    text = line[1][0] if isinstance(line[1], (list, tuple)) else str(line[1])
                    cyrillic_texts.append(text)
                    latin_texts.append(cyrillic_to_latin(text))

        all_pages.append(
            {"page": i, "image": img_path.name, "cyrillic": cyrillic_texts, "latin": latin_texts}
        )

    ocr_s = time.time() - t1
    print(f"Done | init={init_s:.2f}s | ocr={ocr_s:.2f}s")

    return OcrRunResult(device=device, init_s=init_s, ocr_s=ocr_s, pages=all_pages)


def save_json(data: Any, filename: Path) -> None:
    filename.parent.mkdir(parents=True, exist_ok=True)
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Full PDF OCR (PaddleOCR) + CPU/GPU auto")
    parser.add_argument("--pdf", default=str(DEFAULT_PDF_PATH), help="PDF yo'li")
    parser.add_argument(
        "--out-dir",
        default=str(Path(__file__).resolve().parent / "out" / "paddleocr"),
        help="Output papka",
    )
    parser.add_argument("--dpi", type=int, default=DEFAULT_DPI, help="PDF render DPI (default: 300)")
    parser.add_argument("--lang", default=DEFAULT_LANG, help="PaddleOCR lang (default: ru)")
    parser.add_argument("--max-pages", type=int, default=0, help="0 = hammasi, aks holda limit (masalan: 10)")
    parser.add_argument(
        "--profile",
        default=DEFAULT_PROFILE,
        choices=["safe", "full"],
        help="safe = stabil (Windows CPU), full = ko'proq modullar (ba'zan crash bo'lishi mumkin)",
    )
    parser.add_argument(
        "--device",
        default="auto",
        choices=["auto", "cpu", "gpu"],
        help="Hisoblash qurilmasi: auto, cpu, gpu (default: auto)",
    )
    return parser.parse_args()


def main() -> int:
    args = _parse_args()
    pdf_path = Path(args.pdf).expanduser().resolve()
    out_dir = Path(args.out_dir).expanduser().resolve()
    dpi = int(args.dpi)
    lang = str(args.lang)
    max_pages = int(args.max_pages) or None

    if not pdf_path.is_file():
        print(f"Xato: PDF topilmadi: {pdf_path}")
        return 2

    book_id = _slugify(pdf_path.stem)
    render_dir = out_dir / "_renders" / book_id

    print(f"PDF: {pdf_path}")
    print(f"Render: {render_dir} (dpi={dpi}, max_pages={max_pages or 'ALL'})")

    t_render = time.time()
    image_paths = render_pdf_to_pngs(pdf_path, render_dir=render_dir, dpi=dpi, max_pages=max_pages)
    render_s = time.time() - t_render
    print(f"Rendered {len(image_paths)} pages in {render_s:.2f}s")

    ocr_result = run_ocr(image_paths, lang=lang, device=args.device, profile=str(args.profile))

    benchmark: dict[str, Any] = {
        "pdf": str(pdf_path),
        "book_id": book_id,
        "dpi": dpi,
        "lang": lang,
        "pages": len(image_paths),
        "render_s": round(render_s, 4),
        "ocr": {"device": ocr_result.device, "init_s": round(ocr_result.init_s, 4), "ocr_s": round(ocr_result.ocr_s, 4)},
    }

    save_json({"meta": benchmark, "pages": ocr_result.pages}, out_dir / f"{book_id}_ocr.json")
    save_json(benchmark, out_dir / f"{book_id}_benchmark.json")

    print(f"\nBENCHMARK | device={ocr_result.device}: init={ocr_result.init_s:.2f}s | ocr={ocr_result.ocr_s:.2f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
