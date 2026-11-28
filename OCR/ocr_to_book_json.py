from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import warnings
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".webp"}
PDF_EXTS = {".pdf"}
SKIP_DIR_NAMES = {"__pycache__", "out", "_renders"}

# Reduce noisy warnings in CLI output (Paddle extension builder)
warnings.filterwarnings(
    "ignore",
    message=r".*No ccache found.*",
    category=UserWarning,
)


def _natural_key(s: str) -> list[object]:
    return [int(part) if part.isdigit() else part.casefold() for part in re.split(r"(\d+)", s)]


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _find_tesseract(tesseract_cmd: str | None) -> Path | None:
    if tesseract_cmd:
        expanded = os.path.expandvars(os.path.expanduser(str(tesseract_cmd)))
        candidate = Path(expanded)
        if candidate.is_dir():
            candidate = candidate / "tesseract.exe"
        if candidate.is_file():
            return candidate

    found = shutil.which("tesseract")
    if found:
        return Path(found)

    candidates = [
        Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe"),
        Path(r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"),
        Path.home() / r"AppData\Local\Programs\Tesseract-OCR\tesseract.exe",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate

    conda_base = _detect_conda_base()
    if conda_base:
        candidate = conda_base / "envs" / "brb-ocr" / "Library" / "bin" / "tesseract.exe"
        if candidate.is_file():
            return candidate

    return None


def _detect_conda_base() -> Path | None:
    for env_var in ("CONDA_ROOT", "CONDA_PREFIX"):
        raw = os.getenv(env_var)
        if not raw:
            continue
        candidate = Path(raw).expanduser()
        if (candidate / "conda-meta").is_dir():
            return candidate

    conda_exe = os.getenv("CONDA_EXE") or shutil.which("conda") or shutil.which("conda.exe")
    if not conda_exe:
        return None

    exe_path = Path(conda_exe).expanduser()
    try:
        exe_path = exe_path.resolve()
    except OSError:
        pass

    for candidate in (exe_path.parent, exe_path.parent.parent, *exe_path.parents):
        if (candidate / "conda-meta").is_dir():
            return candidate
    return None


def _iter_image_files(folder: Path) -> list[Path]:
    return sorted(
        (p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTS),
        key=lambda p: _natural_key(p.name),
    )


def _has_any_images(folder: Path) -> bool:
    return any(p.is_file() and p.suffix.lower() in IMAGE_EXTS for p in folder.iterdir())


def _iter_pdf_files(folder: Path) -> list[Path]:
    return sorted(
        (p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in PDF_EXTS),
        key=lambda p: _natural_key(p.name),
    )


class OcrError(RuntimeError):
    pass


@dataclass(frozen=True)
class OcrConfig:
    tesseract_path: Path
    lang: str
    psm: int
    oem: int
    extra_args: tuple[str, ...]
    pdf_dpi: int
    keep_pdf_renders: bool
    max_pages: int | None


@dataclass(frozen=True)
class PaddleOcrConfig:
    lang: str
    device: str  # auto|cpu|gpu
    profile: str  # safe|full
    pdf_dpi: int
    keep_pdf_renders: bool
    max_pages: int | None


def _guess_tessdata_prefix(tesseract_path: Path) -> Path | None:
    env_prefix = os.getenv("TESSDATA_PREFIX")
    if env_prefix:
        candidate = Path(env_prefix).expanduser()
        if candidate.is_dir() and any(candidate.glob("*.traineddata")):
            return candidate

    # Typical Windows installer layout:
    #   .../Tesseract-OCR/tesseract.exe
    #   .../Tesseract-OCR/tessdata/*.traineddata
    if tesseract_path.name.lower() == "tesseract.exe":
        win_candidate = tesseract_path.parent / "tessdata"
        if win_candidate.is_dir() and any(win_candidate.glob("*.traineddata")):
            return win_candidate

    # Conda layout often:
    #   <env>/Library/bin/tesseract.exe
    #   <env>/Library/share/tessdata/*.traineddata  (may be empty)
    for parent in tesseract_path.parents:
        if parent.name.lower() == "library" and parent.parent.name.lower() == "envs":
            conda_candidate = parent / "share" / "tessdata"
            if conda_candidate.is_dir() and any(conda_candidate.glob("*.traineddata")):
                return conda_candidate
            break

    return None


def _run_tesseract_tsv(image_path: Path, config: OcrConfig) -> str:
    with tempfile.TemporaryDirectory(prefix="tess_tsv_") as tmp:
        out_base = Path(tmp) / "out"
        tessdata_prefix = _guess_tessdata_prefix(config.tesseract_path)
        cmd = [
            str(config.tesseract_path),
            str(image_path),
            str(out_base),
            "-l",
            config.lang,
            "--psm",
            str(config.psm),
            "--oem",
            str(config.oem),
            *config.extra_args,
            "-c",
            "tessedit_create_tsv=1",
        ]
        try:
            proc = subprocess.run(
                cmd,
                check=False,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                env=(
                    {**os.environ, "TESSDATA_PREFIX": str(tessdata_prefix)}
                    if tessdata_prefix
                    else None
                ),
            )
        except FileNotFoundError as exc:
            raise OcrError(f"Tesseract topilmadi: {config.tesseract_path}") from exc

        if proc.returncode != 0:
            stderr = (proc.stderr or "").strip()
            if "Error opening data file" in stderr or "Failed loading language" in stderr:
                hint = ""
                if not tessdata_prefix:
                    hint = (
                        "\nTESSDATA_PREFIX topilmadi. Agar Windows installer bo'lsa, odatda bu papka:\n"
                        r"  C:\Program Files\Tesseract-OCR\tessdata"
                        "\nYoki `TESSDATA_PREFIX` env ni tessdata papkaga qo'ying."
                    )
                raise OcrError(stderr + hint)
            raise OcrError(stderr or f"Tesseract xatolik bilan tugadi (code={proc.returncode}).")

        tsv_path = out_base.with_suffix(".tsv")
        if not tsv_path.is_file():
            stderr = (proc.stderr or "").strip()
            stdout = (proc.stdout or "").strip()
            details = "\n".join([p for p in [stderr, stdout] if p])
            raise OcrError(
                "Tesseract TSV fayl chiqarmadi.\n"
                f"Python: {sys.executable}\n"
                f"Tesseract: {config.tesseract_path}\n"
                f"Rasm: {image_path}\n"
                + (f"Detali:\n{details}" if details else "")
            )

        return tsv_path.read_text(encoding="utf-8", errors="replace")


def _parse_tsv(tsv: str) -> list[dict[str, Any]]:
    lines = tsv.splitlines()
    if not lines:
        return []

    header = lines[0].split("\t")
    if len(header) < 12:
        return []

    rows: list[dict[str, Any]] = []
    for raw in lines[1:]:
        if not raw.strip():
            continue
        parts = raw.split("\t")
        if len(parts) < 12:
            continue
        try:
            level = int(parts[0])
        except ValueError:
            continue
        if level != 5:
            continue

        text = parts[11].strip()
        if not text:
            continue

        def _int(idx: int) -> int:
            try:
                return int(parts[idx])
            except ValueError:
                return 0

        def _float(idx: int) -> float | None:
            try:
                value = float(parts[idx])
            except ValueError:
                return None
            if value < 0:
                return None
            return value

        rows.append(
            {
                "text": text,
                "conf": _float(10),
                "bbox": [_int(6), _int(7), _int(8), _int(9)],
                "pos": {
                    "page": _int(1),
                    "block": _int(2),
                    "par": _int(3),
                    "line": _int(4),
                    "word": _int(5),
                },
            }
        )
    return rows


def _reconstruct_text(words: list[dict[str, Any]]) -> str:
    if not words:
        return ""

    out_lines: list[str] = []
    line_words: list[str] = []
    prev_block = None
    prev_par = None
    prev_line = None

    def _flush_line() -> None:
        nonlocal line_words
        if line_words:
            out_lines.append(" ".join(line_words))
            line_words = []

    def _blank_line() -> None:
        if out_lines and out_lines[-1] != "":
            out_lines.append("")

    for w in words:
        pos = w.get("pos") or {}
        block = pos.get("block")
        par = pos.get("par")
        line = pos.get("line")

        if prev_block is None:
            prev_block, prev_par, prev_line = block, par, line
        elif block != prev_block:
            _flush_line()
            _blank_line()
            prev_block, prev_par, prev_line = block, par, line
        elif par != prev_par:
            _flush_line()
            _blank_line()
            prev_par, prev_line = par, line
        elif line != prev_line:
            _flush_line()
            prev_line = line

        line_words.append(str(w.get("text", "")))

    _flush_line()
    return "\n".join(out_lines).strip()


def _write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    tmp_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp_path, path)


def _book_slug(path: Path) -> str:
    name = path.stem if path.is_file() else path.name
    slug = re.sub(r"[^\w\-]+", "_", name, flags=re.UNICODE).strip("_")
    return slug or "book"


def _discover_books(input_dir: Path) -> list[Path]:
    """
    Book = (1) folder with images OR (2) a PDF file.
    If the root has images, the root itself is treated as a single (image) book.
    """
    books: list[Path] = []
    if _has_any_images(input_dir):
        books.append(input_dir)

    books.extend(_iter_pdf_files(input_dir))

    for child in sorted((p for p in input_dir.iterdir() if p.is_dir()), key=lambda p: _natural_key(p.name)):
        if child.name in SKIP_DIR_NAMES:
            continue
        if _has_any_images(child):
            books.append(child)
        books.extend(_iter_pdf_files(child))
    return books


def _render_pdf_to_images(
    pdf_path: Path, *, render_dir: Path, dpi: int, max_pages: int | None = None
) -> list[Path]:
    try:
        import fitz  # type: ignore[import-not-found]
    except ImportError as exc:
        raise OcrError(
            "PDF uchun PyMuPDF kerak (import 'fitz' xato bo'ldi).\n"
            f"Detali: {exc}\n"
            f"Python: {sys.executable}\n"
            "O'rnatish: python -m pip install pymupdf\n"
            "Conda bo'lsa (tavsiya): conda install -n brb-ocr -c conda-forge pymupdf\n"
            f"PDF: {pdf_path}"
        ) from exc

    render_dir.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(str(pdf_path))
    zoom = dpi / 72.0
    mat = fitz.Matrix(zoom, zoom)

    out_images: list[Path] = []
    limit = doc.page_count if not max_pages else min(doc.page_count, max_pages)
    for idx in range(limit):
        page = doc.load_page(idx)
        pix = page.get_pixmap(matrix=mat, alpha=False)
        out_path = render_dir / f"page_{idx + 1:04d}.png"
        pix.save(str(out_path))
        out_images.append(out_path)

    return out_images


def _paddleocr_init(config: PaddleOcrConfig):
    try:
        import paddle
        import paddle.inference as paddle_infer
        from paddleocr import PaddleOCR
    except ImportError as exc:
        raise OcrError(
            "PaddleOCR/Paddle topilmadi.\n"
            f"Python: {sys.executable}\n"
            "O'rnatish: python -m pip install paddlepaddle paddleocr\n"
        ) from exc

    # Workaround (Windows / Paddle 3.x): paddlex enable_memory_optim() -> create_predictor crash.
    try:
        if hasattr(paddle_infer.Config, "enable_memory_optim"):
            paddle_infer.Config.enable_memory_optim = lambda self, *a, **k: None  # type: ignore[assignment]
    except Exception:
        pass

    # Try to keep CPU stable (avoid PIR/OneDNN crashes)
    os.environ.setdefault("FLAGS_use_mkldnn", "0")
    os.environ.setdefault("FLAGS_use_onednn", "0")
    os.environ.setdefault("FLAGS_enable_pir_api", "0")
    os.environ.setdefault("FLAGS_enable_pir_in_executor", "0")
    os.environ.setdefault("PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK", "True")
    os.environ.setdefault("PADDLE_PDX_ENABLE_MKLDNN_BYDEFAULT", "False")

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

    device = config.device
    if device == "auto":
        device = "gpu" if paddle.device.is_compiled_with_cuda() else "cpu"
    elif device == "gpu" and not paddle.device.is_compiled_with_cuda():
        device = "cpu"

    is_v3 = hasattr(PaddleOCR, "predict")

    def _create_ocr(**kwargs: Any) -> Any:
        try:
            return PaddleOCR(show_log=False, **kwargs)
        except TypeError:
            return PaddleOCR(**kwargs)

    # PaddleOCR 3.x (PaddleX pipeline)
    if is_v3:
        # `safe` profile: disable doc-preprocess/orientation and use stable models for ru.
        if config.profile == "safe" and config.lang.lower() == "ru":
            return (
                _create_ocr(
                    device=device,
                    enable_mkldnn=False,
                    enable_cinn=False,
                    use_textline_orientation=False,
                    use_doc_orientation_classify=False,
                    use_doc_unwarping=False,
                    text_detection_model_name="PP-OCRv5_mobile_det",
                    text_recognition_model_name="eslav_PP-OCRv5_mobile_rec",
                ),
                device,
                True,
            )

        return (
            _create_ocr(
                lang=config.lang,
                device=device,
                enable_mkldnn=False,
                enable_cinn=False,
                use_textline_orientation=(config.profile != "safe"),
                use_doc_orientation_classify=(config.profile != "safe"),
                use_doc_unwarping=(config.profile != "safe"),
            ),
            device,
            True,
        )

    # PaddleOCR 2.x (classic)
    return (
        _create_ocr(
            lang=config.lang,
            use_angle_cls=(config.profile != "safe"),
            use_gpu=(device == "gpu"),
        ),
        device,
        False,
    )


def _paddleocr_page_text(ocr, image_path: Path, *, safe: bool, is_v3: bool) -> str:
    if not is_v3:
        out = ocr.ocr(str(image_path), cls=(not safe))
        if isinstance(out, list) and len(out) == 1 and isinstance(out[0], list):
            out = out[0]
        texts: list[str] = []
        for item in (out or []):
            if not item or len(item) < 2:
                continue
            text_score = item[1]
            t = text_score[0] if isinstance(text_score, (list, tuple)) and text_score else str(text_score)
            if t:
                texts.append(str(t))
        return "\n".join(texts).strip()

    if safe:
        results = list(
            ocr.predict(
                str(image_path),
                use_textline_orientation=False,
                use_doc_orientation_classify=False,
                use_doc_unwarping=False,
            )
        )
    else:
        results = list(ocr.predict(str(image_path)))

    texts: list[str] = []
    for res in results:
        rec_texts: list[str] | None = None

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
            for t in rec_texts:
                if t:
                    texts.append(str(t))
            continue

        # fallback: eski list-of-lists format [[box, [text, score]], ...]
        for line in (res or []):
            if line and len(line) >= 2:
                t = line[1][0] if isinstance(line[1], (list, tuple)) else str(line[1])
                if t:
                    texts.append(str(t))
    return "\n".join(texts).strip()


def _ocr_book(
    book_path: Path,
    *,
    output_dir: Path,
    config: OcrConfig,
    engine: str,
    paddle_config: PaddleOcrConfig | None,
    dry_run: bool,
    include_words: bool,
) -> Path:
    book_id = _book_slug(book_path)
    out_path = output_dir / f"{book_id}.json"

    pages: list[dict[str, Any]] = []
    if book_path.is_dir():
        images = _iter_image_files(book_path)
        if not images:
            raise OcrError(f"Rasmlar topilmadi: {book_path}")

        source: dict[str, Any] = {"type": "folder", "path": str(book_path.resolve())}
        if config.max_pages:
            images = images[: config.max_pages]

        ocr_obj = None
        ocr_device = None
        ocr_is_v3 = True
        if engine == "paddleocr":
            assert paddle_config is not None
            ocr_obj, ocr_device, ocr_is_v3 = _paddleocr_init(paddle_config)
        for i, img in enumerate(images, start=1):
            rel = img.relative_to(book_path)
            page_source: dict[str, Any] = {"type": "image", "path": str(rel).replace("\\", "/")}

            if dry_run:
                page_data: dict[str, Any] = {"index": i, "source": page_source, "text": ""}
                if include_words:
                    page_data["words"] = []
                pages.append(page_data)
                continue

            if engine == "tesseract":
                tsv = _run_tesseract_tsv(img, config)
                words = _parse_tsv(tsv)
                text = _reconstruct_text(words)
            else:
                assert ocr_obj is not None
                assert paddle_config is not None
                words = []
                text = _paddleocr_page_text(
                    ocr_obj,
                    img,
                    safe=(paddle_config.profile == "safe"),
                    is_v3=ocr_is_v3,
                )
            page_data = {"index": i, "source": page_source, "text": text}
            if include_words:
                page_data["words"] = words
            pages.append(page_data)

    elif book_path.is_file() and book_path.suffix.lower() in PDF_EXTS:
        source = {"type": "pdf", "path": str(book_path.resolve())}

        if dry_run:
            page_data = {"index": 1, "source": {"type": "pdf", "page": 1}, "text": ""}
            if include_words:
                page_data["words"] = []
            pages.append(page_data)
        else:
            if engine == "paddleocr":
                assert paddle_config is not None
                ocr_obj, ocr_device, ocr_is_v3 = _paddleocr_init(paddle_config)

                if paddle_config.keep_pdf_renders:
                    render_dir = output_dir / "_renders" / book_id
                    images = _render_pdf_to_images(
                        book_path,
                        render_dir=render_dir,
                        dpi=paddle_config.pdf_dpi,
                        max_pages=paddle_config.max_pages,
                    )
                    for i, img in enumerate(images, start=1):
                        rel = img.relative_to(output_dir)
                        page_source = {"type": "pdf", "page": i, "render": str(rel).replace("\\", "/")}
                        text = _paddleocr_page_text(
                            ocr_obj,
                            img,
                            safe=(paddle_config.profile == "safe"),
                            is_v3=ocr_is_v3,
                        )
                        page_data = {"index": i, "source": page_source, "text": text}
                        if include_words:
                            page_data["words"] = []
                        pages.append(page_data)
                else:
                    with tempfile.TemporaryDirectory(prefix=f"ocr_renders_{book_id}_") as tmp:
                        render_dir = Path(tmp)
                        images = _render_pdf_to_images(
                            book_path,
                            render_dir=render_dir,
                            dpi=paddle_config.pdf_dpi,
                            max_pages=paddle_config.max_pages,
                        )
                        for i, img in enumerate(images, start=1):
                            page_source = {"type": "pdf", "page": i}
                            text = _paddleocr_page_text(
                                ocr_obj,
                                img,
                                safe=(paddle_config.profile == "safe"),
                                is_v3=ocr_is_v3,
                            )
                            page_data = {"index": i, "source": page_source, "text": text}
                            if include_words:
                                page_data["words"] = []
                            pages.append(page_data)
            elif config.keep_pdf_renders:
                render_dir = output_dir / "_renders" / book_id
                images = _render_pdf_to_images(
                    book_path,
                    render_dir=render_dir,
                    dpi=config.pdf_dpi,
                    max_pages=config.max_pages,
                )
                for i, img in enumerate(images, start=1):
                    rel = img.relative_to(output_dir)
                    page_source = {"type": "pdf", "page": i, "render": str(rel).replace("\\", "/")}
                    tsv = _run_tesseract_tsv(img, config)
                    words = _parse_tsv(tsv)
                    text = _reconstruct_text(words)
                    page_data = {"index": i, "source": page_source, "text": text}
                    if include_words:
                        page_data["words"] = words
                    pages.append(page_data)
            else:
                with tempfile.TemporaryDirectory(prefix=f"ocr_renders_{book_id}_") as tmp:
                    render_dir = Path(tmp)
                    images = _render_pdf_to_images(
                        book_path,
                        render_dir=render_dir,
                        dpi=config.pdf_dpi,
                        max_pages=config.max_pages,
                    )
                    for i, img in enumerate(images, start=1):
                        page_source = {"type": "pdf", "page": i}
                        tsv = _run_tesseract_tsv(img, config)
                        words = _parse_tsv(tsv)
                        text = _reconstruct_text(words)
                        page_data = {"index": i, "source": page_source, "text": text}
                        if include_words:
                            page_data["words"] = words
                        pages.append(page_data)
    else:
        raise OcrError(f"Noto'g'ri kitob turi (papka yoki PDF bo'lishi kerak): {book_path}")

    full_text = "\n\n".join(p.get("text", "") for p in pages if p.get("text")).strip()
    data: dict[str, Any] = {
        "schema_version": "1.0",
        "book_id": book_id,
        "source": source,
        "ocr": (
            {
                "engine": "tesseract",
                "tesseract_path": str(config.tesseract_path),
                "lang": config.lang,
                "psm": config.psm,
                "oem": config.oem,
                "extra_args": list(config.extra_args),
                "pdf_dpi": config.pdf_dpi,
                "keep_pdf_renders": config.keep_pdf_renders,
                "created_at": _utc_now_iso(),
            }
            if engine == "tesseract"
            else {
                "engine": "paddleocr",
                "lang": (paddle_config.lang if paddle_config else config.lang),
                "device": ocr_device,
                "profile": (paddle_config.profile if paddle_config else "safe"),
                "pdf_dpi": (paddle_config.pdf_dpi if paddle_config else config.pdf_dpi),
                "keep_pdf_renders": (paddle_config.keep_pdf_renders if paddle_config else config.keep_pdf_renders),
                "created_at": _utc_now_iso(),
            }
        ),
        "pages": pages,
        "full_text": full_text,
    }
    _write_json(out_path, data)
    return out_path


def _parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="OCR (Uzbek) -> book JSON. Input: folder (images/PDF) yoki bitta PDF. Output: one JSON per book.",
    )
    parser.add_argument(
        "--input",
        default=str(Path(__file__).resolve().parent),
        help="Papka yoki PDF (default: OCR/). Ichida rasmlar/PDF yoki rasmlar bor subpapkalar bo'lishi mumkin.",
    )
    parser.add_argument(
        "--output",
        default=str(Path(__file__).resolve().parent / "out"),
        help="Natija JSON papkasi (default: OCR/out).",
    )
    parser.add_argument(
        "--tesseract",
        default=None,
        help="tesseract.exe yo'li (ixtiyoriy). Topilmasa, PATH va odatiy joylardan qidiradi.",
    )
    parser.add_argument(
        "--engine",
        default="auto",
        choices=["auto", "tesseract", "paddleocr"],
        help="OCR engine: auto=tesseract bo'lsa ishlatadi, bo'lmasa PaddleOCR. (default: auto)",
    )
    parser.add_argument(
        "--lang",
        default="uzb",
        help="Til kodi. Tesseract: uzb+rus; PaddleOCR: ru, en, etc. (default: uzb)",
    )
    parser.add_argument("--psm", type=int, default=6, help="Tesseract --psm (default: 6).")
    parser.add_argument("--oem", type=int, default=1, help="Tesseract --oem (default: 1).")
    parser.add_argument(
        "--extra-arg",
        action="append",
        default=[],
        nargs="+",
        help="Tesseract ga qo'shimcha argument (ko'p marta berish mumkin). Masalan: -c preserve_interword_spaces=1",
    )
    parser.add_argument("--pdf-dpi", type=int, default=300, help="PDF sahifalarni rasmga render qilish DPI (default: 300).")
    parser.add_argument("--max-pages", type=int, default=0, help="0 = hammasi, aks holda limit (masalan: 10).")
    parser.add_argument(
        "--keep-pdf-renders",
        action="store_true",
        help="PDF render qilingan rasmlarni OCR/out/_renders/ ichida saqlab qo'yadi.",
    )
    parser.add_argument(
        "--device",
        default="auto",
        choices=["auto", "cpu", "gpu"],
        help="PaddleOCR uchun qurilma (tesseract'da e'tiborga olinmaydi). default: auto",
    )
    parser.add_argument(
        "--profile",
        default="safe",
        choices=["safe", "full"],
        help="PaddleOCR: safe=stabil, full=ko'proq modullar (ba'zan crash). default: safe",
    )
    parser.add_argument("--no-words", action="store_true", help="Word-level bbox/conf ni JSON ga qo'shmaslik.")
    parser.add_argument("--dry-run", action="store_true", help="OCR qilmaydi; faqat kitoblarni topib JSON skeleton yozadi.")
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = _parse_args(argv)

    input_path = Path(args.input).expanduser().resolve()
    output_dir = Path(args.output).expanduser().resolve()

    if not input_path.exists():
        print(f"Xato: input topilmadi: {input_path}", file=sys.stderr)
        return 2
    if input_path.is_file() and input_path.suffix.lower() not in PDF_EXTS:
        print(f"Xato: input fayl faqat PDF bo'lishi kerak: {input_path}", file=sys.stderr)
        return 2

    engine = str(args.engine)
    tesseract_path = _find_tesseract(args.tesseract)
    if engine == "auto":
        if tesseract_path and _guess_tessdata_prefix(tesseract_path):
            engine = "tesseract"
        else:
            engine = "paddleocr"

    if engine == "tesseract" and not args.dry_run:
        if not tesseract_path:
            if args.tesseract:
                print(f"Xato: tesseract topilmadi (--tesseract yo'li mavjud emas): {args.tesseract}", file=sys.stderr)
            else:
                print("Xato: tesseract topilmadi.", file=sys.stderr)
            print(
                "O'rnatish: https://github.com/UB-Mannheim/tesseract/wiki (Windows build) yoki boshqa manba.\n"
                "Yoki: --engine paddleocr ishlating.",
                file=sys.stderr,
            )
            return 2

        tessdata_prefix = _guess_tessdata_prefix(tesseract_path)
        if not tessdata_prefix:
            print(
                "Xato: Tesseract tessdata topilmadi (TESSDATA_PREFIX yo'q yoki *.traineddata yo'q).\n"
                f"Tesseract: {tesseract_path}\n"
                "Tavsiya: Windows installer (UB Mannheim) o'rnating yoki `TESSDATA_PREFIX` ni tessdata papkaga qo'ying.\n"
                "Yoki: --engine paddleocr ishlating.",
                file=sys.stderr,
            )
            return 2

    config = OcrConfig(
        tesseract_path=tesseract_path or Path("tesseract"),
        lang=args.lang,
        psm=args.psm,
        oem=args.oem,
        extra_args=tuple(token for group in args.extra_arg for token in group),
        pdf_dpi=args.pdf_dpi,
        keep_pdf_renders=bool(args.keep_pdf_renders),
        max_pages=(int(args.max_pages) or None),
    )
    paddle_config = PaddleOcrConfig(
        lang=str(args.lang),
        device=str(args.device),
        profile=str(args.profile),
        pdf_dpi=int(args.pdf_dpi),
        keep_pdf_renders=bool(args.keep_pdf_renders),
        max_pages=(int(args.max_pages) or None),
    )

    if input_path.is_file():
        books = [input_path]
        index_input_value = str(input_path)
    else:
        if not input_path.is_dir():
            print(f"Xato: input papka ham emas: {input_path}", file=sys.stderr)
            return 2
        books = _discover_books(input_path)
        index_input_value = str(input_path)
    if not books:
        print(
            f"Xato: kitob topilmadi. {input_path} ichiga rasmlar/PDF qo'ying yoki rasmlar bor subpapka yarating.",
            file=sys.stderr,
        )
        return 2

    include_words = not args.no_words
    written: list[Path] = []
    for book in books:
        try:
            out_path = _ocr_book(
                book,
                output_dir=output_dir,
                config=config,
                engine=engine,
                paddle_config=paddle_config,
                dry_run=args.dry_run,
                include_words=include_words,
            )
            written.append(out_path)
            print(f"OK: {book} -> {out_path}")
        except OcrError as exc:
            print(f"Xato: {book}: {exc}", file=sys.stderr)

    if not written:
        return 1

    index_path = output_dir / "books_index.json"
    _write_json(
        index_path,
        {
            "schema_version": "1.0",
            "generated_at": _utc_now_iso(),
            "input": index_input_value,
            "output": str(output_dir),
            "books": [str(p) for p in written],
        },
    )
    print(f"Index: {index_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
