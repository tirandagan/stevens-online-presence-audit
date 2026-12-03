#!/usr/bin/env python3
"""MCP readiness evidence runs for the Stevens online presence audit.

Task: _tasks/mcp-readiness-check.md (member approval in chat, 2026-11-08).

Makes only the requests and runs the member approved, one per invocation:

  switch                    local probe, no network: a headless Chrome opens a
                            saved file:// page with and without the WebMCP
                            testing switch and reports whether
                            document.modelContext exists; must show the switch
                            works before any lighthouse run
  discover HOST N           GET path N (1-5) on HOST (www, online, admissions);
                            redirects are recorded, never followed
  lighthouse N              local Lighthouse 13.4.1, mobile, Agentic Browsing
                            only, with the confirmed switch, on approved URL N
                            (4, 6, 8, 9, 10, 11)

Every call is appended to run-log.json with UTC time, request, HTTP status or
exit code, saved file and SHA-256. A logged call is refused: no retries without
the member's word. No form, key, login, paid tool or origin trial is used.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
LOG = HERE / "run-log.json"
UA = "AIMH-agent-readiness/1.0 (Stevens audit evidence run)"
TIMEOUT = 60

HOSTS = {"www": "https://www.stevens.edu", "online": "https://online.stevens.edu",
         "admissions": "https://undergradadmissions.stevens.edu"}
HOST_ORDER = ["www", "online", "admissions"]
PATHS = {1: "/.well-known/ai-catalog.json", 2: "/.well-known/mcp/server-card.json",
         3: "/.well-known/api-catalog", 4: "/.well-known/agent-card.json",
         5: "/.well-known/agent-skills/index.json"}
URLS = {4: "https://www.stevens.edu/academics/program-finder",
        6: "https://online.stevens.edu/explore-programs/",
        8: "https://www.stevens.edu/admission-aid/request-information",
        9: "https://www.stevens.edu/admission-aid/undergraduate-admissions/request-undergraduate-info",
        10: "https://www.stevens.edu/admission-aid/graduate-admissions/request-graduate-info",
        11: "https://online.stevens.edu/request-information/"}
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SWITCH = "--enable-features=WebMCPTesting"
PROBE = ('<p id=r></p><script>document.getElementById("r").textContent='
         '"secure="+isSecureContext+" document.modelContext="+("modelContext" in document)'
         '+" navigator.modelContext="+("modelContext" in navigator)</script>')


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_log() -> list[dict]:
    return json.loads(LOG.read_text()) if LOG.exists() else []


def save_log(rows: list[dict]) -> None:
    LOG.write_text(json.dumps(rows, indent=2) + "\n")


def logged(call_id: str) -> dict | None:
    return next((r for r in load_log() if r["call_id"] == call_id), None)


def refuse_repeat(call_id: str) -> None:
    row = logged(call_id)
    if row:
        sys.exit(f"refused: {call_id} is already logged at {row['utc']}; a retry needs the member's word")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(call_id: str, kind: str, request: dict, status, path: Path | None, note: str, extra: dict | None = None):
    rows = load_log()
    row = {"call_id": call_id, "kind": kind, "utc": now(), "request": request, "http_status": status,
           "file": str(path.relative_to(HERE)) if path else None,
           "sha256": sha256(path) if path and path.exists() else None,
           "bytes": path.stat().st_size if path and path.exists() else None, "note": note}
    if extra:
        row.update(extra)
    rows.append(row)
    save_log(rows)
    print(json.dumps(row, indent=2))


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # urllib then raises HTTPError carrying the 3xx status and Location


def cmd_switch() -> None:
    call_id = "switch-probe"
    refuse_repeat(call_id)
    out = RAW / "switch"
    out.mkdir(parents=True, exist_ok=True)
    page = out / "webmcp-probe.html"
    page.write_text(PROBE)
    version = subprocess.run([CHROME, "--version"], capture_output=True, text=True).stdout.strip()
    results = {}
    for label, extra in (("without", []), ("with", [SWITCH])):
        with tempfile.TemporaryDirectory() as profile:
            proc = subprocess.run([CHROME, "--headless=new", "--no-first-run", f"--user-data-dir={profile}", *extra,
                                   "--dump-dom", page.as_uri()], capture_output=True, text=True, timeout=120)
        dom = out / f"probe-{label}-switch.html"
        dom.write_text(proc.stdout)
        results[label] = {"exit_code": proc.returncode, "file": str(dom.relative_to(HERE)), "sha256": sha256(dom),
                          "document_modelContext": "document.modelContext=true" in proc.stdout,
                          "secure_context": "secure=true" in proc.stdout}
    confirmed = results["with"]["document_modelContext"] and not results["without"]["document_modelContext"]
    record(call_id, "local-switch-probe", {"chrome": CHROME, "switch": SWITCH, "page": str(page.relative_to(HERE)),
                                           "network": "none"}, None, page,
           "switch confirmed" if confirmed else "switch NOT confirmed; lighthouse runs refused",
           {"chrome_version": version, "results": results, "confirmed": confirmed})


def cmd_discover(host: str, n: int) -> None:
    if host not in HOSTS or n not in PATHS:
        sys.exit("refused: host must be www, online or admissions and path 1-5")
    hi = HOST_ORDER.index(host)
    for h in HOST_ORDER[:hi]:  # www first, then online, then admissions
        for p in PATHS:
            if not logged(f"discover-{h}-{p}"):
                sys.exit(f"refused: {h} path {p} is not logged yet; hosts run in order www, online, admissions")
    for p in range(1, n):
        if not logged(f"discover-{host}-{p}"):
            sys.exit(f"refused: {host} path {p} is not logged yet; paths run in order")
    call_id = f"discover-{host}-{n}"
    refuse_repeat(call_id)
    url = HOSTS[host] + PATHS[n]
    opener = urllib.request.build_opener(NoRedirect)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    err = None
    try:
        with opener.open(req, timeout=TIMEOUT) as resp:
            status, headers, body = resp.status, dict(resp.headers.items()), resp.read()
    except urllib.error.HTTPError as e:
        status, headers, body, err = e.code, dict(e.headers.items()) if e.headers else {}, e.read() or b"", f"HTTP {e.code}"
    except Exception as e:  # network error or timeout
        status, headers, body, err = None, {}, b"", f"{type(e).__name__}: {e}"
    out = RAW / "discovery" / f"{host}-{n}.body"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(body)
    hfile = RAW / "discovery" / f"{host}-{n}.headers.json"
    hfile.write_text(json.dumps(headers, indent=2) + "\n")
    lower = {k.lower(): v for k, v in headers.items()}
    record(call_id, "discovery", {"url": url, "method": "GET", "redirects": "not followed"}, status, out,
           err or "ok", {"content_type": lower.get("content-type"), "location": lower.get("location"),
                         "headers_file": str(hfile.relative_to(HERE)), "headers_sha256": sha256(hfile)})


def cmd_lighthouse(n: int) -> None:
    if n not in URLS:
        sys.exit("refused: URL number must be 4, 6, 8, 9, 10 or 11")
    probe = logged("switch-probe")
    if not probe or not probe.get("confirmed"):
        sys.exit("refused: the WebMCP switch is not confirmed in run-log.json; run 'switch' first")
    call_id = f"lighthouse-{n:02d}-mobile-webmcp"
    refuse_repeat(call_id)
    out = RAW / "lighthouse" / f"{n:02d}-mobile-webmcp.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    flags = f"--headless=new {SWITCH}"
    cmd = ["lighthouse", URLS[n], "--output=json", f"--output-path={out}", "--quiet",
           "--only-categories=agentic-browsing", f"--chrome-flags={flags}"]
    version = subprocess.run(["lighthouse", "--version"], capture_output=True, text=True).stdout.strip()
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    extra = {"lighthouse_cli_version": version, "exit_code": proc.returncode, "chrome_flags": flags}
    note = "ok" if proc.returncode == 0 and out.exists() else f"exit {proc.returncode}; no data: {proc.stderr[-300:]}"
    if out.exists():
        try:
            lr = json.loads(out.read_text())
            extra.update({"lighthouse_version": lr.get("lighthouseVersion"),
                          "host_user_agent": lr.get("environment", {}).get("hostUserAgent"),
                          "final_url": lr.get("finalDisplayedUrl"),
                          "webmcp_audits": {k: {"mode": lr["audits"].get(k, {}).get("scoreDisplayMode"),
                                                "score": lr["audits"].get(k, {}).get("score")}
                                            for k in ("webmcp-registered-tools", "webmcp-form-coverage",
                                                      "webmcp-schema-validity")}})
        except (json.JSONDecodeError, KeyError):
            note = "output is not readable JSON; no data"
    record(call_id, "lighthouse-webmcp", {"url": URLS[n], "preset": "mobile", "categories": ["agentic-browsing"],
                                          "cmd": " ".join(cmd[:2] + cmd[3:])}, None, out if out.exists() else None,
           note, extra)


def main(argv: list[str]) -> None:
    if not argv:
        sys.exit(__doc__)
    cmd, args = argv[0], argv[1:]
    if cmd == "switch" and not args:
        cmd_switch()
    elif cmd == "discover" and len(args) == 2:
        cmd_discover(args[0], int(args[1]))
    elif cmd == "lighthouse" and len(args) == 1:
        cmd_lighthouse(int(args[0]))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
