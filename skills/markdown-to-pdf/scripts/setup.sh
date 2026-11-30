#!/bin/sh
set -eu
skill_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
runtime="${CODEX_HOME:-$HOME/.codex}/skill-runtimes/markdown-to-pdf"
python3 -m venv "$runtime/python"
"$runtime/python/bin/python3" -m pip install -r "$skill_dir/requirements.txt"
BUNDLE_PATH="$runtime/ruby" bundle install --gemfile "$skill_dir/Gemfile"
printf 'Markdown to PDF dependencies installed.\n'
