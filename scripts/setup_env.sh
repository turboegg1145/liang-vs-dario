#!/usr/bin/env bash
set -euo pipefail

# 《封号 · 七棺篇》V2 一键环境初始化脚本（Ubuntu 24.04 / WSL2）
# 用法:
#   bash scripts/setup_env.sh               # 创建 .venv、安装 Python 依赖并自检
#   bash scripts/setup_env.sh --install-apt # 先通过 apt 安装系统级依赖（FFmpeg、Noto CJK、GL/X11 库）

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

INSTALL_APT=0
USE_LOCK=0
for arg in "$@"; do
  case "$arg" in
    --install-apt) INSTALL_APT=1 ;;
    --lock) USE_LOCK=1 ;;
    -h|--help)
      echo "Usage: bash scripts/setup_env.sh [--install-apt] [--lock]"
      echo "  --install-apt  Install Ubuntu 24.04 system packages from environment/apt-packages.txt"
      echo "  --lock         Install from requirements-lock.txt (exact transitive pins)"
      exit 0
      ;;
    *)
      echo "Unknown option: $arg" >&2
      exit 1
      ;;
  esac
done

if [[ "$INSTALL_APT" -eq 1 ]]; then
  if ! command -v apt-get >/dev/null 2>&1; then
    echo "apt-get not found; please install packages listed in environment/apt-packages.txt manually." >&2
    exit 1
  fi
  echo "[1/3] Installing Ubuntu system dependencies..."
  SUDO=""
  if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then
    SUDO="sudo"
  fi
  $SUDO apt-get update
  grep -vE '^\s*(#|$)' environment/apt-packages.txt | xargs $SUDO apt-get install -y --no-install-recommends
fi

REQ_FILE="seal/requirements.txt"
if [[ "$USE_LOCK" -eq 1 && -f "requirements-lock.txt" ]]; then
  REQ_FILE="requirements-lock.txt"
fi

echo "[2/3] Setting up Python 3.12 virtual environment in .venv ..."
if command -v uv >/dev/null 2>&1; then
  uv venv --python 3.12 .venv
  uv pip install --python .venv/bin/python -r "$REQ_FILE"
else
  PYTHON_BIN="$(command -v python3.12 || command -v python3)"
  "$PYTHON_BIN" -m venv .venv
  .venv/bin/python -m pip install --upgrade pip
  .venv/bin/python -m pip install -r "$REQ_FILE"
fi

echo "[3/3] Running environment preflight check..."
.venv/bin/python scripts/check_env.py
