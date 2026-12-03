"""Compute the SEO health audit metrics from saved DataForSEO crawl files only.

Run from the vault root:
    python3 -I "Projects/Active/Stevens online presence audit/deliverables/seo-audit-data/analyze.py"

Reads deliverables/crawl/2026-11-07 (no network), writes metrics.json next to this file.
For each crawl task it uses the files of the last retrieval: the highest-numbered
summary-final file and the result files numbered after it.
"""
import glob
import hashlib
import json
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

PJ = Path("Projects/Active/Stevens online presence audit")
CRAWL = PJ / "deliverables/crawl/2026-11-07"
OUT = PJ / "deliverables/seo-audit-data/metrics.json"
SITEMAP = PJ / "deliverables/fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/003-sitemap.xml"
TASKS = {"www": "www", "admissions": "admissions", "online": "online"}
EX = 10  # example URLs kept per finding


def num(p):
    return int(Path(p).name.split("-")[0])


def latest(folder):
    """Files of the last retrieval in a task folder, keyed by kind."""
    files = sorted(glob.glob(str(CRAWL / folder / "*.json")), key=num)
    finals = [f for f in files if "-summary-final" in f]
    start = num(finals[-1])
    kinds = defaultdict(list)
    kinds["summary"] = [finals[-1]]
    for f in files:
        if num(f) <= start:
            continue
        name = Path(f).name.split("-", 1)[1].rsplit(".", 1)[0]
        kind = re.sub(r"-\d+$", "", name)
        kinds[kind].append(f)
    return kinds


def items(files):
    out = []
    for f in files:
        d = json.load(open(f))
        r = (d["tasks"][0].get("result") or [None])[0] or {}
        out += r.get("items") or []
    return out


def src(files):
    return [{"file": str(Path(f)), "sha256": hashlib.sha256(Path(f).read_bytes()).hexdigest()} for f in files]


def med(xs):
    xs = [x for x in xs if isinstance(x, (int, float))]
    return {"n": len(xs), "median": statistics.median(xs) if xs else None,
            "p90": sorted(xs)[int(0.9 * (len(xs) - 1))] if xs else None, "max": max(xs) if xs else None}


def path_of(u):
    return urlsplit(u).path


def host_metrics(folder):
    k = latest(folder)
    summ = json.load(open(k["summary"][0]))["tasks"][0]["result"][0]
    pages = items(k["pages"])
    html = [p for p in pages if p.get("resource_type") == "html"]
    ok = [p for p in html if p.get("status_code") == 200]
    m = {"sources": {kind: src(fs) for kind, fs in k.items() if kind != "content"},
         "content_files": len(k.get("content", [])),
         "summary": {"crawl_status": summ.get("crawl_status"), "crawl_stop_reason": summ.get("crawl_stop_reason"),
                     "domain_info_checks": summ["domain_info"].get("checks"), "server": summ["domain_info"].get("server"),
                     "page_metrics": summ.get("page_metrics")}}
    m["page_records"] = len(pages)
    m["resource_type"] = dict(Counter(p.get("resource_type") for p in pages))
    m["status_code"] = dict(Counter(str(p.get("status_code")) for p in pages))
    bad = [p for p in pages if (p.get("status_code") or 0) >= 400]
    m["errors_4xx_5xx"] = {"count": len(bad), "examples": [p["url"] for p in bad[:EX]],
                           "from_sitemap": sum(1 for p in bad if (p.get("checks") or {}).get("from_sitemap"))}
    red = [p for p in pages if 300 <= (p.get("status_code") or 0) < 400]
    m["redirect_pages"] = {"count": len(red), "examples": [{"url": p["url"], "status": p["status_code"], "location": p.get("location")} for p in red[:EX]],
                           "to_other_host": sum(1 for p in red if p.get("location") and urlsplit(p["location"]).netloc not in ("", urlsplit(p["url"]).netloc)),
                           "http_location": sum(1 for p in red if (p.get("location") or "").startswith("http://"))}
    # HTML pages answering 200
    def c(fn):
        return sum(1 for p in ok if fn(p))
    def ex(fn):
        return [p["url"] for p in ok if fn(p)][:EX]
    meta = lambda p: p.get("meta") or {}
    h1 = lambda p: (meta(p).get("htags") or {}).get("h1") or []
    can = lambda p: meta(p).get("canonical")
    checks = lambda p: p.get("checks") or {}
    m["html_200"] = len(ok)
    m["titles"] = {"missing": c(lambda p: not meta(p).get("title")),
                   "length": med([meta(p).get("title_length") for p in ok]),
                   "over_60_chars": c(lambda p: (meta(p).get("title_length") or 0) > 60),
                   "dataforseo_title_too_long": c(lambda p: checks(p).get("title_too_long")),
                   "duplicate_flag": c(lambda p: p.get("duplicate_title")),
                   "bare_brand_name": c(lambda p: (meta(p).get("title") or "").strip() == "Stevens Institute of Technology"),
                   "bare_brand_name_examples": ex(lambda p: (meta(p).get("title") or "").strip() == "Stevens Institute of Technology")}
    m["descriptions"] = {"missing": c(lambda p: not meta(p).get("description")), "missing_examples": ex(lambda p: not meta(p).get("description")),
                         "length": med([meta(p).get("description_length") for p in ok if meta(p).get("description")]),
                         "duplicate_flag": c(lambda p: p.get("duplicate_description"))}
    m["h1"] = {"missing": c(lambda p: len(h1(p)) == 0), "missing_examples": ex(lambda p: len(h1(p)) == 0),
               "multiple": c(lambda p: len(h1(p)) > 1), "multiple_examples": ex(lambda p: len(h1(p)) > 1)}
    selfcan = lambda p: can(p) and can(p).rstrip("/") == p["url"].rstrip("/")
    m["canonical"] = {"missing": c(lambda p: not can(p)), "missing_examples": ex(lambda p: not can(p)),
                      "self": c(selfcan),
                      "other_url": c(lambda p: can(p) and not selfcan(p)),
                      "other_url_examples": [{"url": p["url"], "canonical": can(p)} for p in ok if can(p) and not selfcan(p)][:EX],
                      "to_index_path": c(lambda p: (can(p) or "").rstrip("/").endswith("/index"))}
    m["robots_meta_nofollow_or_noindex"] = c(lambda p: meta(p).get("follow") is False)
    m["duplicate_content_flag"] = c(lambda p: p.get("duplicate_content"))
    m["orphan_pages"] = {"count": c(lambda p: checks(p).get("is_orphan_page")), "examples": ex(lambda p: checks(p).get("is_orphan_page"))}
    m["from_sitemap"] = c(lambda p: checks(p).get("from_sitemap"))
    m["not_from_sitemap"] = {"count": c(lambda p: not checks(p).get("from_sitemap")), "examples": ex(lambda p: not checks(p).get("from_sitemap"))}
    m["https_to_http_links_pages"] = c(lambda p: checks(p).get("https_to_http_links"))
    m["links_to_redirects_pages"] = c(lambda p: checks(p).get("has_links_to_redirects"))
    m["broken_links_pages"] = c(lambda p: p.get("broken_links"))
    m["broken_resources_pages"] = c(lambda p: p.get("broken_resources"))
    m["structured_data"] = {"has_micromarkup": c(lambda p: checks(p).get("has_micromarkup")),
                            "micromarkup_errors": c(lambda p: checks(p).get("has_micromarkup_errors"))}
    m["social_tags_present"] = c(lambda p: bool(meta(p).get("social_media_tags")))
    m["images_without_alt_pages"] = c(lambda p: checks(p).get("no_image_alt"))
    m["render_blocking_pages"] = c(lambda p: checks(p).get("has_render_blocking_resources"))
    m["low_content_rate_pages"] = c(lambda p: checks(p).get("low_content_rate"))
    m["word_count"] = med([(meta(p).get("content") or {}).get("plain_text_word_count") for p in ok])
    m["click_depth"] = dict(sorted(Counter(str(p.get("click_depth")) for p in ok).items()))
    m["html_size_bytes"] = med([p.get("size") for p in ok])
    m["largest_html_page"] = max(ok, key=lambda p: p.get("size") or 0)["url"] if ok else None
    m["dom_complete_ms_crawler"] = med([(p.get("page_timing") or {}).get("dom_complete") for p in ok])
    m["duration_ms_crawler"] = med([(p.get("page_timing") or {}).get("duration_time") for p in ok])
    m["no_content_encoding_pages"] = c(lambda p: checks(p).get("no_content_encoding"))
    tmpl = [p for p in ok if re.match(r"^/page-[a-z-]+/", path_of(p["url"]))]
    m["page_template_paths"] = {"count": len(tmpl), "prefixes": dict(Counter(path_of(p["url"]).split("/")[1] for p in tmpl)),
                                "examples": [p["url"] for p in tmpl[:EX]]}
    m["lorem_ipsum_pages"] = {"count": c(lambda p: checks(p).get("lorem_ipsum")), "examples": ex(lambda p: checks(p).get("lorem_ipsum"))}
    # endpoint results
    dt = items(k.get("duplicate-title", []))
    m["duplicate_title_groups"] = {"groups": len(dt), "pages": sum(len(g.get("pages") or []) for g in dt),
                                   "largest": sorted([{"title": g.get("accumulator"), "pages": len(g.get("pages") or [])} for g in dt],
                                                     key=lambda x: -x["pages"])[:EX]}
    dd = items(k.get("duplicate-description", []))
    m["duplicate_description_groups"] = {"groups": len(dd), "pages": sum(len(g.get("pages") or []) for g in dd),
                                         "largest": sorted([{"description": (g.get("accumulator") or "")[:120], "pages": len(g.get("pages") or [])} for g in dd],
                                                           key=lambda x: -x["pages"])[:EX]}
    rc = items(k.get("redirect-chains", []))
    m["redirect_chains"] = {"count": len(rc), "examples": [{"hop_pairs": [[h.get("link_from"), h.get("link_to")] for h in (g.get("chain") or [])], "hops": len(g.get("chain") or []),
                                                             "loop": g.get("is_redirect_loop")} for g in rc[:EX]]}
    ni = items(k.get("non-indexable", []))
    m["non_indexable"] = {"count": len(ni), "reasons": dict(Counter(i.get("reason") for i in ni)),
                          "examples": [{"url": i.get("url"), "reason": i.get("reason")} for i in ni[:EX]]}
    bl = items(k.get("broken-links", []))
    m["broken_links"] = {"records": len(bl), "unique_targets": len({i.get("link_to") for i in bl}),
                         "internal": sum(1 for i in bl if i.get("direction") == "internal"),
                         "external": sum(1 for i in bl if i.get("direction") == "external"),
                         "by_type": dict(Counter(i.get("type") for i in bl)),
                         "target_status": dict(Counter(str(i.get("page_to_status_code")) for i in bl)),
                         "top_targets": Counter(i.get("link_to") for i in bl).most_common(EX)}
    return m


FETCH = PJ / "deliverables/fetch"
ROBOTS = {"www": FETCH / "2026-11-07t104532z-stevens-online-presence-audit-website-01/002-robots.txt",
          "admissions": FETCH / "2026-11-07t113009z-stevens-crawl-plan-website-01/002-robots.txt",
          "online": FETCH / "2026-11-07t113009z-stevens-crawl-plan-website-02/002-robots.txt"}
SITEMAPS = {"www": SITEMAP, "online": FETCH / "2026-11-07t113009z-stevens-crawl-plan-website-02/003-sitemap.xml"}


def robots(host):
    lines = [l.strip() for l in ROBOTS[host].read_text().splitlines() if l.strip() and not l.startswith("#")]
    groups, cur, prev = {}, [], None
    for l in lines:
        k, _, v = l.partition(":")
        k, v = k.strip().lower(), v.strip()
        if k == "user-agent":
            if prev != "user-agent":
                cur = []  # consecutive User-agent lines share one group
            cur.append(v)
            groups.setdefault(v, [])
        elif k in ("allow", "disallow"):
            for ua in cur:
                groups[ua].append(f"{k}: {v}")
        prev = k
    return {"file": str(ROBOTS[host]), "groups": groups,
            "sitemaps": [l.split(":", 1)[1].strip() for l in lines if l.lower().startswith("sitemap:")],
            "crawl_delay": [l for l in lines if l.lower().startswith("crawl-delay")]}


def sitemap_stats(host, pages):
    f = SITEMAPS[host]
    txt = f.read_text()
    locs = [l.replace("&apos;", "'").replace("&amp;", "&") for l in re.findall(r"<loc>([^<]+)</loc>", txt)]
    lastmods = re.findall(r"<lastmod>([^<]+)</lastmod>", txt)
    key = lambda u: u.rstrip("/") or u
    crawled = {key(p["url"]): p for p in pages}
    found = [crawled[key(u)] for u in locs if key(u) in crawled]
    return {"file": str(f), "sitemap_urls": len(locs), "crawled": len(found),
            "status_of_crawled_sitemap_urls": dict(Counter(str(p.get("status_code")) for p in found)),
            "lastmod_count": len(lastmods), "lastmod_distinct_dates": len({l[:10] for l in lastmods}),
            "lastmod_min": min(lastmods) if lastmods else None, "lastmod_max": max(lastmods) if lastmods else None}


def sitemap_coverage(www_pages):
    locs = [l.replace("&apos;", "'").replace("&amp;", "&") for l in re.findall(r"<loc>([^<]+)</loc>", SITEMAP.read_text())]
    key = lambda u: u.rstrip("/") or u
    crawled = {key(p["url"]): p for p in www_pages}
    found = [crawled[key(u)] for u in locs if key(u) in crawled]
    return {"sitemap_urls": len(locs), "crawled_in_main_crawl": len(found),
            "status_of_crawled_sitemap_urls": dict(Counter(str(p.get("status_code")) for p in found)),
            "non_200_examples": [{"url": p["url"], "status": p.get("status_code")} for p in found if p.get("status_code") != 200][:EX],
            "page_template_prefix_in_sitemap": sum(1 for u in locs if re.match(r"^/page-[a-z-]+/", path_of(u)))}


def supplement():
    base = CRAWL / "www-supplement"
    files = sorted(glob.glob(str(base / "pilot/*instant*.json")) + glob.glob(str(base / "batch-*/*instant*.json")), key=num)
    by_url = {}
    for f in files:  # later files (retries, resumed passes) replace earlier ones for the same URL
        d = json.load(open(f))
        t = d["tasks"][0]
        u = (t.get("data") or {}).get("url")
        if t.get("status_code") != 20000 or not u:
            continue
        its = ((t.get("result") or [{}])[0] or {}).get("items") or []
        by_url[u] = its[0] if its else None
    lst = [u for u in (base / "uncrawled-urls.txt").read_text().split("\n") if u]
    recs = [by_url.get(u) for u in lst]
    got = [r for r in recs if r]
    redir = [(u, r) for u, r in zip(lst, recs) if r and r.get("url", "").rstrip("/") != u.rstrip("/")]
    ok = [r for r in got if r.get("status_code") == 200 and r.get("resource_type") == "html"]
    meta = lambda p: p.get("meta") or {}
    return {"list": len(lst), "with_record": len(got), "no_page": [u for u, r in zip(lst, recs) if u in by_url and r is None],
            "missing_response": [u for u in lst if u not in by_url][:EX],
            "returned_other_url": len(redir),
            "returned_other_url_examples": [{"requested": u, "returned": r.get("url")} for u, r in redir[:EX]],
            "status_code": dict(Counter(str(r.get("status_code")) for r in got)),
            "errors_4xx": [r.get("url") for r in got if (r.get("status_code") or 0) >= 400][:EX],
            "html_200_unique_returned": len({r.get("url") for r in ok}),
            "html_200_missing_description": sum(1 for r in ok if not meta(r).get("description")),
            "html_200_missing_h1": sum(1 for r in ok if not (meta(r).get("htags") or {}).get("h1")),
            "sections": Counter(path_of(u).split("/")[1] for u in lst).most_common(15),
            "email_like_paths": sum(1 for u in lst if "@" in u)}


def supplement_links(sup):
    """Internal anchor links (from the www crawl task's saved links) that point at supplement URLs answering 404."""
    base = CRAWL / "www-supplement"
    lst = [u for u in (base / "uncrawled-urls.txt").read_text().split("\n") if u]
    status = {}
    for f in sorted(glob.glob(str(base / "pilot/*instant*.json")) + glob.glob(str(base / "batch-*/*instant*.json")), key=num):
        t = json.load(open(f))["tasks"][0]
        u = (t.get("data") or {}).get("url")
        its = ((t.get("result") or [{}])[0] or {}).get("items") or [] if t.get("status_code") == 20000 else None
        if u and its is not None:
            status[u] = (its[0].get("status_code"), its[0].get("url")) if its else (None, None)
    lk = lambda u: u.split("#")[0].rstrip("/").lower()
    dead = {lk(u) for u, (st, _) in status.items() if st and st >= 400}
    redirected = [(u, got) for u, (st, got) in status.items() if st and st >= 400 and got and got.rstrip("/") != u.rstrip("/")]
    via_redirect = len(redirected)
    case_only = sum(1 for u, got in redirected if got.rstrip("/").lower() == u.rstrip("/").lower())
    off_host = sum(1 for u, got in redirected if urlsplit(got).netloc != urlsplit(u).netloc)
    seen, links_to_dead, sources = set(), 0, Counter()
    by_offset = {}
    for f in sorted(glob.glob(str(base / "retrieval/*-links-*.json")), key=num):
        d = json.load(open(f))
        if d.get("status_code") != 20000 or d.get("cost") != 0:
            continue
        r = (d["tasks"][0].get("result") or [{}])[0] or {}
        by_offset[r.get("offset", Path(f).stem.rsplit("-", 1)[1])] = r.get("items") or []
    for its in by_offset.values():
        for i in its:
            to = lk(i.get("link_to") or "")
            if to in dead:
                links_to_dead += 1
                sources[i.get("link_from")] += 1
    news_pages = [s for s in sources if path_of(s).startswith("/news/")]
    return {"targets_404": len(dead), "targets_404_after_redirect": via_redirect,
            "after_redirect_case_only": case_only, "after_redirect_other_path": via_redirect - case_only,
            "after_redirect_off_host": off_host,
            "after_redirect_other_path_examples": [{"requested": u, "returned": g} for u, g in redirected
                                                   if g.rstrip("/").lower() != u.rstrip("/").lower()][:EX],
            "linking_pages_under_news": len(news_pages),
            "links_from_news_pages": sum(sources[s] for s in news_pages),
            "internal_anchor_links_to_them": links_to_dead, "pages_linking_to_them": len(sources),
            "top_linking_pages": sources.most_common(EX), "link_pages_read": len(by_offset)}


def main():
    out = {"generated_from": str(CRAWL), "hosts": {}}
    for h, folder in TASKS.items():
        out["hosts"][h] = host_metrics(folder)
    www_pages = items(latest("www")["pages"])
    out["hosts"]["www"]["sitemap_coverage"] = sitemap_coverage(www_pages)
    out["www_supplement"] = supplement()
    out["www_supplement"]["links_to_404_targets"] = supplement_links(out["www_supplement"])
    out["www_supplement"]["list_summary"] = json.loads((CRAWL / "www-supplement/list-summary.json").read_text())
    out["www_supplement"]["list_case_duplicates"] = len([u for u in (CRAWL / "www-supplement/uncrawled-urls.txt").read_text().split("\n") if u]) - \
        len({u.lower().rstrip("/") for u in (CRAWL / "www-supplement/uncrawled-urls.txt").read_text().split("\n") if u})
    for h in TASKS:
        out["hosts"][h]["robots"] = robots(h)
    out["hosts"]["online"]["sitemap"] = sitemap_stats("online", items(latest("online")["pages"]))
    out["hosts"]["www"]["sitemap"] = sitemap_stats("www", www_pages)
    pilot = latest("pilot-www")
    ps = json.load(open(pilot["summary"][0]))["tasks"][0]["result"][0]
    out["pilot"] = {"task_folder": "pilot-www", "crawl_status": ps.get("crawl_status"), "crawl_stop_reason": ps.get("crawl_stop_reason")}
    OUT.write_text(json.dumps(out, indent=1, default=str))
    print("wrote", OUT, hashlib.sha256(OUT.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
