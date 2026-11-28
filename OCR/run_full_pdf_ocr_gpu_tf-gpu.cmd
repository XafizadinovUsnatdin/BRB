@echo off
setlocal EnableExtensions

REM Runner: Full PDF OCR (PaddleOCR) on GPU via conda env `tf-gpu`
REM Usage:
REM   OCR\run_full_pdf_ocr_gpu_tf-gpu.cmd --pdf "OCR\books\1771707798.pdf" --max-pages 20

where conda >nul 2>nul
if errorlevel 1 (
  echo Xato: conda topilmadi. Anaconda/Miniconda o'rnating yoki PATH ga qo'shing.
  exit /b 2
)

conda env list | findstr /i /c:"tf-gpu" >nul 2>nul
if errorlevel 1 (
  echo Xato: tf-gpu env topilmadi.
  exit /b 2
)

REM IMPORTANT: if a Python venv is active, `python` on PATH may point to the venv.
REM Use the absolute python.exe from the conda env to avoid mixing `.venv` packages.
for /f "usebackq delims=" %%B in (`conda info --base`) do set "CONDA_BASE=%%B"
set "TF_GPU_PY=%CONDA_BASE%\envs\tf-gpu\python.exe"
if not exist "%TF_GPU_PY%" (
  echo Xato: tf-gpu python topilmadi: %TF_GPU_PY%
  exit /b 2
)

set "PYTHONPATH="
set "PYTHONHOME="
set "VIRTUAL_ENV="

conda run -n tf-gpu "%TF_GPU_PY%" "%~dp0full_pdf_ocr.py" --device gpu --profile safe %*
