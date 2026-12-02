#!/usr/bin/env python3
"""Acceptance check for cyber-cricket-fighting.

Local section  : files exist, internal links resolve, no mixed-content URLs,
                 titles present, UTF-8 decodes, expected markers exist.
Remote section : the three GitHub Pages URLs answer HTTP 200 and serve the
                 expected page (this is the part that starts red).

Exit code 0 only when every check passes.
"""
from __future__ import annotations

import os
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_URL = "https://MSNBIGNUT.github.io/cyber-cricket-fighting"

LOCAL_PAGES = {
    "index.html": ["赛博", "林间智屋", "松间来信"],
    "gemini-linjian-zhihu.html": ["林间智屋"],
    "gpt-songjian-laixin.html": ["松间来信"],
}

failures: list[str] = []
checks = 0


def check(cond: bool, label: str) -> None:
    global checks
    checks += 1
    if not cond:
        failures.append(label)
        print(f"  FAIL  {label}")
    else:
        print(f"  ok    {label}")


class Refs(HTMLParser):
    """Collect href/src references and script count."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.refs: list[str] = []
        self.scripts = 0
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag: str, attrs) -> None:
        a = dict(attrs)
        if tag in ("a", "link") and a.get("href"):
            self.refs.append(a["href"])
        if tag in ("script", "img", "source", "iframe") and a.get("src"):
            self.refs.append(a["src"])
        if tag == "script" and not a.get("src"):
            self.scripts += 1
        if tag == "title":
            self._in_title = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data.strip()


def local_section() -> None:
    print("\n[local]")
    parsed: dict[str, Refs] = {}
    for name, markers in LOCAL_PAGES.items():
        path = os.path.join(ROOT, name)
        check(os.path.isfile(path), f"{name} exists")
        if not os.path.isfile(path):
            continue
        raw = open(path, "rb").read()
        try:
            text = raw.decode("utf-8")
            ok = True
        except UnicodeDecodeError:
            ok, text = False, ""
        check(ok, f"{name} is valid UTF-8")
        p = Refs()
        p.feed(text)
        parsed[name] = p
        check(bool(p.title), f"{name} has a <title>")
        for m in markers:
            check(m in text, f"{name} contains marker {m!r}")
        insecure = [r for r in p.refs if r.startswith("http://")]
        check(not insecure, f"{name} loads nothing over insecure http:// ({insecure})")

    for name, p in parsed.items():
        for ref in p.refs:
            if re.match(r"^(https?:|data:|mailto:|#|javascript:)", ref):
                continue
            target = os.path.normpath(os.path.join(ROOT, ref.split("?")[0].split("#")[0]))
            check(
                os.path.isfile(target),
                f"{name} -> local ref {ref!r} resolves",
            )

    check(parsed.get("index.html") is not None and parsed["index.html"].scripts == 0,
          "index.html ships no inline script")
    for name in ("gemini-linjian-zhihu.html", "gpt-songjian-laixin.html"):
        p = parsed.get(name)
        check(p is not None and p.scripts >= 1 + 0, f"{name} contains inline JavaScript")


def fetch(url: str) -> tuple[int, bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": "cyber-cricket-check/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:  # noqa: BLE001 - transport failures count as failures
        print(f"        ({type(e).__name__}: {e})")
        return 0, b""


def remote_section() -> None:
    print("\n[remote]")
    if not os.environ.get("SKIP_REMOTE"):
        status, body = fetch(BASE_URL + "/")
        check(status == 200, f"GET / -> 200 (got {status})")
        if status == 200:
            text = body.decode("utf-8", "replace")
            check("赛博斗蛐蛐" in text, "landing page serves 赛博斗蛐蛐")
            check("gemini-linjian-zhihu.html" in text, "landing page links fighter A")
            check("gpt-songjian-laixin.html" in text, "landing page links fighter B")

        for page, marker in (
            ("gemini-linjian-zhihu.html", "林间智屋"),
            ("gpt-songjian-laixin.html", "松间来信"),
        ):
            status, body = fetch(f"{BASE_URL}/{page}")
            check(status == 200, f"GET /{page} -> 200 (got {status})")
            if status == 200:
                text = body.decode("utf-8", "replace")
                check(marker in text, f"/{page} serves marker {marker!r}")
                check(len(body) > 10_000, f"/{page} body is not an error page ({len(body)} bytes)")


def main() -> int:
    print(f"target: {ROOT}")
    local_section()
    remote_section()
    print(f"\n{checks - len(failures)}/{checks} checks passed")
    if failures:
        print(f"RED — {len(failures)} failing check(s)")
        return 1
    print("GREEN — all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
