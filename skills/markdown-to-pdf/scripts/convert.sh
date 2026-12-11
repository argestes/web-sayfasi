#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
RUNTIME="${MARKDOWN_PDF_VENV:-$HOME/.codex/skill-runtimes/markdown-to-pdf/portable}"
PY="$RUNTIME/bin/python"
if [ ! -x "$PY" ]; then PY=python3; fi
exec "$PY" "$ROOT/scripts/convert.py" "$@"
