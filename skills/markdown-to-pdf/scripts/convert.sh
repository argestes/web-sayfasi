#!/bin/sh
set -eu
skill_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
runtime="${CODEX_HOME:-$HOME/.codex}/skill-runtimes/markdown-to-pdf"
if [ -x "$runtime/python/bin/python3" ] && [ -d "$runtime/ruby" ]; then
  export BUNDLE_PATH="$runtime/ruby"
  exec "$runtime/python/bin/python3" "$skill_dir/scripts/convert.py" "$@"
fi
exec python3 "$skill_dir/scripts/convert.py" "$@"
