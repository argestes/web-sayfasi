import hashlib
import io
import json
import os
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "deploy"))
import deployer as d
from package import package

COMMIT = "a" * 40


class DeploymentTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / "data"
        self.worker = d.Deployer(self.root, "http://unused", health_attempts=1, health_delay=0)
        previous = self.root / "releases/bootstrap"
        previous.mkdir()
        (previous / "index.html").write_text("previous")
        self.previous_manifest = {"repository": d.REPOSITORY, "tag": "bootstrap", "commit": COMMIT,
                                  "files": {"index.html": hashlib.sha256(b"previous").hexdigest()}}
        d.atomic_json(previous / "__deployment.json", self.previous_manifest)
        (self.root / "current").symlink_to("releases/bootstrap")
        self.site = self.base / "site"
        self.site.mkdir()
        (self.site / "index.html").write_text("new release")
        self.output = self.base / "artifact"
        package(self.site, self.output, "v2.0.0", COMMIT)
        self.release = {"id": 2, "tag_name": "v2.0.0", "draft": False, "prerelease": False,
                        "published_at": "2026-11-30T00:00:00Z",
                        "html_url": f"https://github.com/{d.REPOSITORY}/releases/tag/v2.0.0",
                        "assets": []}
        for name in ["site.tar.gz", "site.tar.gz.sha256"]:
            self.release["assets"].append({"name": name, "size": (self.output / name).stat().st_size,
                "state": "uploaded", "browser_download_url":
                f"https://github.com/{d.REPOSITORY}/releases/download/v2.0.0/{name}"})

    def fake_download(self, url, destination, limit):
        content = (self.output / url.rsplit("/", 1)[1]).read_bytes()
        destination.write_bytes(content)
        return len(content)

    def mocks(self):
        return patch.multiple(d, api_json=lambda _: {"sha": COMMIT}, download=self.fake_download)

    def test_new_release_then_skip_without_download(self):
        with self.mocks(), patch.object(self.worker, "healthy", return_value=True):
            self.assertEqual(self.worker.poll(self.release), "deployed")
        state = d.read_json(self.worker.state_path)
        self.assertEqual(state["tag"], "v2.0.0")
        self.assertEqual((self.root / "current/index.html").read_text(), "new release")
        with patch.object(d, "download", side_effect=AssertionError("must not download")):
            self.assertEqual(self.worker.poll(self.release), "unchanged")
        with patch.object(d, "latest_tag", return_value="v2.0.0"), patch.object(
                d, "api_json", side_effect=AssertionError("must not consume API quota")):
            self.assertEqual(self.worker.poll(), "unchanged")

    def test_health_failure_restores_old_content_and_records_failure(self):
        with self.mocks(), patch.object(self.worker, "healthy", side_effect=[False, True]):
            with self.assertRaises(d.DeploymentError):
                self.worker.poll(self.release)
        self.assertEqual(self.worker.current(), "releases/bootstrap")
        self.assertEqual((self.root / "current/index.html").read_text(), "previous")
        self.assertTrue(d.read_json(self.worker.state_path)["failure"])
        self.assertFalse(self.worker.pending_path.exists())
        self.assertEqual(self.worker.poll(self.release), "retry_wait")

    def test_bad_checksum_does_not_switch(self):
        (self.output / "site.tar.gz.sha256").write_text("0" * 64 + "  site.tar.gz\n")
        with self.mocks(), self.assertRaises(d.DeploymentError):
            self.worker.poll(self.release)
        self.assertEqual(self.worker.current(), "releases/bootstrap")

    def test_interrupted_swap_recovers_previous_state(self):
        new = self.root / "releases/new"
        new.mkdir()
        d.atomic_json(self.worker.pending_path, {"previous": "releases/bootstrap",
                      "new": "releases/new", "state_before": {"tag": "old"}})
        self.worker.switch("releases/new")
        d.atomic_json(self.worker.state_path, {"tag": "half-written"})
        self.worker.recover()
        self.assertEqual(self.worker.current(), "releases/bootstrap")
        self.assertEqual(d.read_json(self.worker.state_path), {"tag": "old"})

    def test_manual_rollback_pauses_until_resume(self):
        with self.mocks(), patch.object(self.worker, "healthy", return_value=True):
            self.worker.poll(self.release)
            self.worker.rollback("previous")
        self.assertEqual(self.worker.current(), "releases/bootstrap")
        self.assertEqual(self.worker.poll(self.release), "paused")
        state = d.read_json(self.worker.state_path)
        state["paused"] = False
        d.atomic_json(self.worker.state_path, state)
        with self.mocks(), patch.object(self.worker, "healthy", return_value=True):
            self.assertEqual(self.worker.poll(self.release), "deployed")

    def test_reject_prerelease_wrong_repo_missing_asset_and_bad_tag(self):
        for changes in [{"prerelease": True}, {"draft": True}, {"tag_name": "../evil"},
                        {"html_url": "https://github.com/other/repo/releases/tag/v2.0.0"}, {"assets": []}]:
            with self.subTest(changes=changes), self.assertRaises(d.DeploymentError):
                d.candidate_from_release(dict(self.release, **changes))

    def test_source_commit_mismatch_rejected(self):
        destination = self.base / "unpack"
        destination.mkdir()
        with self.assertRaises(d.DeploymentError):
            d.extract_archive(self.output / "site.tar.gz", destination, "v2.0.0", "b" * 40)

    def test_path_traversal_links_and_devices_rejected(self):
        for name, kind in [("../escape", tarfile.REGTYPE), ("/escape", tarfile.REGTYPE),
                           ("link", tarfile.SYMTYPE), ("hard", tarfile.LNKTYPE),
                           ("device", tarfile.CHRTYPE), ("x\\escape", tarfile.REGTYPE)]:
            with self.subTest(name=name):
                archive = self.base / "bad.tar.gz"
                with tarfile.open(archive, "w:gz") as tar:
                    member = tarfile.TarInfo(name)
                    member.type = kind
                    member.linkname = "../escape"
                    tar.addfile(member, io.BytesIO())
                destination = self.base / ("extract-" + str(len(list(self.base.iterdir()))))
                destination.mkdir()
                with self.assertRaises(d.DeploymentError):
                    d.extract_archive(archive, destination, "v2.0.0", COMMIT)
        self.assertFalse((self.base / "escape").exists())

    def test_changed_tag_aborts_before_switch(self):
        with patch.object(d, "api_json", side_effect=[{"sha": COMMIT}, {"sha": "b" * 40}]), \
                patch.object(d, "download", side_effect=self.fake_download), self.assertRaises(d.DeploymentError):
            self.worker.poll(self.release)
        self.assertEqual(self.worker.current(), "releases/bootstrap")

    def test_health_check_compares_real_http_content(self):
        import http.server
        import threading
        from functools import partial
        handler = partial(http.server.SimpleHTTPRequestHandler, directory=str(self.root / "current"))
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            self.worker.health_url = f"http://127.0.0.1:{server.server_port}"
            self.assertTrue(self.worker.healthy(self.previous_manifest))
            (self.root / "current/index.html").write_text("wrong content")
            self.assertFalse(self.worker.healthy(self.previous_manifest))
        finally:
            server.shutdown()
            server.server_close()
            thread.join()

    def test_real_http_failure_rolls_back(self):
        import http.server
        import threading
        root = self.root
        class Handler(http.server.SimpleHTTPRequestHandler):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, directory=str(root / "current"), **kwargs)
            def do_GET(self):
                if (root / "current/index.html").read_text() == "new release":
                    self.send_error(503)
                else:
                    super().do_GET()
            def log_message(self, *args):
                pass
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        self.worker.health_url = f"http://127.0.0.1:{server.server_port}"
        try:
            with self.mocks(), self.assertRaises(d.DeploymentError):
                self.worker.poll(self.release)
            self.assertEqual(self.worker.current(), "releases/bootstrap")
            self.assertTrue(self.worker.healthy(self.previous_manifest))
        finally:
            server.shutdown()
            server.server_close()
            thread.join()


if __name__ == "__main__":
    unittest.main()
