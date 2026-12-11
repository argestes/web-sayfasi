"""Render local Markdown to HTML and a printable PDF on macOS or Windows."""

import argparse
import base64
import html
from io import BytesIO
import mimetypes
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

SKILL = Path(__file__).resolve().parents[1]
TAGS = set("h1 h2 h3 h4 h5 h6 p br hr ul ol li dl dt dd strong em b i del s blockquote pre code table thead tbody tfoot tr th td a img div span sup sub input".split())
VOID = {"br", "hr", "img", "input"}
SUPPRESS = {"script", "style", "iframe", "object", "embed", "form"}


class DocumentBody(HTMLParser):
    def __init__(self, input_path, asset_root, grayscale=False):
        super().__init__(convert_charrefs=True)
        self.input_path, self.asset_root = input_path, asset_root
        self.grayscale = grayscale
        self.inside, self.suppressed, self.parts = False, 0, []

    def image(self, value):
        url = urlsplit(value)
        if url.scheme or url.netloc or self.asset_root is None:
            raise ValueError("Images require local files and --assets-dir")
        path = (self.input_path.parent / unquote(url.path)).resolve()
        if not path.is_relative_to(self.asset_root) or not path.is_file():
            raise ValueError("Image is outside --assets-dir")
        kind = mimetypes.guess_type(path.name)[0]
        if kind not in {"image/png", "image/jpeg", "image/gif", "image/webp"}:
            raise ValueError("Use a PNG, JPEG, GIF, or WebP image")
        if path.stat().st_size > 10 * 1024 * 1024:
            raise ValueError("Image exceeds 10 MiB")
        data = path.read_bytes()
        if self.grayscale:
            from PIL import Image, ImageOps
            with Image.open(BytesIO(data)) as image:
                rgba = ImageOps.exif_transpose(image).convert("RGBA")
                gray = Image.merge("LA", (ImageOps.grayscale(rgba), rgba.getchannel("A")))
                output = BytesIO()
                gray.save(output, format="PNG")
                data, kind = output.getvalue(), "image/png"
        return "data:" + kind + ";base64," + base64.b64encode(data).decode()

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.inside = True
            return
        if not self.inside:
            return
        if tag in SUPPRESS:
            self.suppressed += 1
            return
        if self.suppressed or tag not in TAGS:
            return
        clean = []
        for key, value in attrs:
            value = value or ""
            if key in {"id", "class", "title", "alt"}:
                clean.append((key, value))
            elif tag == "a" and key == "href":
                if urlsplit(value).scheme.lower() not in {"", "https", "http", "mailto"}:
                    raise ValueError("Unsupported link protocol")
                clean.append((key, value))
            elif tag == "img" and key == "src":
                clean.append((key, self.image(value)))
            elif key in {"colspan", "rowspan", "start"} and value.isdigit():
                clean.append((key, value))
            elif tag == "input" and key in {"type", "checked", "disabled"}:
                if key != "type" or value == "checkbox":
                    clean.append((key, value))
        if tag == "input":
            clean = [(k, v) for k, v in clean if k != "type"] + [("type", "checkbox"), ("disabled", "")]
        attributes = "".join(f' {k}="{html.escape(v, quote=True)}"' for k, v in clean)
        self.parts.append(f"<{tag}{attributes}>")

    def handle_endtag(self, tag):
        if tag == "main":
            self.inside = False
            return
        if not self.inside:
            return
        if tag in SUPPRESS and self.suppressed:
            self.suppressed -= 1
        elif not self.suppressed and tag in TAGS and tag not in VOID:
            self.parts.append(f"</{tag}>")

    def handle_data(self, value):
        if self.inside and not self.suppressed:
            self.parts.append(html.escape(value))


def convert(args):
    from markdown_it import MarkdownIt
    from playwright.sync_api import sync_playwright
    import yaml

    source = args.input.expanduser().resolve(strict=True)
    output = args.output_dir.expanduser().resolve()
    output.mkdir(parents=True, exist_ok=True)
    stem = args.stem or source.stem
    if not stem or stem in {".", ".."} or any(c in stem for c in '/\\\\\x00\r\n:<>|?*"'):
        raise ValueError("Output stem must be a portable filename")
    html_path, pdf_path = output / (stem + ".html"), output / (stem + ".pdf")
    if not args.overwrite and (html_path.exists() or pdf_path.exists()):
        raise ValueError("Output exists; choose another stem or pass --overwrite")

    markdown = source.read_text(encoding="utf-8-sig")
    metadata = {}
    front = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", markdown, re.S)
    if front:
        metadata = yaml.safe_load(front[1]) or {}
        if not isinstance(metadata, dict):
            raise ValueError("YAML front matter must be a mapping")
        markdown = markdown[front.end():]
    title = html.escape(str(args.title or metadata.get("title") or source.stem), quote=True)
    lang = html.escape(str(args.lang or metadata.get("lang") or "en"), quote=True)
    rendered = MarkdownIt("commonmark", {"html": False}).enable("table").enable("strikethrough").render(markdown)
    root = args.assets_dir.expanduser().resolve(strict=True) if args.assets_dir else None
    sanitizer = DocumentBody(source, root, args.grayscale)
    sanitizer.feed("<main>" + rendered + "</main>")
    sanitizer.close()
    css = (SKILL / "assets/jekyll/document.css").read_text(encoding="utf-8")
    if args.grayscale:
        css += """\n@page { @bottom-right { color: #555; } }
* { color: #000 !important; border-color: #888 !important; }
body { background: #fff; }
code, pre, th { background: #eee; }
pre code { background: none; }"""
    csp = "default-src 'none'; img-src data:; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'"
    document = (f'<!doctype html>\n<html lang="{lang}"><head><meta charset="utf-8">'
                f'<meta http-equiv="Content-Security-Policy" content="{csp}">'
                f'<title>{title}</title><style>{css}</style></head><body><main>'
                + "".join(sanitizer.parts) + "</main></body></html>\n")
    with sync_playwright() as playwright:
        options = {} if args.browser == "chromium" else {"channel": args.browser}
        browser = playwright.chromium.launch(**options)
        try:
            context = browser.new_context(offline=True, java_script_enabled=False, service_workers="block")
            context.route("**/*", lambda request: request.abort())
            page = context.new_page()
            page.set_content(document, wait_until="load", timeout=15000)
            pdf = page.pdf(print_background=True, prefer_css_page_size=True)
        finally:
            browser.close()
    if not pdf.startswith(b"%PDF-"):
        raise ValueError("Renderer returned an invalid PDF")
    html_path.write_text(document, encoding="utf-8")
    pdf_path.write_bytes(pdf)
    print("HTML:", html_path)
    print("PDF:", pdf_path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("output/pdf"))
    parser.add_argument("--stem")
    parser.add_argument("--title")
    parser.add_argument("--lang")
    parser.add_argument("--assets-dir", type=Path)
    parser.add_argument("--browser", choices=["chromium", "chrome", "msedge"], default="chromium")
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--grayscale", action="store_true")
    args = parser.parse_args()
    try:
        convert(args)
    except (ValueError, OSError, ImportError) as error:
        parser.exit(1, f"Conversion failed: {error}\n")


if __name__ == "__main__":
    main()
