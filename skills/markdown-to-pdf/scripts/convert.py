"""Render local Markdown through Jekyll and print the same HTML with WeasyPrint."""

import argparse
import base64
import html
import mimetypes
import os
import re
import subprocess
import tempfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

SKILL = Path(__file__).resolve().parents[1]
TAGS = set("h1 h2 h3 h4 h5 h6 p br hr ul ol li dl dt dd strong em b i del s blockquote pre code table thead tbody tfoot tr th td a img div span sup sub input".split())
VOID = {"br", "hr", "img", "input"}
SUPPRESS = {"script", "style", "iframe", "object", "embed", "form"}


class DocumentBody(HTMLParser):
    def __init__(self, input_path, asset_root):
        super().__init__(convert_charrefs=True)
        self.input_path, self.asset_root = input_path, asset_root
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
        return "data:" + kind + ";base64," + base64.b64encode(path.read_bytes()).decode()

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
    # Homebrew libraries need an explicit search path on some macOS Python builds.
    if os.sys.platform == "darwin" and not os.environ.get("DYLD_FALLBACK_LIBRARY_PATH"):
        libraries = [str(p) for p in [Path("/opt/homebrew/lib"), Path("/usr/local/lib")] if p.is_dir()]
        os.environ["DYLD_FALLBACK_LIBRARY_PATH"] = ":".join(libraries)
    cache = Path(os.environ.setdefault("XDG_CACHE_HOME", str(Path(tempfile.gettempdir()) / "markdown-to-pdf-cache")))
    cache.mkdir(parents=True, exist_ok=True)
    from weasyprint import HTML
    from weasyprint.urls import URLFetcher

    source = args.input.expanduser().resolve()
    if not source.is_file():
        raise ValueError("Input Markdown file does not exist")
    output = args.output_dir.expanduser().resolve()
    output.mkdir(parents=True, exist_ok=True)
    stem = args.stem or source.stem
    if not stem or stem in {".", ".."} or any(c in stem for c in "/\\\x00\r\n"):
        raise ValueError("Output stem must be a filename without a directory")
    html_path, pdf_path = output / (stem + ".html"), output / (stem + ".pdf")
    if not args.overwrite and (html_path.exists() or pdf_path.exists()):
        raise ValueError("Output exists; choose another stem or pass --overwrite")
    env = os.environ.copy()
    env["BUNDLE_GEMFILE"] = str(args.gemfile.expanduser().resolve())
    with tempfile.TemporaryDirectory(prefix="markdown-to-pdf-") as work:
        draft = Path(work) / "document.html"
        subprocess.run(["bundle", "exec", "ruby", str(SKILL / "scripts/render.rb"),
                        str(source), str(draft), str(SKILL / "assets/jekyll"), args.title or "", args.lang or ""],
                       cwd=SKILL, env=env, check=True)
        document = draft.read_text()
        body = DocumentBody(source, args.assets_dir.expanduser().resolve() if args.assets_dir else None)
        body.feed(document)
        before, content = document.split("<main>", 1)
        _, after = content.rsplit("</main>", 1)
        document = before + "<main>" + "".join(body.parts) + "</main>" + after
        resource_errors = []
        embedded_fetcher = URLFetcher(allowed_protocols={"data"}, allow_redirects=False)

        def fetch(url, *positional, **kwargs):
            if not url.startswith("data:"):
                resource_errors.append("External resource blocked")
                raise ValueError("Only embedded resources can be rendered")
            return embedded_fetcher.fetch(url, *positional, **kwargs)

        pdf = HTML(string=document, url_fetcher=fetch).write_pdf()
        if resource_errors:
            raise ValueError("Document requested external resources")
        if not pdf.startswith(b"%PDF-"):
            raise ValueError("PDF renderer returned an invalid document")
        html_path.write_text(document)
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
    parser.add_argument("--gemfile", type=Path, default=SKILL / "Gemfile")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    try:
        convert(args)
    except (ValueError, OSError, ImportError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Conversion failed: {error}\n")


if __name__ == "__main__":
    main()
