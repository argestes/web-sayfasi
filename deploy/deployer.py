"""Poll one public GitHub repository and switch a static site atomically."""

import argparse
import fcntl
import gzip
import hashlib
import json
import os
import re
import shutil
import tarfile
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path, PurePosixPath

REPOSITORY = "argestes/web-sayfasi"
API = f"https://api.github.com/repos/{REPOSITORY}"
TAG = re.compile(r"v\d+\.\d+\.\d+\Z")
MAX_ARCHIVE = 64 * 1024 * 1024
MAX_CONTENT = 256 * 1024 * 1024
MAX_FILES = 10000
DOWNLOAD_HOSTS = {"github.com", "release-assets.githubusercontent.com", "objects.githubusercontent.com"}


class DeploymentError(Exception):
    pass


class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parsed = urllib.parse.urlsplit(newurl)
        if parsed.scheme != "https" or parsed.hostname not in DOWNLOAD_HOSTS or parsed.username:
            raise DeploymentError("Unexpected asset redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def atomic_json(path, value):
    temporary = path.with_suffix(".tmp")
    with temporary.open("w") as stream:
        json.dump(value, stream, sort_keys=True)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)
    sync_directory(path.parent)


def sync_directory(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def read_json(path, default=None):
    return json.loads(path.read_text()) if path.exists() else (default or {})


def api_json(suffix):
    request = urllib.request.Request(API + suffix, headers={
        "User-Agent": "web-sayfasi-pull-deployer/1", "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    with urllib.request.urlopen(request, timeout=30) as response:
        if response.geturl() != API + suffix:
            raise DeploymentError("Unexpected API redirect")
        data = response.read(2 * 1024 * 1024 + 1)
        if len(data) > 2 * 1024 * 1024:
            raise DeploymentError("API response exceeds size limit")
        return json.loads(data)


def latest_tag():
    # The public redirect avoids spending GitHub API quota on unchanged polls.
    class ReleaseRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            parsed = urllib.parse.urlsplit(newurl)
            if (parsed.scheme != "https" or parsed.hostname != "github.com"
                    or not parsed.path.startswith(f"/{REPOSITORY}/releases/tag/")):
                raise DeploymentError("Unexpected latest release redirect")
            return super().redirect_request(req, fp, code, msg, headers, newurl)
    request = urllib.request.Request(f"https://github.com/{REPOSITORY}/releases/latest",
                                     method="HEAD", headers={"User-Agent": "web-sayfasi-pull-deployer/1"})
    with urllib.request.build_opener(ReleaseRedirect()).open(request, timeout=30) as response:
        prefix = f"https://github.com/{REPOSITORY}/releases/tag/"
        url = response.geturl()
        tag = url.removeprefix(prefix)
        if not url.startswith(prefix) or not TAG.fullmatch(tag):
            raise DeploymentError("Invalid latest release tag")
        return tag


def candidate_from_release(release):
    tag = release.get("tag_name", "")
    if release.get("draft") or release.get("prerelease") or not TAG.fullmatch(tag):
        raise DeploymentError("Release must be published and use vMAJOR.MINOR.PATCH")
    if not isinstance(release.get("id"), int) or not release.get("published_at"):
        raise DeploymentError("Invalid release metadata")
    if release.get("html_url") != f"https://github.com/{REPOSITORY}/releases/tag/{tag}":
        raise DeploymentError("Unexpected release repository")
    assets = {}
    for name in ("site.tar.gz", "site.tar.gz.sha256"):
        matches = [a for a in release.get("assets", []) if a.get("name") == name]
        if len(matches) != 1 or matches[0].get("state") != "uploaded":
            raise DeploymentError("Release site assets are incomplete")
        asset = matches[0]
        expected = f"https://github.com/{REPOSITORY}/releases/download/{tag}/{name}"
        if asset.get("browser_download_url") != expected:
            raise DeploymentError("Unexpected asset source")
        limit = MAX_ARCHIVE if name == "site.tar.gz" else 1024
        if not 0 < asset.get("size", 0) <= limit:
            raise DeploymentError("Asset exceeds size limit")
        assets[name] = asset
    return {"tag": tag, "release_id": release["id"], "assets": assets,
            "key": f"{release['id']}:{tag}"}


def download(url, destination, limit):
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme != "https" or parsed.hostname != "github.com":
        raise DeploymentError("Unexpected download host")
    request = urllib.request.Request(url, headers={"User-Agent": "web-sayfasi-pull-deployer/1"})
    opener = urllib.request.build_opener(SafeRedirect())
    count = 0
    with opener.open(request, timeout=45) as response, destination.open("xb") as output:
        while block := response.read(65536):
            count += len(block)
            if count > limit:
                raise DeploymentError("Download exceeds size limit")
            output.write(block)
    return count


class LimitedReader:
    def __init__(self, source, limit):
        self.source, self.limit, self.total = source, limit, 0

    def read(self, size=-1):
        block = self.source.read(min(size if size >= 0 else self.limit + 1, self.limit + 1))
        self.total += len(block)
        if self.total > self.limit:
            raise DeploymentError("Expanded archive exceeds size limit")
        return block


def extract_archive(archive, destination, tag, commit):
    seen, file_hashes, total = set(), {}, 0
    with gzip.open(archive, "rb") as compressed:
        limited = LimitedReader(compressed, MAX_CONTENT + 16 * 1024 * 1024)
        with tarfile.open(fileobj=limited, mode="r|") as tar:
            for member in tar:
                name = member.name
                path = PurePosixPath(name)
                if (not name or path.is_absolute() or ".." in path.parts or "\\" in name
                        or path.as_posix() != name.rstrip("/") or name in seen
                        or any(part.startswith(".") for part in path.parts)):
                    raise DeploymentError("Unsafe archive path")
                if not (member.isdir() or member.isreg()) or member.issym() or member.islnk():
                    raise DeploymentError("Only regular files and directories are allowed")
                seen.add(name)
                total += member.size
                if len(seen) > MAX_FILES or total > MAX_CONTENT or member.size < 0:
                    raise DeploymentError("Expanded archive exceeds size limit")
                target = destination.joinpath(*path.parts)
                if member.isdir():
                    target.mkdir(parents=True, exist_ok=True, mode=0o755)
                    continue
                target.parent.mkdir(parents=True, exist_ok=True, mode=0o755)
                digest = hashlib.sha256()
                with tar.extractfile(member) as source, target.open("xb") as output:
                    while block := source.read(65536):
                        output.write(block)
                        digest.update(block)
                    output.flush()
                    os.fsync(output.fileno())
                target.chmod(0o644)
                file_hashes[name] = digest.hexdigest()
    manifest = read_json(destination / "__deployment.json")
    if (manifest.get("repository") != REPOSITORY or manifest.get("tag") != tag
            or manifest.get("commit") != commit):
        raise DeploymentError("Artifact source does not match the release tag")
    actual = {k: v for k, v in file_hashes.items() if k != "__deployment.json"}
    if not actual.get("index.html") or manifest.get("files") != actual:
        raise DeploymentError("Artifact file hashes do not match its manifest")
    for root, _, _ in os.walk(destination, topdown=False):
        sync_directory(root)
    return manifest


class Deployer:
    def __init__(self, root, health_url, health_attempts=6, health_delay=2):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)
        (self.root / "releases").mkdir(exist_ok=True)
        self.state_path = self.root / "state.json"
        self.pending_path = self.root / "pending.json"
        self.health_url = health_url.rstrip("/")
        self.health_attempts, self.health_delay = health_attempts, health_delay

    def event(self, event, **values):
        row = {"time": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "event": event, **values}
        line = json.dumps(row, sort_keys=True)
        print(line, flush=True)
        path = self.root / "events.jsonl"
        if path.exists() and path.stat().st_size > 1024 * 1024:
            os.replace(path, self.root / "events.previous.jsonl")
        with path.open("a") as stream:
            stream.write(line + "\n")

    def current(self):
        path = self.root / "current"
        if not path.is_symlink():
            raise DeploymentError("Current site must be a symlink")
        value = os.readlink(path)
        self.release_path(value)
        return value

    def release_path(self, value):
        if not re.fullmatch(r"releases/[A-Za-z0-9_.-]+", value):
            raise DeploymentError("Invalid local release path")
        path = self.root / value
        if path.is_symlink() or not path.is_dir():
            raise DeploymentError("Local release is missing")
        return path

    def switch(self, value):
        self.release_path(value)
        temporary = self.root / "current.next"
        temporary.unlink(missing_ok=True)
        temporary.symlink_to(value)
        os.replace(temporary, self.root / "current")
        sync_directory(self.root)

    def healthy(self, manifest):
        expected = manifest["files"]["index.html"]
        # No proxy or redirect: this check must reach the private Nginx origin.
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *args, **kwargs):
                raise DeploymentError("Origin redirected the health check")
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
        for attempt in range(self.health_attempts):
            try:
                nonce = str(time.time_ns())
                with opener.open(self.health_url + "/__deployment.json?check=" + nonce, timeout=5) as r:
                    remote = json.loads(r.read(1024 * 1024))
                with opener.open(self.health_url + "/?check=" + nonce, timeout=5) as r:
                    body = r.read(8 * 1024 * 1024 + 1)
                if (remote == manifest and hashlib.sha256(body).hexdigest() == expected):
                    return True
            except (OSError, ValueError, DeploymentError):
                pass
            if attempt + 1 < self.health_attempts:
                time.sleep(self.health_delay)
        return False

    def recover(self):
        if self.pending_path.exists():
            pending = read_json(self.pending_path)
            if self.current() == pending["new"]:
                self.switch(pending["previous"])
            # Restore the state written before this interrupted transaction.
            atomic_json(self.state_path, pending["state_before"])
            self.pending_path.unlink()
            sync_directory(self.root)
            self.event("recovered_interrupted_deployment", restored=pending["previous"])

    def activate(self, target, manifest, state, candidate=None, manual=False):
        previous = self.current()
        atomic_json(self.pending_path, {"previous": previous, "new": target, "state_before": state})
        try:
            self.switch(target)
            if not self.healthy(manifest):
                raise DeploymentError("New site failed its HTTP health check")
            updated = dict(state, current=target, previous=previous, tag=manifest["tag"],
                           commit=manifest["commit"], paused=manual, failure=None)
            if candidate:
                updated["deployed_key"] = candidate["key"]
            if manual:
                updated.pop("deployed_key", None)
            atomic_json(self.state_path, updated)
            self.pending_path.unlink()
            sync_directory(self.root)
            self.event("manual_rollback" if manual else "deployed", tag=manifest["tag"], commit=manifest["commit"])
        except Exception:
            self.switch(previous)
            atomic_json(self.state_path, state)
            self.pending_path.unlink(missing_ok=True)
            sync_directory(self.root)
            previous_manifest = read_json(self.release_path(previous) / "__deployment.json")
            self.event("rolled_back", restored=previous, healthy=self.healthy(previous_manifest))
            raise

    def poll(self, release=None):
        self.recover()
        state = read_json(self.state_path)
        if state.get("paused"):
            return "paused"
        if release is None:
            tag = latest_tag()
            if state.get("tag") == tag and state.get("deployed_key"):
                return "unchanged"
            failure = state.get("failure") or {}
            if failure.get("tag") == tag and failure.get("retry_after", 0) > time.time():
                return "retry_wait"
            release = api_json("/releases/latest")
            if release.get("tag_name") != tag:
                raise DeploymentError("Latest release changed during polling")
        candidate = candidate_from_release(release)
        if state.get("deployed_key") == candidate["key"]:
            return "unchanged"
        failure = state.get("failure") or {}
        if failure.get("key") == candidate["key"] and failure.get("retry_after", 0) > time.time():
            return "retry_wait"
        temporary = Path(tempfile.mkdtemp(prefix=".staging-", dir=self.root))
        target = None
        try:
            commit = api_json("/commits/" + candidate["tag"])["sha"]
            if not re.fullmatch(r"[0-9a-f]{40}", commit):
                raise DeploymentError("Invalid source commit")
            archive, checksum = temporary / "site.tar.gz", temporary / "checksum"
            for name, path, limit in [("site.tar.gz", archive, MAX_ARCHIVE), ("site.tar.gz.sha256", checksum, 1024)]:
                asset = candidate["assets"][name]
                if download(asset["browser_download_url"], path, limit) != asset["size"]:
                    raise DeploymentError("Asset length does not match GitHub metadata")
            text = checksum.read_text().strip()
            if not re.fullmatch(r"[0-9a-f]{64}  site\.tar\.gz", text):
                raise DeploymentError("Invalid checksum file")
            digest = hashlib.sha256(archive.read_bytes()).hexdigest()
            if digest != text[:64]:
                raise DeploymentError("Archive checksum mismatch")
            asset_digest = candidate["assets"]["site.tar.gz"].get("digest")
            if asset_digest and asset_digest != "sha256:" + digest:
                raise DeploymentError("Archive does not match GitHub asset digest")
            site = temporary / "site"
            site.mkdir(mode=0o755)
            manifest = extract_archive(archive, site, candidate["tag"], commit)
            # Recheck the tag after downloading, before the first public change.
            if api_json("/commits/" + candidate["tag"])["sha"] != commit:
                raise DeploymentError("Source tag changed during download")
            target = f"releases/{candidate['tag']}-{candidate['release_id']}-{time.time_ns()}"
            os.rename(site, self.root / target)
            sync_directory(self.root / "releases")
            self.activate(target, manifest, state, candidate=candidate)
            return "deployed"
        except Exception as error:
            state = read_json(self.state_path)
            state["failure"] = {"key": candidate["key"], "tag": candidate["tag"], "retry_after": time.time() + 900,
                                "reason": type(error).__name__}
            atomic_json(self.state_path, state)
            self.event("deployment_failed", tag=candidate["tag"], error=type(error).__name__)
            if target and self.current() != target:
                shutil.rmtree(self.root / target)
            raise
        finally:
            shutil.rmtree(temporary)

    def rollback(self, selection):
        self.recover()
        state = read_json(self.state_path)
        target = state.get("previous") if selection == "previous" else None
        if not target:
            raise DeploymentError("Only the recorded previous release can be selected")
        manifest = read_json(self.release_path(target) / "__deployment.json")
        self.activate(target, manifest, state, manual=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--once", action="store_true")
    parser.add_argument("--rollback", choices=["previous"])
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--status", action="store_true")
    args = parser.parse_args()
    root = Path(os.environ.get("DEPLOY_ROOT", "/data"))
    worker = Deployer(root, os.environ.get("HEALTH_URL", "http://nginx:8080"))
    interval = max(60, int(os.environ.get("POLL_SECONDS", "60")))
    os.umask(0o022)
    while True:
        try:
            with (root / "deploy.lock").open("a") as lock:
                fcntl.flock(lock, fcntl.LOCK_EX)
                if args.status:
                    print(json.dumps(read_json(worker.state_path), indent=2))
                    return
                if args.rollback:
                    worker.rollback(args.rollback)
                    return
                if args.resume:
                    state = read_json(worker.state_path)
                    state.update(paused=False, failure=None)
                    atomic_json(worker.state_path, state)
                    worker.event("resumed")
                    return
                result = worker.poll()
                atomic_json(root / "heartbeat.json", {"checked_at": time.time(), "result": result})
                worker.event("poll", result=result)
            if args.once:
                return
        except Exception as error:
            worker.event("poll_failed", error=type(error).__name__)
            if args.once or args.rollback or args.resume or args.status:
                raise SystemExit(1)
        time.sleep(interval)


if __name__ == "__main__":
    main()
