"""Prepare one grayscale Markdown PDF, then optionally submit the reviewed file."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys


def sumatra_path(override=None):
    if override:
        path = Path(override).expanduser()
        if not path.is_file():
            raise ValueError("SumatraPDF executable not found at --sumatra")
        return str(path.resolve())
    executable = shutil.which("SumatraPDF.exe")
    if executable:
        return executable
    for var, suffix in (("LOCALAPPDATA", ("SumatraPDF",)), ("ProgramFiles", ("SumatraPDF",)),
                        ("ProgramFiles(x86)", ("SumatraPDF",))):
        if os.environ.get(var):
            path = Path(os.environ[var]).joinpath(*suffix, "SumatraPDF.exe")
            if path.is_file():
                return str(path)
    raise ValueError("Install SumatraPDF or pass the executable path with --sumatra")


def print_command(platform, pdf, printer, sumatra=None, dry=False):
    if not printer.strip() or printer.startswith("-") or any(c in printer for c in "\r\n\x00"):
        raise ValueError("Provide a valid named printer queue")
    if platform == "darwin":
        return ["/usr/bin/lp", "-d", printer, "-n", "1", "-o", "media=A4", str(pdf)]
    if platform == "win32":
        executable = (str(sumatra) if sumatra else "SumatraPDF.exe") if dry else sumatra_path(sumatra)
        return [executable, "-print-to", printer, "-print-settings", "paper=A4,fit,1x,ignore-pdf-print-settings",
                "-silent", str(pdf)]
    raise ValueError("Physical printing is supported on macOS and Windows only")


def main():
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    prep = commands.add_parser("prepare")
    prep.add_argument("input", type=Path)
    prep.add_argument("--output-dir", type=Path, required=True)
    prep.add_argument("--assets-dir", type=Path)
    prep.add_argument("--browser", choices=["chromium", "chrome", "msedge"], default="chromium")
    prep.add_argument("--pdf-skill-dir", type=Path)
    send = commands.add_parser("send")
    send.add_argument("pdf", type=Path)
    send.add_argument("--printer", required=True)
    send.add_argument("--sumatra", type=Path)
    send.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        if args.action == "prepare":
            sibling = Path(__file__).resolve().parents[2] / "markdown-to-pdf"
            converter = (args.pdf_skill_dir or sibling) / "scripts" / "convert.py"
            if not converter.is_file():
                raise ValueError("Install markdown-to-pdf alongside this skill, or pass --pdf-skill-dir")
            cmd = [sys.executable, str(converter), str(args.input), "--output-dir", str(args.output_dir),
                   "--stem", args.input.stem + "-grayscale", "--grayscale", "--browser", args.browser]
            if args.assets_dir:
                cmd += ["--assets-dir", str(args.assets_dir)]
            subprocess.run(cmd, check=True)
        else:
            path = args.pdf.expanduser().resolve(strict=True)
            with path.open("rb") as handle:
                if handle.read(5) != b"%PDF-":
                    raise ValueError("Select the reviewed PDF from the prepare step")
            cmd = print_command(sys.platform, path, args.printer, args.sumatra, args.dry_run)
            if args.dry_run:
                print(json.dumps(cmd, ensure_ascii=True))
            else:
                subprocess.run(cmd, check=True)
                print("Submitted to the named printer; physical output is not confirmed.")
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
