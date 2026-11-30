"""Check the visible source hash in a built page."""

import hashlib
import sys
from html.parser import HTMLParser
from pathlib import Path


class CodeText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_code = False
        self.values = []

    def handle_starttag(self, tag, attrs):
        if tag == "code":
            self.in_code = True

    def handle_endtag(self, tag):
        if tag == "code":
            self.in_code = False

    def handle_data(self, text):
        if self.in_code:
            self.values.append(text)


def verify(source, output):
    digest = hashlib.sha256(Path(source).read_bytes()).hexdigest()
    page = CodeText()
    page.feed(Path(output).read_text())
    if digest not in page.values:
        raise ValueError("Built page does not display the exact Markdown source hash")
    return digest


if __name__ == "__main__":
    print(verify(sys.argv[1], sys.argv[2]))
