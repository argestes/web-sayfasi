"""Package only the public skill files, never local runtimes or configs."""
import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

FILES = {
    "markdown-to-pdf": ("SKILL.md", "requirements.txt", "agents/openai.yaml",
                        "assets/jekyll/document.css", "examples/example.md",
                        "scripts/convert.py", "scripts/convert.sh", "scripts/setup.sh"),
    "markdown-printing": ("SKILL.md", "scripts/print_markdown.py"),
}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for skill, names in FILES.items():
        with ZipFile(args.output / (skill + ".zip"), "w", compression=ZIP_DEFLATED) as archive:
            for name in names:
                source = args.source / "skills" / skill / name
                if not source.is_file() or source.is_symlink():
                    raise ValueError(f"Missing or invalid public asset: {skill}/{name}")
                archive.write(source, f"{skill}/{name}")
