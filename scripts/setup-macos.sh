#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
if ! command -v python3.11 >/dev/null; then
    echo '请先安装 Python 3.11，再重新运行此脚本。' >&2
    exit 1
fi
python3.11 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt -r requirements-desktop.txt
.venv/bin/python -m pip check
echo '安装完成。运行 ./start-desktop.command 打开有度。'
