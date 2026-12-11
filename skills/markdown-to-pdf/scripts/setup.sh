#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RUNTIME="${MARKDOWN_PDF_VENV:-$HOME/.codex/skill-runtimes/markdown-to-pdf/portable}"
python3 -m venv "$RUNTIME"
"$RUNTIME/bin/python" -m pip install -r "$ROOT/requirements.txt"
"$RUNTIME/bin/python" -m playwright install chromium
