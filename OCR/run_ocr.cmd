@echo off
setlocal EnableExtensions

REM Simple runner: OCR -> book JSON (Uzbek)
REM Usage:
REM   OCR\run_ocr.cmd
REM   OCR\run_ocr.cmd --input OCR --output OCR\out --lang uzb

where conda >nul 2>nul
if errorlevel 1 (
  echo Xato: conda topilmadi. Anaconda/Miniconda o'rnating yoki PATH ga qo'shing.
  exit /b 2
)

conda env list | findstr /i /c:"brb-ocr" >nul 2>nul
if errorlevel 1 (
  echo brb-ocr env topilmadi. O'rnatilyapti ^(tesseract + pymupdf^)...
  conda create -y -n brb-ocr -c conda-forge python=3.13 tesseract pymupdf
  if errorlevel 1 (
    echo Xato: brb-ocr env yaratilmadi.
    exit /b 2
  )
)

conda run -n brb-ocr python "%~dp0ocr_to_book_json.py" --no-words %*
