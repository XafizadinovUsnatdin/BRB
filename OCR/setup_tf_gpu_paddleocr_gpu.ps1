Param(
  [string]$EnvName = "tf-gpu",
  [string]$WheelUrl = "https://paddle-wheel.bj.bcebos.com/2.6.1/windows/windows-gpu-cuda12.0-cudnn8.9.1-mkl-avx-vs2019/paddlepaddle_gpu-2.6.1.post120-cp38-cp38-win_amd64.whl"
)

$ErrorActionPreference = "Stop"

$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$wheelsDir = Join-Path $PSScriptRoot "_wheels"
New-Item -ItemType Directory -Force -Path $wheelsDir | Out-Null

$wheelName = Split-Path $WheelUrl -Leaf
$wheelPath = Join-Path $wheelsDir $wheelName

Write-Host "Repo: $repoRoot"
Write-Host "Conda env: $EnvName"

if (-not (Get-Command conda -ErrorAction SilentlyContinue)) {
  throw "conda topilmadi. Anaconda/Miniconda o'rnating yoki PATH ga qo'shing."
}

conda env list | Select-String -SimpleMatch $EnvName | Out-Null

if (-not (Test-Path $wheelPath)) {
  Write-Host "Downloading wheel -> $wheelPath"
  Start-BitsTransfer -Source $WheelUrl -Destination $wheelPath
}

Write-Host "Installing deps in conda env..."
conda run -n $EnvName python -m pip install --upgrade pip
conda run -n $EnvName python -m pip install --only-binary=:all: lmdb==1.4.1
conda run -n $EnvName python -m pip install $wheelPath
conda run -n $EnvName python -m pip install paddleocr==2.10.0 pymupdf

Write-Host "Verify:"
conda run -n $EnvName python -c "import paddle; print('paddle', paddle.__version__, 'cuda', paddle.device.is_compiled_with_cuda())"

