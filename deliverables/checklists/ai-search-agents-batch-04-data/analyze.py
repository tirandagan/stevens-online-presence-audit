"""AI Search & Agents checklist batch 04: Stevens. Rerun from the vault root with:

    python3 -I -B "Projects/Active/Stevens online presence audit/deliverables/checklists/ai-search-agents-batch-04-data/analyze.py"

Reads only files already saved in this Project:
- deliverables/agent-readiness/: run-log.json, raw/robots/*, raw/markdown/* (served HTML and headers of URLs 3, 5 and 7),
  raw/psi-key/NN-{mobile,desktop}.json (PageSpeed Insights, Lighthouse 13.6.0) and raw/lighthouse/NN-{mobile,desktop}.json
  (local Lighthouse 13.4.1, Agentic Browsing only). These are the files of the member-accepted agent-readiness-review.md;
- deliverables/fetch/2026-11-08t020000z-stevens-ai-search-website-0{1,2,3}/ (llms.txt and robots.txt captures);
- deliverables/fetch/2026-11-07t104532z-.../001-index.html and 2026-11-07t113009z-stevens-crawl-plan-website-02/001-index.html
  (www and online home page source) and the earlier robots.txt captures;
- deliverables/fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/001-www-headers.txt and 009-article-headers.txt;
- deliverables/crawl/2026-11-07/online/ page records (status of each llms.txt link).

Makes no network call. Writes metrics.json and screens/NN-desktop.webp (the full-page screenshots PageSpeed saved inside
raw/psi-key/NN-desktop.json for the request-information pages) next to this script.
"""
import base64
import glob
import hashlib
import html
import json
import re
from pathlib import Path

PJ = Path("Projects/Active/Stevens online presence audit")
D = PJ / "deliverables"
AR = D / "agent-readiness"
OUT = D / "checklists/ai-search-agents-batch-04-data"
SOURCES = []

URLS = {1: "https://www.stevens.edu/", 2: "https://online.stevens.edu/", 3: "https://undergradadmissions.stevens.edu/portal/campus-visit",
        4: "https://www.stevens.edu/academics/program-finder", 5: "https://www.stevens.edu/program/computer-science-masters",
        6: "https://online.stevens.edu/explore-programs/", 7: "https://online.stevens.edu/online-masters-computer-science-mscs/",
        8: "https://www.stevens.edu/admission-aid/request-information",
        9: "https://www.stevens.edu/admission-aid/undergraduate-admissions/request-undergraduate-info",
        10: "https://www.stevens.edu/admission-aid/graduate-admissions/request-graduate-info",
        11: "https://online.stevens.edu/request-information/"}
# [INFER] page types, as in batch 03: offer 5 and 7; inquiry 3 and 8 to 11; home 1 and 2; listings 4 and 6
PAGE_TYPE = {1: "home", 2: "home", 3: "inquiry", 4: "listing", 5: "offer", 6: "listing", 7: "offer", 8: "inquiry", 9: "inquiry", 10: "inquiry", 11: "inquiry"}

SEARCH_BOTS = ["Googlebot", "Bingbot", "OAI-SearchBot", "Claude-SearchBot", "PerplexityBot", "Applebot"]
TRAINING_BOTS = ["GPTBot", "ClaudeBot", "Google-Extended", "Applebot-Extended"]


def readb(p):
    b = Path(p).read_bytes()
    SOURCES.append({"file": str(p), "sha256": hashlib.sha256(b).hexdigest()})
    return b


def read(p):
    return readb(p).decode("utf-8", errors="replace")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ---------- robots.txt (RFC 9309 group selection: the group naming the product token, else '*') ----------
def robots_groups(text):
    groups, cur, last_was_ua = [], None, False
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        k, v = [x.strip() for x in line.split(":", 1)]
        k = k.lower()
        if k == "user-agent":
            if not last_was_ua:
                cur = {"agents": [], "rules": []}
                groups.append(cur)
            cur["agents"].append(v.lower())
            last_was_ua = True
        elif k in ("allow", "disallow") and cur is not None:
            cur["rules"].append((k, v))
            last_was_ua = False
        else:
            last_was_ua = False
    return groups


def robots_verdict(groups, bot):
    named = [g for g in groups if bot.lower() in g["agents"]]
    chosen = named or [g for g in groups if "*" in g["agents"]]
    rules = [r for g in chosen for r in g["rules"]]
    # longest matching rule for the root path "/" wins; an empty Disallow matches nothing
    best = None
    for k, v in rules:
        if v and "/".startswith(v.rstrip("*").rstrip("$") or "/"):
            if best is None or len(v) > len(best[1]) or (len(v) == len(best[1]) and k == "allow"):
                best = (k, v)
    return {"group": "named" if named else ("*" if chosen else "none"), "root_allowed": best is None or best[0] == "allow",
            "rules": rules}


# ---------- served HTML ----------
def visible_text(src):
    s = re.sub(r"(?is)<(script|style|noscript|svg)\b.*?</\1>", " ", src)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    return re.sub(r"\s+", " ", s).strip()


def snippet_directives(src):
    metas = [m for m in re.findall(r"<meta\b[^>]*>", src, re.I) if re.search(r"name=[\"']?(robots|googlebot|bingbot)", m, re.I)]
    return {"robots_meta_tags": [m[:300] for m in metas],
            "nosnippet": len(re.findall(r"nosnippet", src, re.I)) - len(re.findall(r"data-nosnippet", src, re.I)),
            "max_snippet": len(re.findall(r"max-snippet", src, re.I)),
            "data_nosnippet": len(re.findall(r"data-nosnippet", src, re.I)),
            "noindex_in_robots_meta": sum(1 for x in metas if re.search(r"noindex|\bnone\b", x, re.I)),
            "nosnippet_or_max_snippet_in_robots_meta": sum(1 for x in metas if re.search(r"nosnippet|max-snippet", x, re.I))}


def header_file(p):
    t = read(p)
    if p.suffix == ".json":
        h = {k.lower(): v for k, v in json.loads(t).items()}
    else:
        h = {}
        for line in t.splitlines():
            if ":" in line and not line.startswith("#") and not line.startswith("HTTP/"):
                k, v = line.split(":", 1)
                h[k.strip().lower()] = v.strip()
    return {"x_robots_tag": h.get("x-robots-tag"), "server": h.get("server"), "cf_ray": bool(h.get("cf-ray")),
            "x_vercel_cache": h.get("x-vercel-cache"), "x_powered_by": h.get("x-powered-by"), "content_type": h.get("content-type"),
            "vary": h.get("vary")}


def main():
    m = {"note": "Every figure is read from saved files; nothing was fetched. Locators are the keys below."}

    # robots.txt on the three hosts, with byte identity across the three saved captures of each
    robots = {"www": [AR / "raw/robots/www-robots.txt", D / "fetch/2026-11-08t020000z-stevens-ai-search-website-01/002-robots.txt",
                      D / "fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/002-robots.txt"],
              "online": [AR / "raw/robots/online-robots.txt", D / "fetch/2026-11-08t020000z-stevens-ai-search-website-03/002-robots.txt",
                         D / "fetch/2026-11-07t113009z-stevens-crawl-plan-website-02/002-robots.txt"],
              "admissions": [AR / "raw/robots/admissions-robots.txt", D / "fetch/2026-11-08t020000z-stevens-ai-search-website-02/002-robots.txt",
                             D / "fetch/2026-11-07t113009z-stevens-crawl-plan-website-01/002-robots.txt"]}
    m["robots"] = {}
    for host, files in robots.items():
        text = read(files[0])
        for f in files[1:]:
            readb(f)
        g = robots_groups(text)
        m["robots"][host] = {"file": str(files[0]), "captures_identical": len({sha(f) for f in files}) == 1,
                             "capture_sha256": {str(f): sha(f) for f in files}, "groups": g,
                             "search_bots": {b: robots_verdict(g, b) for b in SEARCH_BOTS},
                             "training_bots": {b: robots_verdict(g, b) for b in TRAINING_BOTS}}
    m["robots_training_blocked"] = {h: [b for b, v in r["training_bots"].items() if not v["root_allowed"]] for h, r in m["robots"].items()}
    m["robots_search_blocked"] = {h: [b for b, v in r["search_bots"].items() if not v["root_allowed"]] for h, r in m["robots"].items()}

    # snippet directives and X-Robots-Tag in every saved served page and header file
    pages = {"www home (2026-11-07)": D / "fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/001-index.html",
             "online home (2026-11-07)": D / "fetch/2026-11-07t113009z-stevens-crawl-plan-website-02/001-index.html",
             "URL 3 campus visit (2026-11-08)": AR / "raw/markdown/03-accept-markdown.body",
             "URL 5 www CS master's offer (2026-11-08)": AR / "raw/markdown/05-accept-markdown.body",
             "URL 7 online MSCS offer (2026-11-08)": AR / "raw/markdown/07-accept-markdown.body"}
    m["served_html_snippet_directives"] = {k: dict(snippet_directives(read(p)), file=str(p)) for k, p in pages.items()}
    heads = {"URL 3": AR / "raw/markdown/03-accept-markdown.headers.json", "URL 5": AR / "raw/markdown/05-accept-markdown.headers.json",
             "URL 7": AR / "raw/markdown/07-accept-markdown.headers.json",
             "www home HEAD": D / "fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/001-www-headers.txt",
             "news article HEAD": D / "fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/009-article-headers.txt"}
    m["headers"] = {k: dict(header_file(p), file=str(p)) for k, p in heads.items()}

    # PageSpeed (Lighthouse 13.6.0): crawlability and the form and name audits, per run
    a11y_ids = ["label", "button-name", "link-name", "select-name", "aria-input-field-name", "autocomplete-valid"]
    m["psi"] = {}
    for n in URLS:
        for s in ("mobile", "desktop"):
            p = AR / ("raw/psi-key/%02d-%s.json" % (n, s))
            lr = json.loads(read(p))["lighthouseResult"]
            A = lr["audits"]
            row = {"url": URLS[n], "page_type": PAGE_TYPE[n], "is_crawlable": A["is-crawlable"]["score"],
                   "accessibility_score": lr["categories"]["accessibility"]["score"], "audits": {}}
            for i in a11y_ids:
                a = A.get(i) or {}
                row["audits"][i] = {"score": a.get("score"), "mode": a.get("scoreDisplayMode"),
                                    "failing": [((x.get("node") or {}).get("snippet") or "")[:200] for x in (a.get("details") or {}).get("items", [])]
                                    if a.get("score") == 0 else []}
            m["psi"]["%02d-%s" % (n, s)] = row
    m["psi_rollup"] = {
        "is_crawlable_all_pass": all(r["is_crawlable"] == 1 for r in m["psi"].values()),
        "form_pages": sorted({k[:2] for k, r in m["psi"].items() if r["audits"]["label"]["mode"] != "notApplicable"}),
        "name_or_label_failures": {k: [i for i in ("label", "button-name", "link-name", "select-name", "aria-input-field-name") if r["audits"][i]["score"] == 0]
                                   for k, r in m["psi"].items() if any(r["audits"][i]["score"] == 0 for i in ("label", "button-name", "link-name", "select-name", "aria-input-field-name"))}}

    # local Lighthouse 13.4.1, Agentic Browsing
    m["agentic"] = {}
    for n in URLS:
        for s in ("mobile", "desktop"):
            p = AR / ("raw/lighthouse/%02d-%s.json" % (n, s))
            d = json.loads(read(p))
            cat = d["categories"]["agentic-browsing"]
            res = {}
            for r in cat["auditRefs"]:
                a = d["audits"][r["id"]]
                res[r["id"]] = {"score": a.get("score"), "mode": a.get("scoreDisplayMode")}
            counted = {k: v for k, v in res.items() if v["mode"] not in ("notApplicable", "manual", "informative")}
            passed = [k for k, v in counted.items() if v["score"] is not None and v["score"] >= 0.9]
            m["agentic"]["%02d-%s" % (n, s)] = {"url": URLS[n], "lighthouse": d.get("lighthouseVersion"), "fetch_time": d.get("fetchTime"),
                                                "fraction": "%d/%d" % (len(passed), len(counted)),
                                                "failed": sorted(set(counted) - set(passed)), "audits": res}
    m["agentic_rollup"] = {"runs": len(m["agentic"]),
                           "urls_with_a_failed_audit": sorted({k[:2] for k, v in m["agentic"].items() if v["failed"]}),
                           "failed_by_audit": {a: sorted({k[:2] for k, v in m["agentic"].items() if a in v["failed"]})
                                               for a in ("agent-accessibility-tree", "cumulative-layout-shift", "llms-txt")},
                           "llms_txt_pass_urls": sorted({k[:2] for k, v in m["agentic"].items() if v["audits"]["llms-txt"]["score"] == 1})}

    # llms.txt: which hosts have one; every link in the online file against the saved online crawl records
    llms_logs = {"www": D / "llms-www-fetch-log.md", "admissions": D / "llms-admissions-fetch-log.md", "online": D / "llms-online-fetch-log.md"}
    m["llms_fetch_status"] = {}
    for h, p in llms_logs.items():
        row = [l for l in read(p).splitlines() if l.startswith("| https://") and "/llms.txt" in l][0]
        m["llms_fetch_status"][h] = {"status": row.split("|")[2].strip(), "log": str(p)}
    lt = read(D / "fetch/2026-11-08t020000z-stevens-ai-search-website-03/001-llms.txt")
    links = re.findall(r"\]\((https?://[^)\s]+)\)", lt)
    recs = {}
    files = sorted(glob.glob(str(D / "crawl/2026-11-07/online/*-pages-*.json")))
    for f in files:
        dd = json.loads(read(f))
        for it in ((dd["tasks"][0].get("result") or [None])[0] or {}).get("items") or []:
            recs[it["url"].rstrip("/") + "/"] = it
    m["llms_links"] = []
    for u in links:
        r = recs.get(u.rstrip("/") + "/")
        m["llms_links"].append({"url": u, "crawl_status": r.get("status_code") if r else None,
                                "crawl_resource_type": r.get("resource_type") if r else None})
    m["llms_links_summary"] = {"links": len(links), "unique": len(set(links)),
                               "status_200": sum(1 for x in m["llms_links"] if x["crawl_status"] == 200),
                               "other_status": [x for x in m["llms_links"] if x["crawl_status"] not in (200, None)],
                               "no_saved_record": [x["url"] for x in m["llms_links"] if x["crawl_status"] is None],
                               "crawl_files": files}
    # facts in llms.txt about the online MSCS, checked against the served HTML of URL 7 (2026-11-08)
    t7 = visible_text(read(AR / "raw/markdown/07-accept-markdown.body"))
    facts = {"$800 per credit": r"\$800 per credit", "30 credits (MSCS)": r"30 credit", "$5,250 certificate": r"\$5,250",
             "9 credits certificate": r"9 credits", "no GMAT/GRE": r"No GRE(/| or )GMAT|GRE/GMAT Not Required",
             "no letters of recommendation": r"no recommendation letters|without recommendation letters",
             "MSCS ranked No. 1 in New Jersey (U.S. News)": r"No\. ?1[^.]{0,120}New Jersey|New Jersey[^.]{0,120}No\. ?1"}
    m["llms_mscs_facts_on_url7"] = {k: bool(re.search(v, t7, re.I)) for k, v in facts.items()}
    m["url7_ranking_claims"] = re.findall(r"(?:Ranked No\. \d+ of \"[^\"]+\" by [A-Z][\w ]+|#\d+ in [^—]{5,80}— U\.S\. News[^.]*|ranked No\. \d+ on [^.]{5,120})", t7)

    # offer pages: first-hand signals (AI-09)
    t5 = visible_text(read(AR / "raw/markdown/05-accept-markdown.body"))
    def offer_signals(t):
        fac = re.search(r"FACULTY(.{0,1200})", t)
        return {"visible_chars": len(t),
                "faculty_section_names": re.findall(r"([A-Z][a-z]+ [A-Z][a-z]+) (?:Associate Professor|Teaching (?:Assistant )?Professor|Senior Lecturer|Lecturer|Professor)",
                                                    fac.group(1)) if fac else [],
                "student_or_alumni_quotes": len(re.findall(r"(?:Computer Science (?:Master's )?(?:Student|Graduate))|’\d\d, M\.S\.", t)),
                "method_terms": sorted({w for w in ("Scrum", "XP", "Lean", "REST", "WebSockets", "Cassandra", "Android", "iOS") if re.search(r"\b%s\b" % re.escape(w), t)}),
                "limitation_phrases": [p for p in ("A bachelor's degree is required", "when you earn the required grades", "Limited in number",
                                                   "Official transcripts are due within 2 months") if p.lower() in t.lower()],
                "mentions_bachelor_cybersecurity": "Bachelor of Science program in Cybersecurity" in t}
    m["offer_pages"] = {"05": offer_signals(t5), "07": offer_signals(t7)}
    m["offer_pages"]["05"]["mentions_cybersecurity_student_outcomes"] = bool(re.search(r"cybersecurity requirements appropriate to its solution", t5))
    m["offer_pages"]["05"]["mentions_institution_cae_cd"] = "Center of Academic Excellence in Cyber Defense" in t5

    # the lead form in URL 7's served HTML (AI-15) and booking links on the saved online pages (AI-11)
    b7 = read(AR / "raw/markdown/07-accept-markdown.body")
    m["url7_form"] = {"labels": [html.unescape(x).strip() for x in re.findall(r"<label[^>]*>([^<]*)", b7)],
                      "how_did_you_hear": bool(re.search(r"how did you hear|hear about us", b7, re.I))}
    m["booking_links"] = {"url7_schedule_a_call": len(re.findall(r"schedule a call", t7, re.I)),
                          "url11_screenshot": "the saved screenshot screens/11-desktop.webp shows 'SCHEDULE A CALL' in the header and a 'Schedule a Consultation' button (read visually)"}

    # request-information screenshots saved inside the PageSpeed desktop files
    (OUT / "screens").mkdir(exist_ok=True)
    m["form_screens"] = {}
    for n in (9, 10, 11):
        p = AR / ("raw/psi-key/%02d-desktop.json" % n)
        sc = json.loads(read(p))["lighthouseResult"]["fullPageScreenshot"]["screenshot"]
        hdr, b64 = sc["data"].split(",", 1)
        raw = base64.b64decode(b64)
        out = OUT / "screens" / ("%02d-desktop.webp" % n)
        out.write_bytes(raw)
        m["form_screens"]["%02d" % n] = {"from": str(p) + " lighthouseResult.fullPageScreenshot.screenshot", "saved_as": str(out),
                                         "sha256": hashlib.sha256(raw).hexdigest(), "width": sc.get("width"), "height": sc.get("height")}

    log = json.loads(read(AR / "run-log.json"))
    m["run_log_rows"] = {k: sum(1 for e in log if e.get("kind") == k) for k in sorted({e.get("kind") for e in log})}
    m["sources"] = sorted({s["file"]: s for s in SOURCES}.values(), key=lambda s: s["file"])
    (OUT / "metrics.json").write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n")
    print("wrote", OUT / "metrics.json", "sources", len(m["sources"]))


if __name__ == "__main__":
    main()
