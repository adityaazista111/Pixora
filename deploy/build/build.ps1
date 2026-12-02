# Build the PIXORA images from source. Run from anywhere:
#   powershell -File pixora-app\build\build.ps1
# Needs the base images tagged locally first (see ..\README.md, "Base images").
param([string]$Version = "v3.4.2")
$ErrorActionPreference = "Stop"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
# Source sits in ..\..\pixora locally, and at the repository root (..\..) in the published repo
$local = Join-Path $here "..\..\pixora"
$src = if (Test-Path (Join-Path $local "server\Dockerfile")) { Resolve-Path $local } else { Resolve-Path (Join-Path $here "..\..") }

# 1. Server: API, web UI, CLI and plugins (server\Dockerfile)
docker build -f "$src\server\Dockerfile" --build-arg BUILD_ID=pixora -t "pixora-server:$Version" $src
if ($LASTEXITCODE -ne 0) { throw "server image build failed" }

# 2. Machine learning with CUDA (CLIP smart search, faces, OCR)
docker build -f "$src\machine-learning\Dockerfile" --build-arg DEVICE=cuda --build-arg BUILD_ID=pixora -t "pixora-machine-learning:$Version-cuda" "$src\machine-learning"
if ($LASTEXITCODE -ne 0) { throw "machine-learning image build failed" }

Write-Host "Built pixora-server:$Version and pixora-machine-learning:$Version-cuda"
