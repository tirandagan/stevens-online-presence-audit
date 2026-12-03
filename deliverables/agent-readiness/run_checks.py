#!/usr/bin/env python3
"""Agent readiness evidence runs for the Stevens online presence audit.

Assignments: 2026-11-08t032952z-stevens-agent-readiness-runs-website-01 (blocked:
keyless PSI quota 0) and -website-02, which replaces it.
Tasks: _tasks/agent-readiness-and-webmcp.md, then _tasks/agent-readiness-pagespeed-runs.md

Makes only the calls the member approved on 2026-11-07 and 2026-11-08, one per invocation:

  psikey N mobile|desktop   PageSpeed Insights v5 with the member's key, read
                            only by name (PAGESPEED_API_KEY, vault-root .env)
                            and sent in the X-goog-api-key header
  psi N mobile|desktop      keyless PSI (website-01 only; Google's keyless
                            quota is 0, kept so the logged call is reproducible)
  lighthouse N mobile|desktop
                            local Lighthouse, only if the keyed PSI run for
                            URL 1 mobile returned 200 with no agentic-browsing
                            category
  robots www|online|admissions
                            that host's robots.txt
  markdown 5|7|3            Accept: text/markdown request to approved URL N,
                            only if the host's saved robots.txt permits it
  webmcp                    the WebMCP implementation-status page on GitHub

Every call is appended to run-log.json with UTC time, request, HTTP status,
saved file and SHA-256. A call already logged is refused: no retries without
the member's word. Nothing is submitted to any form; no key, login or paid tool.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
LOG = HERE / "run-log.json"
UA = "AIMH-agent-readiness/1.0 (Stevens audit evidence run)"
UA_TOKEN = "AIMH-agent-readiness"

URLS = {
    1: "https://www.stevens.edu/",
    2: "https://online.stevens.edu/",
    3: "https://undergradadmissions.stevens.edu/portal/campus-visit",
    4: "https://www.stevens.edu/academics/program-finder",
    5: "https://www.stevens.edu/program/computer-science-masters",
    6: "https://online.stevens.edu/explore-programs/",
    7: "https://online.stevens.edu/online-masters-computer-science-mscs/",
    8: "https://www.stevens.edu/admission-aid/request-information",
    9: "https://www.stevens.edu/admission-aid/undergraduate-admissions/request-undergraduate-info",
    10: "https://www.stevens.edu/admission-aid/graduate-admissions/request-graduate-info",
    11: "https://online.stevens.edu/request-information/",
}
ROBOTS = {
    "www": "https://www.stevens.edu/robots.txt",
    "online": "https://online.stevens.edu/robots.txt",
    "admissions": "https://undergradadmissions.stevens.edu/robots.txt",
}
HOST_KEY = {"www.stevens.edu": "www", "online.stevens.edu": "online",
            "undergradadmissions.stevens.edu": "admissions"}
MARKDOWN_TARGETS = {5, 7, 3}
WEBMCP_URL = "https://github.com/webmachinelearning/webmcp/blob/main/implementation-status.md"
PSI_ENDPOINT = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed"
PSI_CATEGORIES = ["PERFORMANCE", "ACCESSIBILITY", "BEST_PRACTICES", "SEO"]
STRATEGIES = {"mobile": "MOBILE", "desktop": "DESKTOP"}
TIMEOUT = 180


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_log() -> list[dict]:
    return json.loads(LOG.read_text()) if LOG.exists() else []


def save_log(rows: list[dict]) -> None:
    LOG.write_text(json.dumps(rows, indent=2) + "\n")


def refuse_repeat(call_id: str) -> None:
    for row in load_log():
        if row["call_id"] == call_id:
            sys.exit(f"refused: {call_id} is already logged at {row['utc']} (status {row['http_status']}); "
                     "a retry needs the member's word")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(call_id: str, kind: str, request: dict, status, path: Path | None, note: str, extra: dict | None = None):
    rows = load_log()
    row = {"call_id": call_id, "kind": kind, "utc": now(), "request": request, "http_status": status,
           "file": str(path.relative_to(HERE)) if path else None,
           "sha256": sha256(path) if path and path.exists() else None,
           "bytes": path.stat().st_size if path and path.exists() else None,
           "note": note}
    if extra:
        row.update(extra)
    rows.append(row)
    save_log(rows)
    print(json.dumps(row, indent=2))


def http_get(url: str, headers: dict | None = None):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return resp.status, dict(resp.headers.items()), resp.read(), None
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers.items()) if e.headers else {}, e.read() or b"", f"HTTP {e.code}"
    except Exception as e:  # network error, timeout
        return None, {}, b"", f"{type(e).__name__}: {e}"


KEY_NAME = "PAGESPEED_API_KEY"
VAULT_ENV = HERE.parents[4] / ".env"  # vault root: agent-readiness < deliverables < project < Active < Projects < vault


def read_key() -> str:
    """Read the key by its configured name only; never print, log or save it."""
    import os
    value = os.environ.get(KEY_NAME)
    if not value and VAULT_ENV.exists():
        for line in VAULT_ENV.read_text().splitlines():
            line = line.strip()
            if line.startswith(KEY_NAME + "="):
                value = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not value:
        sys.exit(f"refused: {KEY_NAME} is not set in the environment or the vault-root .env")
    return value


def cmd_psi(n: int, strategy: str, keyed: bool = False) -> None:
    url = URLS[n]
    call_id = f"{'psikey' if keyed else 'psi'}-{n:02d}-{strategy}"
    refuse_repeat(call_id)
    params = [("url", url), ("strategy", STRATEGIES[strategy]), ("locale", "en")] + \
             [("category", c) for c in PSI_CATEGORIES]
    full = PSI_ENDPOINT + "?" + urllib.parse.urlencode(params)
    out = RAW / ("psi-key" if keyed else "psi") / f"{n:02d}-{strategy}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    headers = {"X-goog-api-key": read_key()} if keyed else None
    status, _, body, err = http_get(full, headers)
    if keyed:
        secret = headers["X-goog-api-key"].encode()
        if secret in body:  # never save the key, even if a response echoes it
            body = body.replace(secret, b"<redacted:" + KEY_NAME.encode() + b">")
        if err:
            err = err.replace(headers["X-goog-api-key"], f"<redacted:{KEY_NAME}>")
    out.write_bytes(body)
    extra = {}
    note = err or "ok"
    if status == 200:
        try:
            data = json.loads(body)
            lr = data.get("lighthouseResult", {})
            extra = {"lighthouse_version": lr.get("lighthouseVersion"),
                     "fetch_time": lr.get("fetchTime"),
                     "final_url": lr.get("finalDisplayedUrl") or lr.get("finalUrl"),
                     "categories": sorted(lr.get("categories", {}).keys()),
                     "runtime_error": (lr.get("runtimeError") or {}).get("code")}
        except json.JSONDecodeError:
            note = "200 but body is not JSON; no data"
    else:
        note = f"{note}; no data"
    record(call_id, "pagespeed-insights", {"endpoint": PSI_ENDPOINT, "url": url, "strategy": strategy,
                                           "categories": PSI_CATEGORIES,
                                           "key": f"{KEY_NAME} (by name, X-goog-api-key header)" if keyed else None},
           status, out, note, extra)


def psi_first_has_agentic() -> bool | None:
    # Decided only by a successful PSI run: an error body (429, 4xx, 5xx) leaves the condition undecided.
    p = RAW / "psi-key" / "01-mobile.json"
    row = next((r for r in load_log() if r["call_id"] == "psikey-01-mobile"), None)
    if not p.exists() or not row or row["http_status"] != 200:
        return None
    try:
        lr = json.loads(p.read_bytes()).get("lighthouseResult")
    except json.JSONDecodeError:
        return None
    if not lr or not lr.get("categories"):
        return None
    return "agentic-browsing" in lr["categories"]


def cmd_lighthouse(n: int, strategy: str) -> None:
    has = psi_first_has_agentic()
    if has is None:
        sys.exit("refused: the PSI run for URL 1 mobile is not saved or unreadable; the fallback condition is undecided")
    if has:
        sys.exit("refused: the PSI run for URL 1 mobile has an agentic-browsing category; the fallback is not approved")
    url = URLS[n]
    call_id = f"lighthouse-{n:02d}-{strategy}"
    refuse_repeat(call_id)
    out = RAW / "lighthouse" / f"{n:02d}-{strategy}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["lighthouse", url, "--output=json", f"--output-path={out}", "--quiet",
           "--only-categories=agentic-browsing", "--chrome-flags=--headless=new"]
    if strategy == "desktop":
        cmd.append("--preset=desktop")
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    version = subprocess.run(["lighthouse", "--version"], capture_output=True, text=True).stdout.strip()
    extra = {"lighthouse_cli_version": version, "exit_code": proc.returncode}
    note = "ok" if proc.returncode == 0 and out.exists() else f"exit {proc.returncode}: {proc.stderr[-400:]}; no data"
    if out.exists():
        try:
            lr = json.loads(out.read_bytes())
            extra.update(lighthouse_version=lr.get("lighthouseVersion"), fetch_time=lr.get("fetchTime"),
                         final_url=lr.get("finalDisplayedUrl"), categories=sorted(lr.get("categories", {}).keys()),
                         runtime_error=(lr.get("runtimeError") or {}).get("code"))
        except json.JSONDecodeError:
            note = "output is not JSON; no data"
    record(call_id, "lighthouse-local", {"url": url, "strategy": strategy, "command": cmd}, None, out, note, extra)


def cmd_robots(key: str) -> None:
    url = ROBOTS[key]
    call_id = f"robots-{key}"
    refuse_repeat(call_id)
    out = RAW / "robots" / f"{key}-robots.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    status, headers, body, err = http_get(url)
    out.write_bytes(body)
    record(call_id, "robots", {"url": url}, status, out, err or "ok",
           {"content_type": headers.get("Content-Type")})


def cmd_markdown(n: int) -> None:
    if n not in MARKDOWN_TARGETS:
        sys.exit(f"refused: URL {n} is not an approved Markdown target {sorted(MARKDOWN_TARGETS)}")
    url = URLS[n]
    call_id = f"markdown-{n:02d}"
    refuse_repeat(call_id)
    key = HOST_KEY[urllib.parse.urlsplit(url).hostname]
    rpath = RAW / "robots" / f"{key}-robots.txt"
    robots_row = next((r for r in load_log() if r["call_id"] == f"robots-{key}"), None)
    if not robots_row or robots_row["http_status"] != 200 or not rpath.exists():
        if robots_row and robots_row["http_status"] in (404, 410):
            allowed, why = True, "robots.txt 404/410: no policy"
        else:
            sys.exit(f"refused: {key} robots.txt not saved with 200 or 404/410; run 'robots {key}' first")
    else:
        rp = urllib.robotparser.RobotFileParser()
        rp.parse(rpath.read_text(errors="replace").splitlines())
        allowed = rp.can_fetch(UA_TOKEN, url)
        why = f"robots.txt {'permits' if allowed else 'refuses'} {UA_TOKEN}"
    if not allowed:
        record(call_id, "markdown", {"url": url, "accept": "text/markdown"}, None, None,
               f"refused by robots.txt; not requested; no data")
        return
    out = RAW / "markdown" / f"{n:02d}-accept-markdown.body"
    hdr = RAW / "markdown" / f"{n:02d}-accept-markdown.headers.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    status, headers, body, err = http_get(url, {"Accept": "text/markdown"})
    out.write_bytes(body)
    hdr.write_text(json.dumps(headers, indent=2) + "\n")
    lower = {k.lower(): v for k, v in headers.items()}
    record(call_id, "markdown", {"url": url, "accept": "text/markdown"}, status, out, err or "ok",
           {"robots": why, "content_type": lower.get("content-type"), "vary": lower.get("vary"),
            "content_signal": lower.get("content-signal"), "headers_file": str(hdr.relative_to(HERE)),
            "headers_sha256": sha256(hdr)})


def cmd_webmcp() -> None:
    call_id = "webmcp-status"
    refuse_repeat(call_id)
    out = RAW / "webmcp" / "implementation-status.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    status, headers, body, err = http_get(WEBMCP_URL)
    out.write_bytes(body)
    record(call_id, "webmcp-status", {"url": WEBMCP_URL}, status, out, err or "ok",
           {"content_type": headers.get("Content-Type")})


def main(argv: list[str]) -> None:
    if not argv:
        sys.exit(__doc__)
    cmd, args = argv[0], argv[1:]
    if cmd in ("psi", "psikey", "lighthouse"):
        n, strategy = int(args[0]), args[1]
        if n not in URLS or strategy not in STRATEGIES:
            sys.exit("refused: URL number must be 1-11 and strategy mobile or desktop")
        if cmd == "lighthouse":
            cmd_lighthouse(n, strategy)
        else:
            cmd_psi(n, strategy, keyed=(cmd == "psikey"))
    elif cmd == "robots" and args and args[0] in ROBOTS:
        cmd_robots(args[0])
    elif cmd == "markdown" and args:
        cmd_markdown(int(args[0]))
    elif cmd == "webmcp":
        cmd_webmcp()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
