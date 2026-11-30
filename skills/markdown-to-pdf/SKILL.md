---
name: markdown-to-pdf
description: "Convert local Markdown documents into HTML and PDF with the shared Jekyll template. Use for Markdown to PDF requests; use a general PDF workflow for editing existing PDFs or filling forms."
---

# Markdown to PDF

Produce an HTML document and a real PDF from the same Jekyll template. Preserve the document's language and content.

## Run

Use Python 3.10+, Ruby 3.1+, Bundler, and Pango. The setup command installs Jekyll and WeasyPrint in the personal Codex skill runtime directory. With an existing dependency environment, invoke `scripts/convert.py` directly instead.

```sh
bash "$SKILL_DIR/scripts/setup.sh"
bash "$SKILL_DIR/scripts/convert.sh" document.md --output-dir output/pdf
```

`SKILL_DIR` is this skill's directory. The command prints the final HTML and PDF paths. The output stem defaults to the input filename. Use `--title` or `--lang` when the document needs explicit metadata. Standard YAML front matter can supply `title` and `lang`.

For local images, pass `--assets-dir` with their allowed directory. The converter embeds permitted raster images in the HTML. It blocks remote resource loads and active HTML. Links remain clickable. Liquid expressions in the input remain text.

## Template and checks

The shared layout and CSS are in `assets/jekyll/`. Change these files when the user requests a reusable style change. Use `examples/example.md` to check Turkish characters, headings, lists, links, code blocks, and tables.

Render every PDF page with Poppler and inspect the images before delivery:

```sh
pdftoppm -r 120 -png output/pdf/document.pdf output/pdf/document-page
```

Check page breaks, table widths, code wrapping, and glyphs. Extract representative text with `pdftotext` to check content. Correct the template or content when either check fails, then regenerate both outputs. Report the final PDF and HTML paths and any remaining limitation.

The converter uses an isolated Jekyll source directory. It reads document metadata but runs only the bundled template. The skill does not provide a web upload service or change a site's deployment.
