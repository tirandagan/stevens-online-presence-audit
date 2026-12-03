#!/usr/bin/env python3
"""Continuation of the DataForSEO AI visibility run, as set out in ai-visibility-plan.md and addendum 01.

The first attempt (run.py, run-log.md, ledger.csv, manifest.sha256) stopped under rule 6 after 3 paid calls.
Its files are left as they are. Usage: python3 -I -B run-2.py [--check]   (--check builds the call list and exits; it makes no request.)
The login is read at run time from the DataForSEO entry in ~/.claude.json, held in memory only,
and never displayed, logged or written. Balance responses are not saved because they carry the login.
"""
import base64, csv, hashlib, json, os, re, sys, time, urllib.error, urllib.request
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLAN = HERE.parent.parent / "ai-visibility-plan.md"
PLAN_SHA = "b1160137badaa484dde7db7a4a22cda3f72a994c106aaf9ab9d8cb89429f94e2"
ADDENDUM = HERE.parent.parent / "ai-visibility-plan-addendum-01.md"
ADDENDUM_SHA = "9c95b115cce909b182ca92e59755d470cafefe76cef34d954235d03fc16c34e7"
FIRST_BALANCE = Decimal("37.501496")
ADDENDUM2 = HERE.parent.parent / "ai-visibility-plan-addendum-02.md"
ADDENDUM2_SHA = "6012b76082b873b7d2a3be70adb617ec7058a66b779224348e0eadd8ab80c6df"
OVERCOUNT = Decimal("0.0012")  # The first attempt's E3 collection: reported, not taken (addendum 02)
ALREADY_SPENT = Decimal("0.0048")
DONE = {"e1-q19-r1", "e2-q19-r1", "e3-q19-r1"}
BASE = "https://api.dataforseo.com/v3"
MAX_TOTAL, MAX_CALLS = Decimal("3.68"), 316
RATES = {"e1": Decimal("0.0012"), "e2": Decimal("0.0012"), "e3": Decimal("0.0024")}
SUBMIT_RATE = Decimal("0.0012")
STILL_ALLOWED = MAX_TOTAL - ALREADY_SPENT
TASK_TIMEOUT, POLL = 3 * 3600, 60
OK = {20000, 20100}
SCHOOLS = ["stevens.edu", "rpi.edu", "wpi.edu", "rit.edu", "njit.edu", "drexel.edu", "northeastern.edu", "case.edu"]
EP = {"e1": ("/ai_optimization/chat_gpt/llm_scraper", "ChatGPT"),
      "e2": ("/ai_optimization/gemini/llm_scraper", "Gemini"),
      "e3": ("/serp/google/ai_mode", "Google AI Mode")}
E4 = "/ai_optimization/llm_mentions/search/live"
RAW = HERE / "raw"
LOG = HERE / "run-log-2.md"
LEDGER = HERE / "ledger-2.csv"


class Stop(Exception):
    pass


def echo_ok(t):
    """United States and English, echoed in the task's data or in its result."""
    d, r = t.get("data") or {}, (t.get("result") or [{}])[0] or {}
    loc = d.get("location_name") == "United States" or 2840 in (d.get("location_code"), r.get("location_code"))
    lang = "en" in (d.get("language_code"), r.get("language_code"))
    return loc and lang


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log(msg):
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"- {now()} {msg}\n")
    print(msg, flush=True)


def plan_queries():
    if hashlib.sha256(PLAN.read_bytes()).hexdigest() != PLAN_SHA or hashlib.sha256(ADDENDUM.read_bytes()).hexdigest() != ADDENDUM_SHA or hashlib.sha256(ADDENDUM2.read_bytes()).hexdigest() != ADDENDUM2_SHA:
        raise SystemExit("plan or addendum changed; approval does not apply")
    q = re.findall(r"^\| (q\d\d) \| (.+?) \| (?:Yes|No) \|", PLAN.read_text(encoding="utf-8"), re.M)
    if len(q) != 20:
        raise SystemExit("expected 20 queries")
    return q


def build():
    q = plan_queries()
    calls = {b: [(f"{b}-{i}-r{r}", kw) for i, kw in q for r in range(1, 6)] for b in EP}
    e4 = [(f"e4-{d}-{p}", d, p) for d in SCHOOLS for p in ("chat_gpt", "google")]
    n = sum(len(v) for v in calls.values()) + len(e4)
    if n != MAX_CALLS:
        raise SystemExit(f"expected {MAX_CALLS} calls, built {n}")
    return calls, e4


def creds():
    env = json.load(open(os.path.expanduser("~/.claude.json")))["mcpServers"]["dataforseo"]["env"]
    u, p = env["DATAFORSEO_USERNAME"], env["DATAFORSEO_PASSWORD"]
    if len(u) < 4 or len(p) < 4 or u.startswith("$") or p.startswith("$"):
        raise SystemExit("the DataForSEO login in the configuration is not usable")
    return u, p


class Run:
    def __init__(self):
        self.user, self.pw = creds()
        self.auth = "Basic " + base64.b64encode(f"{self.user}:{self.pw}".encode()).decode()
        self.total, self.paid, self.spent_since = ALREADY_SPENT, 3, Decimal(0)
        self.stopped = None
        self.f = LEDGER.open("w", newline="", encoding="utf-8")
        self.w = csv.writer(self.f)
        self.w.writerow(["utc", "endpoint", "label", "kind", "task_id", "reported_cost", "counted_cost", "running_total"])

    def http(self, method, path, body=None):
        data = None if body is None else json.dumps(body).encode()
        req = urllib.request.Request(BASE + path, data=data, method=method,
                                     headers={"Authorization": self.auth, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            raise Stop(f"HTTP {e.code} on {method} {path}")
        except Exception as e:
            raise Stop(f"network error on {method} {path}: {type(e).__name__}")

    def balance(self):
        _, raw = self.http("GET", "/appendix/user_data")
        d = json.loads(raw, parse_float=Decimal)
        if d.get("status_code") not in OK:
            raise Stop(f"balance status {d.get('status_code')}")
        if Decimal(str(d.get("cost", 0))) > 0:
            raise Stop("balance reading reported a cost above zero")
        m = d["tasks"][0]["result"][0]["money"]
        return Decimal(str(m["balance"]))

    def record(self, raw, name, endpoint, kind, count=True):
        """Save the response as received, check status and cost, add a ledger row, return parsed JSON."""
        p = RAW / (name + ".json")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(raw)
        d = json.loads(raw, parse_float=Decimal)
        if "cost" not in d:
            raise Stop(f"{name}: response has no cost value")
        cost = Decimal(str(d["cost"]))
        counted = cost if count else Decimal(0)
        self.total += counted
        self.spent_since += counted
        t = (d.get("tasks") or [{}])[0]
        self.w.writerow([now(), endpoint, name, kind, t.get("id", ""), str(cost), str(counted), str(self.total)])
        self.f.flush()
        if d.get("status_code") not in OK:
            raise Stop(f"{name}: status {d.get('status_code')} {d.get('status_message')}")
        if t.get("status_code") not in OK:
            raise Stop(f"{name}: task status {t.get('status_code')} {t.get('status_message')}")
        if self.total > MAX_TOTAL:
            raise Stop(f"running total {self.total} passed {MAX_TOTAL}")
        return d, cost

    def submit(self, b, label, kw):
        if self.paid + 1 > MAX_CALLS or self.total + RATES[b] > MAX_TOTAL:
            raise Stop("next call would pass the approved maximum")
        path = EP[b][0] + "/task_post"
        body = [{"keyword": kw, "location_name": "United States", "language_code": "en", "priority": 1, "tag": label}]
        _, raw = self.http("POST", path, body)
        self.paid += 1
        d, cost = self.record(raw, f"{label}.post", path, "submit")
        if cost > SUBMIT_RATE:
            raise Stop(f"{label}: submit cost {cost} above {SUBMIT_RATE}")
        return d["tasks"][0]["id"], cost, time.time()

    def collect(self, b, pending):
        """pending: {task_id: (label, submit_cost, submitted_at)}. Collects each ready task once."""
        path = EP[b][0]
        out, n = {}, 0
        while pending:
            n += 1
            _, raw = self.http("GET", path + "/tasks_ready")
            d, _ = self.record(raw, f"ready/{b}-{n:04d}-{int(time.time())}", path + "/tasks_ready", "ready")
            ready = {r["id"] for t in d.get("tasks") or [] for r in (t.get("result") or [])}
            for tid in [t for t in pending if t in ready]:
                label, sc, _ = pending.pop(tid)
                g = f"{path}/task_get/advanced/{tid}"
                _, raw = self.http("GET", g)
                try:
                    r, cost = self.record(raw, label, path + "/task_get/advanced", "collect", count=(b != "e3"))
                except Stop as e:
                    # Rule 7: this task is no data. Rule 6: no further paid submissions. Tasks already
                    # submitted are still collected: no charge on E1 and E2, the approved $0.0012 on E3.
                    # Passing the approved maximum ends the run at once.
                    if self.total > MAX_TOTAL:
                        raise
                    self.note_stop(str(e))
                    log(f"no data: {label}")
                    continue
                if (r["tasks"][0].get("data") or {}).get("priority") != 1:
                    raise Stop(f"{label}: response does not echo priority 1")
                if sc + cost > RATES[b]:
                    raise Stop(f"{label}: submit plus collect cost {sc + cost} above approved rate {RATES[b]}")
                out[label] = r
            for tid in list(pending):
                if time.time() - pending[tid][2] > TASK_TIMEOUT:
                    log(f"no data: {pending.pop(tid)[0]} not ready 3 hours after submission")
            if pending:
                time.sleep(POLL)
        return out

    def note_stop(self, why):
        if not self.stopped:
            self.stopped = why
        log(f"STOP: {why}")

    def e4(self, label, domain, platform, pilot=False):
        cap = Decimal("0.10") + 100 * Decimal("0.001")
        if self.paid + 1 > MAX_CALLS or self.total + cap > MAX_TOTAL:
            raise Stop("next call would pass the approved maximum")
        body = [{"target": [{"domain": domain, "search_filter": "include", "search_scope": ["any"]}],
                 "platform": platform, "location_name": "United States", "language_code": "en",
                 "limit": 100, "order_by": ["ai_search_volume,desc"]}]
        _, raw = self.http("POST", E4, body)
        self.paid += 1
        d, cost = self.record(raw, label, E4, "live")
        t = d["tasks"][0]
        res = (t.get("result") or [{}])[0]
        items = res.get("items") or []
        if cost > Decimal("0.10") + len(items) * Decimal("0.001"):
            raise Stop(f"{label}: cost {cost} above approved rate for {len(items)} rows")
        if len(items) > 100:
            raise Stop(f"{label}: {len(items)} rows, more than 100")
        if not echo_ok(t):
            raise Stop(f"{label}: response does not echo United States and English")
        vols = [i.get("ai_search_volume") for i in items]
        if any(v is None for v in vols) or vols != sorted(vols, reverse=True):
            raise Stop(f"{label}: ai_search_volume missing or rows out of order")
        field = "question"
        if any(not (isinstance(i.get(field), str) and i[field].strip()) for i in items):
            keys = sorted(items[0].keys()) if items else []
            raise Stop(f"{label}: a row lacks question text; row fields: {keys}")
        log(f"{label}: {len(items)} rows, cost {cost}; echo, order and question-text checks passed")
        if pilot:
            log(f"Field holding the question text: `{field}`")
            hosts = set()
            def walk(n):
                if isinstance(n, dict):
                    for k, v in n.items():
                        if k in ("domain", "url") and isinstance(v, str):
                            m = re.search(r"([a-z0-9.-]+\.stevens\.edu)", v, re.I)
                            if m:
                                hosts.add(m.group(1).lower())
                        else:
                            walk(v)
                elif isinstance(n, list):
                    for x in n:
                        walk(x)
            walk(items)
            sub = sorted(h for h in hosts if h not in ("www.stevens.edu", "stevens.edu"))
            log("Subdomain result: " + (f"subdomains present: {sub}" if sub else "no subdomain seen; coverage of subdomains is no data"))
        return cost

    def check_echo(self, label, r):
        t = r["tasks"][0]
        if not echo_ok(t):
            raise Stop(f"{label}: response does not echo United States and English")
        log(f"{label}: echo check passed; tag echoed: {(t.get('data') or {}).get('tag') == label}")

    def reconcile(self, b0, name):
        """The balance must have fallen by the reported costs, to the precision it is shown in."""
        for attempt in range(16):
            b1 = self.balance()
            exp = -b0.as_tuple().exponent if b0.as_tuple().exponent < 0 else 0
            exp = min(max(exp, -b1.as_tuple().exponent if b1.as_tuple().exponent < 0 else 0, 2), 6)
            q = Decimal(1).scaleb(-exp)
            if (b0 - b1).quantize(q) == self.spent_since.quantize(q):
                log(f"Reconciled after {name}: balance {b0} to {b1}, reported {self.spent_since}, running total {self.total}")
                self.spent_since = Decimal(0)
                return b1
            time.sleep(20)
        raise Stop(f"balance mismatch after {name}: {b0} to {b1}, reported {self.spent_since}")

    def finish(self):
        self.f.close()
        secrets = [self.user.encode(), self.pw.encode(), self.auth.encode(), self.auth.split()[1].encode()]
        files = sorted(p for p in HERE.rglob("*") if p.is_file() and p.name != "manifest-2.sha256")
        hit = [str(p.relative_to(HERE)) for p in files if any(s in p.read_bytes() for s in secrets)]
        if hit:
            log(f"LOGIN FOUND IN {len(hit)} saved files; manifest not written")
            raise SystemExit(3)
        log("Login check: the login appears in no saved file")
        files = sorted(p for p in HERE.rglob("*") if p.is_file() and p.name != "manifest-2.sha256")
        with (HERE / "manifest-2.sha256").open("w", encoding="utf-8") as m:
            for p in files:
                m.write(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(HERE)}\n")


def main():
    calls, e4s = build()
    if "--check" in sys.argv:
        print({k: len(v) for k, v in calls.items()}, "e4", len(e4s), "first", calls["e1"][0], e4s[0])
        return
    if "Restart under addendum 02" in LOG.read_text(encoding="utf-8"):
        raise SystemExit("the restart under addendum 02 happens once")
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"\n## Restart under addendum 02\n\nAddendum 02 SHA-256: {ADDENDUM2_SHA}. The running total starts at {ALREADY_SPENT} and overstates the money spent by {OVERCOUNT}.\n\n")
    log("Rule 2, other use of the account: sessions stevens-aimh-59, stevens-aimh-e5 and stevens-aimh-84 confirmed earlier in this work that they are not using it. The member did not separately confirm this. The balance checks below would show any other use.")
    R = Run()
    try:
        b1 = R.balance()
        log(f"Balance reading 1: {b1}")
        time.sleep(65)
        b2 = R.balance()
        log(f"Balance reading 2: {b2}")
        if b1 != b2:
            raise Stop("the two balance readings differ")
        if b2 < STILL_ALLOWED:
            raise Stop("balance below the amount still allowed")
        if b2.quantize(Decimal("0.000001")) != (FIRST_BALANCE - ALREADY_SPENT + OVERCOUNT).quantize(Decimal("0.000001")):
            raise Stop(f"first attempt does not reconcile: expected {FIRST_BALANCE - ALREADY_SPENT + OVERCOUNT}, balance {b2}")
        log(f"First attempt reconciled: {FIRST_BALANCE} less {ALREADY_SPENT - OVERCOUNT} actually charged equals {b2}")
        base = b2
        # Pilot: the E1, E2 and E3 pilot calls were made on the first attempt; E4 for stevens.edu on chat_gpt remains.
        R.e4("e4-stevens.edu-chat_gpt", "stevens.edu", "chat_gpt", pilot=True)
        base = R.reconcile(base, "pilot")
        for b in EP:
            pend = {}
            for label, kw in calls[b]:
                if label in DONE:
                    continue
                if R.stopped:
                    break
                try:
                    tid, c, t0 = R.submit(b, label, kw)
                    pend[tid] = (label, c, t0)
                except Stop as e:
                    R.note_stop(str(e))
                    break
                time.sleep(0.2)
            log(f"{b}: {len(pend)} tasks submitted; waiting for the queue")
            R.collect(b, pend)
            base = R.reconcile(base, b)
            if R.stopped:
                raise Stop(R.stopped)
        for label, d, p in e4s:
            if label == "e4-stevens.edu-chat_gpt":
                continue
            R.e4(label, d, p)
            time.sleep(0.2)
        base = R.reconcile(base, "e4")
        q6 = Decimal("0.000001")
        if (FIRST_BALANCE - base).quantize(q6) != (R.total - OVERCOUNT).quantize(q6) or R.total > MAX_TOTAL:
            raise Stop(f"final total mismatch: balance fell {FIRST_BALANCE - base} across both attempts, ledger {R.total} less {OVERCOUNT}")
        log(f"Run complete: {R.paid} paid calls across both attempts, total {R.total}, balance {b2} to {base}")
    except Stop as e:
        R.note_stop(str(e))
        log(f"Run stopped: {R.paid} paid calls, ledger total {R.total}. Everything missing is no data.")
    except Exception as e:
        R.note_stop(f"unexpected {type(e).__name__}: {e}")
        log(f"Run stopped: {R.paid} paid calls, ledger total {R.total}. Everything missing is no data.")
    finally:
        R.finish()


if __name__ == "__main__":
    main()
