@echo off
setlocal EnableExtensions EnableDelayedExpansion

REM Keep only two OCR result folders under OCR\out:
REM   - paddleocr      (CPU)
REM   - paddleocr_gpu  (GPU)
REM Everything else (folders) will be deleted.

set "OUTDIR=%~dp0out"
if not exist "%OUTDIR%" (
  echo Xato: out papka topilmadi: %OUTDIR%
  exit /b 2
)

for /d %%D in ("%OUTDIR%\\*") do (
  set "NAME=%%~nxD"
  if /I not "!NAME!"=="paddleocr" if /I not "!NAME!"=="paddleocr_gpu" (
    echo deleting %%D
    rmdir /s /q "%%D" 2>nul
  )
)

echo.
echo Remaining folders:
dir /ad /b "%OUTDIR%"

endlocal
