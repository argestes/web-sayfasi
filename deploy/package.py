"""Package an already built Jekyll site without adding source files."""

import argparse
import gzip
import hashlib
import io
import json
import re
import tarfile
from pathlib import Path


def package(site, output, tag, commit):
    if not re.fullmatch(r"v\d+\.\d+\.\d+", tag):
        raise ValueError("Use a tag such as v1.0.0")
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValueError("Use a full source commit SHA")
    site, output = Path(site), Path(output)
    files = {}
    for path in sorted(site.rglob("*")):
        if path.is_symlink():
            raise ValueError("Site must not contain symlinks")
        if path.is_file():
            name = path.relative_to(site).as_posix()
            # These are metadata/source files, not website assets.
            if name == "__deployment.json" or name.startswith("."):
                raise ValueError("Unexpected hidden file or deployment metadata")
            files[name] = path.read_bytes()
    if not files.get("index.html"):
        raise ValueError("Site needs a nonempty index.html")
    manifest = {
        "repository": "argestes/web-sayfasi",
        "tag": tag,
        "commit": commit,
        "files": {name: hashlib.sha256(data).hexdigest() for name, data in files.items()},
    }
    files["__deployment.json"] = (json.dumps(manifest, sort_keys=True) + "\n").encode()
    output.mkdir(parents=True, exist_ok=True)
    archive = output / "site.tar.gz"
    with archive.open("wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as zipped:
            with tarfile.open(fileobj=zipped, mode="w") as tar:
                for name, data in sorted(files.items()):
                    entry = tarfile.TarInfo(name)
                    entry.size, entry.mode, entry.mtime = len(data), 0o644, 0
                    tar.addfile(entry, io.BytesIO(data))
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    (output / "site.tar.gz.sha256").write_text(f"{digest}  site.tar.gz\n")
    return digest


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--site", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--tag", required=True)
    parser.add_argument("--commit", required=True)
    args = parser.parse_args()
    print(package(args.site, args.output, args.tag, args.commit))
