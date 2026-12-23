"""Browser protections on every viewer response, and the shipped bundle's
handling of images in agent-written Markdown."""

from __future__ import annotations

import http.client
import json
from pathlib import Path
from typing import TYPE_CHECKING
from urllib.parse import urlsplit

import pytest

from strix.interface.viewer.server import CONTENT_SECURITY_POLICY, SECURITY_HEADERS, serve


if TYPE_CHECKING:
    from collections.abc import Iterator
    from http.server import ThreadingHTTPServer


STATIC_DIR = Path(__file__).resolve().parents[1] / "strix" / "interface" / "viewer" / "static"


@pytest.fixture
def viewer(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> Iterator[tuple[ThreadingHTTPServer, str, str]]:
    assets = tmp_path / "bundle"
    (assets / "assets").mkdir(parents=True)
    (assets / "index.html").write_text("<!doctype html>", encoding="utf-8")
    (assets / "assets" / "app.js").write_text("1", encoding="utf-8")
    monkeypatch.setattr("strix.interface.viewer.server.bundle_dir", lambda: assets)
    run_dir = tmp_path / "strix_runs" / "run"
    run_dir.mkdir(parents=True)
    (run_dir / "run.json").write_text(json.dumps({"run_name": "run"}), encoding="utf-8")
    httpd, url, token = serve(run_dir, open_browser=False)
    try:
        yield httpd, url, token
    finally:
        httpd.shutdown()
        httpd.server_close()


def _headers(url: str, path: str, **headers: str) -> tuple[int, http.client.HTTPMessage]:
    parts = urlsplit(url)
    conn = http.client.HTTPConnection(parts.hostname or "127.0.0.1", parts.port)
    try:
        conn.request("GET", path, headers=headers)
        resp = conn.getresponse()
        resp.read()
        return resp.status, resp.headers
    finally:
        conn.close()


def _directives(policy: str) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for part in policy.split(";"):
        name, *values = part.split()
        out[name] = values
    return out


def test_policy_allows_only_the_viewer_itself() -> None:
    d = _directives(CONTENT_SECURITY_POLICY)
    assert d["default-src"] == ["'self'"]
    assert d["script-src"] == ["'self'"]
    assert d["img-src"] == ["'self'", "data:"]
    assert d["connect-src"] == ["'self'"]
    assert d["frame-ancestors"] == ["'none'"]
    assert d["object-src"] == ["'none'"]
    assert d["base-uri"] == ["'none'"]
    # No directive may name a remote origin or a wildcard.
    for values in d.values():
        for value in values:
            assert value in {"'self'", "'none'", "'unsafe-inline'", "data:"}, value


@pytest.mark.parametrize("kind", ["page", "asset", "spa_fallback", "api", "redirect", "error"])
def test_every_response_carries_security_headers(viewer: tuple, kind: str) -> None:
    httpd, url, token = viewer
    port = httpd.server_address[1]
    path, extra = {
        "page": ("/", {}),
        "asset": ("/assets/app.js", {}),
        "spa_fallback": ("/issues/vuln-0001", {}),
        "api": ("/api/capabilities", {}),
        "redirect": (f"/?token={token}", {}),
        "error": ("/api/run", {"Host": f"evil.example:{port}"}),
    }[kind]
    _, headers = _headers(url, path, **extra)
    for name, value in SECURITY_HEADERS:
        assert headers.get_all(name) == [value], name
    assert headers["X-Content-Type-Options"] == "nosniff"
    assert headers["Referrer-Policy"] == "no-referrer"


def test_shipped_bundle_does_not_load_markdown_images() -> None:
    """The Markdown renderer swaps images for inert text, so a link written by
    an agent never makes the reviewer's browser fetch it."""
    bundles = list((STATIC_DIR / "assets").glob("index-*.js"))
    assert bundles, "viewer bundle missing; run `make viewer`"
    assert any("data-md-image-blocked" in b.read_text(encoding="utf-8") for b in bundles)


def test_shipped_index_has_no_remote_or_inline_code() -> None:
    html = (STATIC_DIR / "index.html").read_text(encoding="utf-8")
    assert "http://" not in html
    assert "https://" not in html
    assert "<script>" not in html
    assert "<style" not in html
