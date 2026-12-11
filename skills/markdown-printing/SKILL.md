---
name: markdown-printing
description: Prepare a grayscale PDF from local Markdown and submit it to a named printer on macOS or Windows. Use when printing is requested, not for digital PDF export.
---

# Markdown Printing

Install the sibling `markdown-to-pdf` skill and its dependencies first. On macOS use a configured CUPS queue. On Windows use a configured Windows queue and SumatraPDF (on PATH, in its standard installation folder, or supplied via `--sumatra`).

1. Prepare and inspect a single grayscale A4 PDF. No paper is used at this step. Add `--assets-dir` for local images or `--browser msedge` for an installed browser when needed.
2. Submit that exact PDF only when the user has authorized printing and the named printer is correct. Use `send ... --dry-run` to inspect the chosen command without printing. Do not silently switch to the default printer or retry an uncertain result.
3. Report submission, not physical output, unless the printout was verified.

```sh
python <printing-skill-dir>/scripts/print_markdown.py prepare document.md --output-dir output
python <printing-skill-dir>/scripts/print_markdown.py send output/document-grayscale.pdf --printer "Exact queue name" --dry-run
python <printing-skill-dir>/scripts/print_markdown.py send output/document-grayscale.pdf --printer "Exact queue name"
```
