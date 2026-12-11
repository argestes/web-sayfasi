---
name: markdown-to-pdf
description: Convert local Markdown to HTML and PDF with the same A4 template on macOS or Windows. Use for digital PDFs or for a grayscale PDF requested by the markdown-printing skill; this skill never prints.
---

# Markdown to PDF

Use Python 3.10+ and Chromium. Once per Python environment, run `python -m pip install -r <skill-dir>/requirements.txt` and `python -m playwright install chromium`. On macOS use `python3` or your virtual environment's Python. Existing Edge or Chrome can be selected with `--browser msedge` or `--browser chrome`; no bundled browser is needed with those flags.

```sh
python <skill-dir>/scripts/convert.py document.md --output-dir output
```

The outputs share the same template. Digital output is in color; `--grayscale` renders one grayscale PDF and matching HTML, including embedded images. Use `--assets-dir` to permit local raster images under that folder. Remote images and active HTML are blocked. Use `--title` and `--lang` to override metadata; use `--overwrite` only when replacing existing outputs is intended.

Inspect the PDF for missing text, clipped content and page breaks before delivering it. Do not submit a print job from this skill.
