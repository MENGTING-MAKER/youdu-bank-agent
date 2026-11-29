#!/bin/bash
set -eu
cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then
    echo '请先在项目目录运行 bash scripts/setup-macos.sh。' >&2
    exit 1
fi
exec .venv/bin/python desktop/app.py "$@"
