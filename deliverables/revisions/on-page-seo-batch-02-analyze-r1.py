"""Compute the on-page SEO checklist batch 02 evidence from saved Project files only.

Run from the vault root:
    python3 -I "Projects/Active/Stevens online presence audit/deliverables/checklists/on-page-seo-batch-02-data/analyze.py"

Reads the saved 2026-11-07 DataForSEO crawl (page records, content parsing and the www
supplement's internal link records) and the saved home page source of www and online. Makes no
network call. Writes metrics.json next to this file. Each top-level key is a locator used in the
batch summary and in the run items' evidence, written as `P <key>.<subkey>`. metrics.json lists
every file read with its SHA-256 under `sources`.

Page groups (the mapping of checklist page types to Stevens pages is an inference, stated in the
summary):
- www_html: www pages that answered 200 as HTML in the main crawl
- program: www_html pages whose path starts with /program/ and has no query string
- news: www_html pages whose path starts with /news/ and has no query string (the same rule as
  Technical SEO batch 01, crawl.www.news_articles)
- online_html: online.stevens.edu pages that answered 200 as HTML
- online_offer: online_html pages at /online-masters-<name>/, /online-mba/ or /certificates/<name>/
  with no query string
"""
import glob
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

PJ = Path("Projects/Active/Stevens online presence audit")
D = PJ / "deliverables"
CRAWL = D / "crawl/2026-11-07"
OUT = D / "checklists/on-page-seo-batch-02-data/metrics.json"
EX = 10  # examples kept per list
HOME = {
    "www": D / "fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/001-index.html",
    "online": D / "fetch/2026-11-07t113009z-stevens-crawl-plan-website-02/001-index.html",
}
SOURCES = []

YEAR = re.compile(r"\b(?:19|20)\d{2}\b")
MONTH = r"(?:January|February|March|April|May|June|July|August|September|October|November|December|Jan\.|Feb\.|Mar\.|Apr\.|Aug\.|Sept?\.|Oct\.|Nov\.|Dec\.)"
MONTH_DAY = re.compile(MONTH + r"\s+\d{1,2}\b")
CLOCK = re.compile(r"\b\d{1,2}(?::\d{2})?\s?(?:a\.?m\.?|p\.?m\.?)(?![a-z])", re.I)
GENERIC = re.compile(r"^\s*(?:click here|read more|learn more|here|more|link|this page|find out more)\s*[>»›]?\s*$", re.I)


def read(p):
    b = Path(p).read_bytes()
    SOURCES.append({"file": str(p), "sha256": hashlib.sha256(b).hexdigest()})
    return b.decode("utf-8", errors="replace")


def num(p):
    return int(Path(p).name.split("-")[0])


def latest(folder, kind):
    """Result files of one kind from the last retrieval in a crawl task folder (same rule as batch 01)."""
    files = sorted(glob.glob(str(CRAWL / folder / "*.json")), key=num)
    start = num([f for f in files if "-summary-final" in f][-1])
    keep = {}  # one file per kind and offset: a retried download keeps only its highest-numbered copy
    for f in files:
        if num(f) > start and re.search(r"-%s-\d+\.json$" % kind, Path(f).name):
            keep[Path(f).name.split("-", 1)[1]] = f
    return sorted(keep.values(), key=num)


def page_records(folder):
    out = {}
    for f in latest(folder, "pages"):
        d = json.loads(read(f))
        for it in ((d["tasks"][0].get("result") or [None])[0] or {}).get("items") or []:
            out[it["url"]] = it
    return [p for p in out.values() if p.get("resource_type") == "html" and p.get("status_code") == 200]


def path(u):
    return urlsplit(u).path


def meta(p, k):
    return (p.get("meta") or {}).get(k)


def og(p):
    return {k: v for k, v in (meta(p, "social_media_tags") or {}).items() if k.startswith("og:")}


def dup_groups(pages, key):
    g = defaultdict(list)
    for p in pages:
        v = key(p)
        if v:
            g[v].append(p["url"])
    groups = {k: sorted(v) for k, v in g.items() if len(v) > 1}
    return {"groups": len(groups), "pages": sum(len(v) for v in groups.values()),
            "list": [{"value": k, "urls": v} for k, v in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0]))]}


def stats(vals):
    vals = sorted(vals)
    if not vals:
        return {"n": 0}
    return {"n": len(vals), "min": vals[0], "median": vals[len(vals) // 2], "p90": vals[int(len(vals) * 0.9)], "max": vals[-1]}


def main():
    m = {"generated_from": str(CRAWL), "sources": SOURCES}
    www = page_records("www")
    onl = page_records("online")
    groups = {
        "www_html": www,
        "program": [p for p in www if path(p["url"]).startswith("/program/") and "?" not in p["url"]],
        "news": [p for p in www if path(p["url"]).startswith("/news/") and "?" not in p["url"]],
        "online_html": onl,
        "online_offer": [p for p in onl if "?" not in p["url"] and re.fullmatch(r"/(?:online-masters-[^/]+|online-mba|certificates/[^/]+)/", path(p["url"]))],
    }
    m["groups"] = {k: len(v) for k, v in groups.items()}
    m["online_offer_urls"] = sorted(p["url"] for p in groups["online_offer"])
    m["languages_of_parsed_text"] = "see Technical SEO batch 01 metrics.json content_language_main_topic_blocks"

    # titles
    t = {}
    for k in ("www_html", "news", "online_html"):
        ps = groups[k]
        yt = [(p["url"], meta(p, "title")) for p in ps if YEAR.search(meta(p, "title") or "")]
        t[k] = {"n": len(ps), "with_year": len(yt), "with_year_examples": yt[:EX],
                "with_year_by_section": dict(Counter(path(u).split("/")[1] for u, _ in yt).most_common(12))}
    t["online_html"]["with_year_list"] = [(p["url"], meta(p, "title")) for p in groups["online_html"] if YEAR.search(meta(p, "title") or "")]
    t["news"]["duplicate_titles"] = dup_groups(groups["news"], lambda p: meta(p, "title"))
    t["news"]["with_month_and_day_or_clock_time"] = [(p["url"], meta(p, "title")) for p in groups["news"]
                                                       if MONTH_DAY.search(meta(p, "title") or "") or CLOCK.search(meta(p, "title") or "")]
    t["program"] = {"n": len(groups["program"]), "with_year": sum(1 for p in groups["program"] if YEAR.search(meta(p, "title") or ""))}
    t["online_offer"] = {"n": len(groups["online_offer"]), "with_year": sum(1 for p in groups["online_offer"] if YEAR.search(meta(p, "title") or ""))}
    m["titles"] = t

    # meta descriptions
    dsc = {}
    for k in ("program", "online_offer", "news"):
        ps = groups[k]
        missing = [p["url"] for p in ps if not (meta(p, "description") or "").strip()]
        vals = [meta(p, "description").strip() for p in ps if (meta(p, "description") or "").strip()]
        dsc[k] = {"n": len(ps), "missing": len(missing), "missing_list": missing if len(missing) <= 20 else missing[:EX],
                  "duplicates": dup_groups(ps, lambda p: (meta(p, "description") or "").strip()),
                  "length_chars": stats([len(v) for v in vals]),
                  "ending_in_ellipsis": sum(1 for v in vals if v.endswith(("...", "…"))),
                  "with_year": sum(1 for v in vals if YEAR.search(v)),
                  "under_40_chars": sorted([len(v), v, p["url"]] for p in ps for v in [(meta(p, "description") or "").strip()] if v and len(v) < 40)}
    dsc["news"]["duplicates"]["list"] = dsc["news"]["duplicates"]["list"][:EX]
    m["descriptions"] = dsc

    # favicon links on the saved home page source
    fav = {}
    for host, f in HOME.items():
        text = read(f)
        tags = [tag for tag in re.findall(r"<link\b[^>]*>", text, re.I) if re.search(r"rel=\"[^\"]*icon[^\"]*\"", tag, re.I)]
        fav[host] = {"file": str(f), "icon_link_tags": tags}
    m["favicon"] = fav

    # URLs
    u = {}
    for k in ("www_html", "online_html"):
        ps = groups[k]
        lower = Counter(p["url"].lower() for p in ps)
        u[k] = {"n": len(ps),
                "underscore_in_path": sorted(p["url"] for p in ps if "_" in path(p["url"])),
                "uppercase_in_path": sorted(p["url"] for p in ps if re.search(r"[A-Z]", path(p["url"]))),
                "urls_differing_only_by_case": sum(1 for v in lower.values() if v > 1)}
    for k in ("program", "online_offer", "news"):
        ps = groups[k]
        slugs = [path(p["url"]).rstrip("/").split("/")[-1] for p in ps]
        u[k] = {"n": len(ps),
                "slug_without_a_word": sorted(s for s in slugs if not re.search(r"[a-z]{3,}", s)),
                "slug_without_hyphen": sorted(s for s in slugs if "-" not in s),
                "underscore_in_path": sorted(p["url"] for p in ps if "_" in path(p["url"])),
                "uppercase_in_path": sorted(p["url"] for p in ps if re.search(r"[A-Z]", path(p["url"])))}
    for k in ("program", "online_offer"):  # evergreen offer URLs: a year, a month or season name, or a numeric date
        u[k]["date_in_path"] = sorted(p["url"] for p in groups[k] if re.search(
            r"(?:19|20)\d{2}|\d{1,2}[-/]\d{1,2}|(?:^|[/-])(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec|january|february|march|april|june|july|august|september|october|november|december|spring|summer|fall|autumn|winter)(?:[/-]|$)",
            path(p["url"]).lower()))
    m["urls"] = u

    # internal link records saved by the www supplement retrieval
    crawled_lower = {p["url"].lower(): p["url"] for p in www}
    case_variant = Counter()
    prog_urls = {p["url"] for p in groups["program"]}
    news_urls = {p["url"] for p in groups["news"]}
    n_links, err = 0, []
    up_paths, up_status, us_pages, us_files = Counter(), Counter(), Counter(), Counter()
    gen, gen_ex, gen_pages = Counter(), [], set()
    prog_to = defaultdict(set)
    news_cat, cat_targets = set(), Counter()
    for f in sorted(glob.glob(str(CRAWL / "www-supplement/retrieval/*-links-*.json")), key=num):
        d = json.loads(read(f))
        if "tasks" not in d:
            err.append(str(f))
            continue
        for it in (d["tasks"][0].get("result") or [{}])[0].get("items") or []:
            n_links += 1
            frm, to = it.get("link_from") or "", it.get("link_to") or ""
            tp = path(to)
            if re.search(r"[A-Z]", tp) and not tp.startswith("/sites/"):
                if to.lower() in crawled_lower and to not in crawled_lower.values():
                    case_variant[(to, crawled_lower[to.lower()])] += 1
                up_paths[tp] += 1
                up_status[str(it.get("page_to_status_code"))] += 1
            if "_" in tp:
                (us_files if tp.startswith("/sites/") else us_pages)[tp] += 1
            if frm in prog_urls:
                txt = it.get("text") or ""
                if GENERIC.match(txt):
                    gen[txt.strip().lower()] += 1
                    gen_pages.add(frm)
                    if len(gen_ex) < EX:
                        gen_ex.append([frm, txt.strip(), to])
                if tp.startswith("/news/") and "?" not in to:
                    prog_to["news_article"].add(frm)
                if tp.startswith("/profile/"):
                    prog_to["profile"].add(frm)
            if frm in news_urls and "category=" in urlsplit(to).query:
                news_cat.add(frm)
                cat_targets[tp] += 1
    m["internal_links"] = {
        "records": n_links, "files_without_result": err,
        "uppercase_target_paths": {"distinct": len(up_paths), "records": sum(up_paths.values()),
                                   "page_to_status_code": dict(up_status), "examples": up_paths.most_common(EX),
                                   "case_variants_of_crawled_pages": [[a, b, n] for (a, b), n in sorted(case_variant.items())]},
        "underscore_target_paths": {"pages_distinct": len(us_pages), "pages": sorted(us_pages),
                                    "files_under_sites_distinct": len(us_files)},
        "program_pages": {"n": len(prog_urls), "generic_anchor_texts": dict(gen), "pages_with_generic_anchor": len(gen_pages),
                          "generic_anchor_examples": gen_ex,
                          "pages_linking_to_a_news_article": len(prog_to["news_article"]),
                          "pages_linking_to_a_profile": len(prog_to["profile"])},
        "news_articles": {"n": len(news_urls), "linking_to_a_category_view": len(news_cat),
                          "category_view_paths": dict(cat_targets)},
    }

    # Open Graph tags as recorded by the crawler
    o = {}
    for k, ps in groups.items():
        o[k] = {"n": len(ps),
                "og_title": sum(1 for p in ps if og(p).get("og:title")),
                "og_description": sum(1 for p in ps if og(p).get("og:description")),
                "og_image": sum(1 for p in ps if og(p).get("og:image")),
                "og_image_size_tags": Counter("%sx%s" % (og(p).get("og:image:width"), og(p).get("og:image:height")) for p in ps if og(p).get("og:image")).most_common(5),
                "without_og_image_examples": [p["url"] for p in ps if not og(p).get("og:image")][:EX]}
    m["open_graph"] = o

    # images without alt, as flagged by the crawler (checks.no_image_alt)
    m["images_without_alt"] = {k: {"n": len(ps), "pages_flagged": sum(1 for p in ps if (p.get("checks") or {}).get("no_image_alt")),
                                   "examples": [p["url"] for p in ps if (p.get("checks") or {}).get("no_image_alt")][:EX]}
                               for k, ps in groups.items()}

    # tables found by DataForSEO content parsing (table_content), with or without cells marked as header
    want = {p["url"]: k for k in ("program", "news") for p in groups[k]}
    tab = {k: {"n": len(groups[k]), "pages_with_tables": 0, "pages_with_header_cells": 0, "without_header_cells": []} for k in ("program", "news")}
    seen = set()
    for f in latest("www", "content"):
        d = json.loads(read(f))
        url = ((d["tasks"][0].get("data") or {}).get("url")) or ""
        if url not in want or url in seen:
            continue
        seen.add(url)
        tables = []
        for r in d["tasks"][0].get("result") or []:
            for it in r.get("items") or []:
                pc = it.get("page_content") or {}
                for b in (pc.get("main_topic") or []) + (pc.get("secondary_topic") or []):
                    tables += b.get("table_content") or []
        if tables:
            g = tab[want[url]]
            g["pages_with_tables"] += 1
            if any(c.get("is_header") for tb in tables for row in (tb.get("header") or []) + (tb.get("body") or []) for c in row.get("row_cells") or []):
                g["pages_with_header_cells"] += 1
            else:
                g["without_header_cells"].append(url)
    for k in tab:
        tab[k]["content_records_matched"] = sum(1 for u2 in seen if want[u2] == k)
    m["tables"] = tab

    OUT.write_text(json.dumps(m, indent=1, ensure_ascii=False, default=str) + "\n")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
