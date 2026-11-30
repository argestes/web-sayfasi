import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/markdown-to-pdf/scripts/convert.py"
spec = importlib.util.spec_from_file_location("markdown_to_pdf", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class MarkdownHTMLTests(unittest.TestCase):
    def parser(self, root=None):
        return module.DocumentBody(Path("/tmp/document.md"), root)

    def test_script_and_active_attributes_are_removed(self):
        parser = self.parser()
        parser.feed('<main><h1 onclick="alert(1)">Hello</h1><script>secret()</script><p>Body</p></main>')
        output = "".join(parser.parts)
        self.assertIn("<h1>Hello</h1>", output)
        self.assertIn("<p>Body</p>", output)
        self.assertNotIn("secret", output)
        self.assertNotIn("onclick", output)

    def test_links_remain_clickable(self):
        parser = self.parser()
        parser.feed('<main><a href="https://example.com/">Link</a></main>')
        self.assertIn('href="https://example.com/"', "".join(parser.parts))

    def test_remote_images_are_rejected(self):
        parser = self.parser()
        with self.assertRaises(ValueError):
            parser.feed('<main><img src="https://example.com/image.png"></main>')

    def test_javascript_links_are_rejected(self):
        parser = self.parser()
        with self.assertRaises(ValueError):
            parser.feed('<main><a href="javascript:alert(1)">Bad link</a></main>')

    def test_local_images_must_stay_in_the_allowed_folder(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            allowed = root / "allowed"
            allowed.mkdir()
            (root / "outside.png").write_bytes(b"not an allowed image")
            parser = module.DocumentBody(root / "document.md", allowed)
            with self.assertRaises(ValueError):
                parser.image("outside.png")


if __name__ == "__main__":
    unittest.main()
