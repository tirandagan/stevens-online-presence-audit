"""Compute the Technical SEO checklist batch 01 evidence from saved Project files only.

Run from the vault root:
    python3 -I "Projects/Active/Stevens online presence audit/deliverables/checklists/technical-seo-batch-01-data/analyze.py"

Reads the saved 2026-11-07 DataForSEO crawl, the www supplement's saved link records and
instant-page records, the fetch logs and the fetched files under deliverables/fetch/. Makes no network call. Writes metrics.json next to this
file. Each top-level key is a locator used in the batch summary and in the run items' evidence,
written as `T <key>.<subkey>`. metrics.json lists every file read with its SHA-256 under `sources`.
"""
import glob
import hashlib
import html as htmllib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

PJ = Path("Projects/Active/Stevens online presence audit")
D = PJ / "deliverables"
CRAWL = D / "crawl/2026-11-07"
FETCH = D / "fetch"
OUT = D / "checklists/technical-seo-batch-01-data/metrics.json"
EX = 10  # example URLs kept per list

F = {
    "www_home": FETCH / "2026-11-07t104532z-stevens-online-presence-audit-website-01/001-index.html",
    "www_robots": FETCH / "2026-11-08t020000z-stevens-ai-search-website-01/002-robots.raw",
    "www_robots_first": FETCH / "2026-11-07t104532z-stevens-online-presence-audit-website-01/002-robots.raw",
    "www_sitemap": FETCH / "2026-11-07t104532z-stevens-online-presence-audit-website-01/003-sitemap.xml",
    "www_404": FETCH / "2026-11-08t020000z-stevens-ai-search-website-01/001-llms.html",
    "online_home": FETCH / "2026-11-07t113009z-stevens-crawl-plan-website-02/001-index.html",
    "online_robots": FETCH / "2026-11-08t020000z-stevens-ai-search-website-03/002-robots.raw",
    "online_sitemap": FETCH / "2026-11-07t113009z-stevens-crawl-plan-website-02/003-sitemap.xml",
    "admissions_robots": FETCH / "2026-11-08t020000z-stevens-ai-search-website-02/002-robots.raw",
    "admissions_404": FETCH / "2026-11-08t020000z-stevens-ai-search-website-02/001-llms.html",
}
HOSTS = {"www": "https://www.stevens.edu", "online": "https://online.stevens.edu", "admissions": "https://undergradadmissions.stevens.edu"}
SOURCES = []


def read(p, binary=False):
    p = Path(p)
    b = p.read_bytes()
    SOURCES.append({"file": str(p), "sha256": hashlib.sha256(b).hexdigest()})
    return b if binary else b.decode("utf-8", errors="replace")


def num(p):
    return int(Path(p).name.split("-")[0])


def latest(folder, kind):
    """Result files of one kind from the last retrieval in a crawl task folder."""
    files = sorted(glob.glob(str(CRAWL / folder / "*.json")), key=num)
    start = num([f for f in files if "-summary-final" in f][-1])
    keep = {}  # one file per kind and offset: a retried download keeps only its highest-numbered copy
    for f in files:
        if num(f) > start and re.search(r"-%s-\d+\.json$" % kind, Path(f).name):
            keep[Path(f).name.split("-", 1)[1]] = f
    return sorted(keep.values(), key=num)


def items(files):
    out = []
    for f in files:
        d = json.loads(read(f))
        r = (d["tasks"][0].get("result") or [None])[0] or {}
        out += r.get("items") or []
    return out


def norm(u):
    """Compare URLs without a trailing slash, as the sitemap and the crawl spell the root differently."""
    return u[:-1] if u.endswith("/") and urlsplit(u).path not in ("", "/") else u.rstrip("/")


# ---------- robots.txt ----------
def robots(text):
    lines = [l.strip() for l in text.splitlines()]
    groups, cur = [], None
    for l in lines:
        if not l or l.startswith("#"):
            continue
        k, _, v = l.partition(":")
        k, v = k.strip().lower(), v.strip()
        if k == "user-agent":
            if cur is None or cur["rules"]:
                cur = {"user_agents": [], "rules": []}
                groups.append(cur)
            cur["user_agents"].append(v)
        elif k in ("allow", "disallow") and cur is not None:
            cur["rules"].append("%s: %s" % (k.capitalize(), v))
    return {"groups": groups,
            "sitemap_lines": [l.split(":", 1)[1].strip() for l in lines if l.lower().startswith("sitemap:")],
            "crawl_delay_lines": [l for l in lines if l.lower().startswith("crawl-delay")],
            "host_lines": [l for l in lines if l.lower().startswith("host:")],
            "disallows_search": any("search" in r.lower() and r.startswith("Disallow") and r != "Disallow: " for g in groups for r in g["rules"])}


# ---------- sitemaps ----------
def sitemap(text):
    urls = re.findall(r"<url>(.*?)</url>", text, re.S)
    locs = [htmllib.unescape(re.search(r"<loc>\s*(.*?)\s*</loc>", u, re.S).group(1)) for u in urls]
    lastmods = [m.group(1) for u in urls for m in [re.search(r"<lastmod>\s*(.*?)\s*</lastmod>", u)] if m]
    return {"locs": locs,
            "url_count": len(urls),
            "with_priority": sum("<priority>" in u for u in urls),
            "with_changefreq": sum("<changefreq>" in u for u in urls),
            "changefreq_values": dict(Counter(m for u in urls for m in re.findall(r"<changefreq>(.*?)</changefreq>", u))),
            "lastmod_count": len(lastmods),
            "lastmod_distinct_dates": len({l[:10] for l in lastmods}),
            "lastmod_min": min(lastmods) if lastmods else None,
            "lastmod_max": max(lastmods) if lastmods else None,
            "hreflang_alternates": len(re.findall(r"<xhtml:link[^>]*hreflang", text)),
            "news_entries": len(re.findall(r"<news:news>", text)),
            "is_index": "<sitemapindex" in text}


# ---------- raw HTML ----------
def html_facts(text):
    lds = re.findall(r"<script[^>]*application/ld\+json[^>]*>(.*?)</script>", text, re.S)
    blocks = []
    for b in lds:
        try:
            blocks.append(json.loads(b))
        except ValueError:
            blocks.append({"unparsed": b[:200]})
    types = [b.get("@type") for b in blocks if isinstance(b, dict)]
    links = re.findall(r"<a\s[^>]*href=\"([^\"]*)\"", text)
    return {"html_lang": (re.findall(r"<html[^>]*\slang=\"([^\"]+)\"", text) or [None])[0],
            "title": (re.findall(r"<title[^>]*>(.*?)</title>", text, re.S) or [None])[0],
            "h1": [re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<h1[^>]*>(.*?)</h1>", text, re.S)],
            "canonical": re.findall(r"<link[^>]*rel=\"canonical\"[^>]*href=\"([^\"]+)\"", text),
            "hreflang_links": re.findall(r"<link[^>]*hreflang=\"([^\"]+)\"", text),
            "meta_robots": re.findall(r"<meta[^>]*name=\"robots\"[^>]*content=\"([^\"]+)\"", text),
            "jsonld_block_count": len(lds),
            "jsonld_types": types,
            "jsonld": blocks,
            "microdata_itemscope": len(re.findall(r"\bitemscope\b", text)),
            "rdfa_typeof": len(re.findall(r"\btypeof=", text)),
            "nav_elements": re.findall(r"<nav\b[^>]*>", text),
            "aria_current_page": len(re.findall(r"aria-current=\"page\"", text)),
            "breadcrumb_mentions": len(re.findall(r"(?i)breadcrumb", text)),
            "a_href_count": len(links),
            "a_hrefs": links,
            "onclick_count": len(re.findall(r"\bonclick=", text)),
            "http_resource_refs": re.findall(r"(?:src|href)=\"(http://[^\"]+)\"", text),
            "visible_text_start": re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", " ", text)))[:600].strip()}


def main():
    m = {"generated_from": "saved Project files only; no network call", "sources": SOURCES}

    # robots.txt per host
    m["robots"] = {"www": robots(read(F["www_robots"])), "online": robots(read(F["online_robots"])),
                   "admissions": robots(read(F["admissions_robots"]))}
    m["robots"]["www_unchanged_since_2026_11_07"] = read(F["www_robots"], True) == read(F["www_robots_first"], True)

    # sitemaps
    sm = {"www": sitemap(read(F["www_sitemap"])), "online": sitemap(read(F["online_sitemap"]))}

    # raw HTML
    m["home_html"] = {"www": html_facts(read(F["www_home"])), "online": html_facts(read(F["online_home"]))}
    for h in m["home_html"].values():
        h.pop("a_hrefs")

    # crawl pages per host
    crawl = {}
    for host, folder in (("www", "www"), ("online", "online"), ("admissions", "admissions")):
        pages = items(latest(folder, "pages"))
        nonidx = items(latest(folder, "non-indexable"))
        chains = items(latest(folder, "redirect-chains"))
        crawl[host] = {"pages": pages, "nonidx": nonidx, "chains": chains}

    # www 404 page: status from the saved fetch log, links checked against crawl statuses
    status_by_url = {}
    for host in ("www", "online", "admissions"):
        for p in crawl[host]["pages"]:
            status_by_url[norm(p["url"])] = p.get("status_code")
    log = read(D / "llms-www-fetch-log.md")
    row = [l for l in log.splitlines() if l.startswith("| https://www.stevens.edu/llms.txt |")][0]
    raw404 = read(F["www_404"])
    f404 = html_facts(raw404)
    hrefs = f404.pop("a_hrefs")
    main404 = re.search(r"(?s)<main\b.*?</main>", raw404)
    f404["main_text"] = htmllib.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", main404.group(0))).strip()) if main404 else None
    f404["contact_like_links"] = sorted({h for h in hrefs if re.search(r"(?i)contact|directory|request-information", h)})
    f404["phone_numbers"] = sorted(set(re.findall(r"\b\d{3}\.\d{3}\.\d{4}\b", f404["visible_text_start"] + " " + re.sub(r"<[^>]+>", " ", raw404))))
    internal = []
    for h in hrefs:
        u = HOSTS["www"] + h if h.startswith("/") and not h.startswith("//") else h
        if u.startswith(HOSTS["www"]):
            internal.append(u)
    distinct = sorted(set(internal))
    statuses = {u: status_by_url.get(norm(u)) for u in distinct}
    m["www_404_page"] = {
        "requested_url": "https://www.stevens.edu/llms.txt", "fetch_log_row": row,
        "http_status": int(row.split("|")[2].strip()),
        "facts": f404,
        "internal_link_targets": len(distinct),
        "internal_link_status": dict(Counter(str(s) for s in statuses.values())),
        "internal_links_not_200": {u: s for u, s in statuses.items() if s not in (200,)},
        "links_matching": {k: sorted({u for u in distinct if re.search(p, u, re.I)})
                           for k, p in (("contact", r"contact"), ("admissions_or_programs", r"admission|program|academics|degree"),
                                        ("news", r"/news|discover-stevens/news"), ("search", r"/search"))},
    }
    log_a = read(D / "llms-admissions-fetch-log.md")
    m["admissions_404"] = {"fetch_log_row": [l for l in log_a.splitlines() if l.startswith("| https://undergradadmissions.stevens.edu/llms.txt |")][0],
                           "facts": {k: v for k, v in html_facts(read(F["admissions_404"])).items() if k in ("title", "h1", "visible_text_start", "canonical", "meta_robots")}}
    log_ad = read(D / "admissions-fetch-log.md")
    m["admissions_root_and_sitemap_rows"] = [l for l in log_ad.splitlines() if l.startswith("| https://undergradadmissions.stevens.edu/")]

    # per-host crawl facts
    m["crawl"] = {}
    for host in ("www", "online", "admissions"):
        pages = crawl[host]["pages"]
        html = [p for p in pages if p.get("resource_type") == "html"]
        ok = [p for p in html if p.get("status_code") == 200]
        redir = [p for p in pages if p.get("status_code") in (301, 302, 303, 307, 308)]
        home = HOSTS[host] + "/"
        nonidx_urls = {norm(n["url"]): n.get("reason") for n in crawl[host]["nonidx"]}
        c = {"pages": len(pages), "html_200": len(ok),
             "status_codes": dict(Counter(str(p.get("status_code")) for p in pages)),
             "non_https_pages_200": [p["url"] for p in ok if not p["url"].startswith("https://")][:EX],
             "pages_with_https_to_http_links": sum(1 for p in ok if (p.get("checks") or {}).get("https_to_http_links")),
             "titles_missing": sum(1 for p in ok if not ((p.get("meta") or {}).get("title") or "").strip()),
             "meta_refresh_redirect_pages": [p["url"] for p in ok if (p.get("checks") or {}).get("has_meta_refresh_redirect")],
             "redirects": {"count": len(redir), "by_code": dict(Counter(str(p["status_code"]) for p in redir)),
                           "to_home_page": [(p["url"], p.get("location")) for p in redir if norm(p.get("location") or "") in (norm(home), home.rstrip("/"))],
                           "to_other_host": [(p["url"], p.get("location")) for p in redir if urlsplit(p.get("location") or "").netloc not in ("", urlsplit(home).netloc)][:EX],
                           "to_http": [(p["url"], p.get("location")) for p in redir if (p.get("location") or "").startswith("http://")][:EX],
                           "examples_307": [(p["url"], p.get("location")) for p in redir if p["status_code"] == 307][:EX],
                           "examples_302": [(p["url"], p.get("location")) for p in redir if p["status_code"] == 302][:EX],
                           "target_status": dict(Counter(str({norm(q["url"]): q.get("status_code") for q in pages}.get(norm(p.get("location") or ""))) for p in redir)),
                           "targets": [(p["url"], p.get("location"), {norm(q["url"]): q.get("status_code") for q in pages}.get(norm(p.get("location") or ""))) for p in redir][:EX] if host != "www" else None},
             "redirect_chains": {"count": len(crawl[host]["chains"]),
                                 "loops": sum(1 for ch in crawl[host]["chains"] if ch.get("is_redirect_loop")),
                                 "chains": [[(h.get("link_from"), h.get("link_to"), h.get("page_to_status_code")) for h in ch.get("chain") or []] for ch in crawl[host]["chains"]]},
             "pages_404": {"count": sum(1 for p in pages if p.get("status_code") == 404),
                           "by_first_path_segment": dict(Counter(urlsplit(p["url"]).path.strip("/").split("/")[0] for p in pages if p.get("status_code") == 404).most_common(10)),
                           "news_examples": [p["url"] for p in pages if p.get("status_code") == 404 and "/news/" in p["url"]][:EX],
                           "in_sitemap": sum(1 for p in pages if p.get("status_code") == 404 and (p.get("checks") or {}).get("from_sitemap"))},
             "non_indexable": {"count": len(nonidx_urls), "reasons": dict(Counter(nonidx_urls.values()))}}
        # canonicals
        can = Counter(); can_ex = defaultdict(list)
        for p in ok:
            cu = (p.get("meta") or {}).get("canonical")
            k = "missing" if not cu else ("self" if norm(cu) == norm(p["url"]) else ("relative" if not cu.startswith("http") else "other_url"))
            can[k] += 1
            if len(can_ex[k]) < EX and k != "self":
                can_ex[k].append((p["url"], cu))
        c["canonical"] = {"counts": dict(can), "examples": dict(can_ex)}
        news = [p for p in ok if urlsplit(p["url"]).path.startswith("/news/") and "?" not in p["url"]]
        c["news_articles"] = {"count": len(news),
                              "self_canonical": sum(1 for p in news if norm((p.get("meta") or {}).get("canonical") or "") == norm(p["url"]))}
        q = [p for p in ok if "?" in p["url"]]
        c["query_string_pages"] = [(p["url"], (p.get("meta") or {}).get("canonical")) for p in q]
        c["utm_pages"] = [(p["url"], (p.get("meta") or {}).get("canonical"),
                           norm((p.get("meta") or {}).get("canonical") or "") == norm(p["url"].split("?")[0])) for p in q if "utm_" in p["url"]]
        c["thank_you_pages"] = [(p["url"], (p.get("meta") or {}).get("canonical"), nonidx_urls.get(norm(p["url"])), (p.get("meta") or {}).get("follow"))
                                for p in ok if re.search(r"thank-you|thankyou|confirmation", p["url"], re.I)]
        # sitemap URLs against the crawl
        if host in sm:
            s = sm[host]
            byurl = {norm(p["url"]): p for p in pages}
            reached = [byurl.get(norm(u)) for u in s["locs"]]
            got = [p for p in reached if p]
            c["sitemap"] = {k: v for k, v in s.items() if k != "locs"}
            c["sitemap"].update({
                "urls_reached_by_crawl": len(got),
                "status_of_reached": dict(Counter(str(p.get("status_code")) for p in got)),
                "reached_non_indexable": [(p["url"], nonidx_urls.get(norm(p["url"]))) for p in got if norm(p["url"]) in nonidx_urls][:EX],
                "reached_non_indexable_count": sum(1 for p in got if norm(p["url"]) in nonidx_urls),
                "reached_canonical_not_self": [(p["url"], (p.get("meta") or {}).get("canonical")) for p in got if p.get("status_code") == 200
                                               and norm((p.get("meta") or {}).get("canonical") or "") != norm(p["url"])][:EX],
                "reached_canonical_not_self_count": sum(1 for p in got if p.get("status_code") == 200
                                                        and norm((p.get("meta") or {}).get("canonical") or "") != norm(p["url"])),
                "not_reached": [u for u, p in zip(s["locs"], reached) if not p][:EX],
                "not_reached_count": sum(1 for p in reached if not p)})
        if host == "www":
            arch = [p for p in pages if norm(p["url"]) in (norm(HOSTS["www"] + "/discover-stevens/news"), norm(HOSTS["www"] + "/news"))]
            c["news_archive_pages"] = [(p["url"], p.get("status_code"), (p.get("meta") or {}).get("internal_links_count")) for p in arch]
        m["crawl"][host] = c

    # www sitemap URLs the crawl's page records do not include: look them up in the crawl's non-indexable list
    # and in the www supplement's saved instant-page records
    nonidx_www = {norm(n["url"]): n.get("reason") for n in crawl["www"]["nonidx"]}
    sup = {}
    for f in sorted(glob.glob(str(CRAWL / "www-supplement/**/*-instant.json"), recursive=True)):
        d = json.loads(read(f))
        for tk in d.get("tasks") or []:
            for r in tk.get("result") or []:
                for it in r.get("items") or []:
                    sup[norm(it["url"])] = (str(Path(f)), it)
    m["www_sitemap_urls_not_in_page_records"] = [
        {"url": u, "non_indexable_reason": nonidx_www.get(norm(u)),
         "supplement_file": (sup.get(norm(u)) or (None, {}))[0],
         "supplement_status_code": (sup.get(norm(u)) or (None, {}))[1].get("status_code"),
         "supplement_canonical": ((sup.get(norm(u)) or (None, {}))[1].get("meta") or {}).get("canonical")}
        for u in m["crawl"]["www"]["sitemap"]["not_reached"]]

    # internal links saved by the www supplement retrieval: query parameters and pagination
    params, ex, n, err, path_pag = Counter(), {}, 0, [], 0
    cat_paths, arch_out = Counter(), Counter()
    ARCH = norm(HOSTS["www"] + "/discover-stevens/news")
    for f in sorted(glob.glob(str(CRAWL / "www-supplement/retrieval/*-links-*.json")), key=num):
        d = json.loads(read(f))
        if "tasks" not in d:
            err.append(str(f))
            continue
        for it in (d["tasks"][0].get("result") or [{}])[0].get("items") or []:
            n += 1
            if re.search(r"/page/\d+/?$", urlsplit(it.get("link_to") or "").path):
                path_pag += 1
            qs = urlsplit(it.get("link_to") or "").query
            if "category=" in qs:
                cat_paths[urlsplit(it.get("link_to") or "").path] += 1
            if norm(it.get("link_from") or "") == ARCH:
                to = urlsplit(it.get("link_to") or "")
                arch_out["total"] += 1
                arch_out["to_news_article_paths"] += to.path.startswith("/news/")
                arch_out["with_query"] += bool(to.query)
            for k, _ in parse_qsl(qs, keep_blank_values=True):
                params[k] += 1
                ex.setdefault(k, [it.get("link_from"), it.get("link_to")])
    m["www_internal_links"] = {"records": n, "files_without_result": err,
                               "query_parameters": dict(params.most_common()),
                               "query_parameter_examples": ex,
                               "pagination_parameter_links": sum(v for k, v in params.items() if re.fullmatch(r"p|page|pg|offset|start", k, re.I)),
                               "path_pagination_links": path_pag,
                               "category_link_paths": dict(cat_paths.most_common()),
                               "news_archive_outgoing_links": dict(arch_out)}

    # content language and main-text coverage as parsed by DataForSEO, per host
    lang, cover = {}, {}
    for host, folder in (("www", "www"), ("online", "online"), ("admissions", "admissions")):
        cnt, with_main = Counter(), set()
        for f in latest(folder, "content"):
            d = json.loads(read(f))
            url = norm(((d["tasks"][0].get("data") or {}).get("url")) or "")
            for r in d["tasks"][0].get("result") or []:
                for it in r.get("items") or []:
                    blocks = (it.get("page_content") or {}).get("main_topic") or []
                    if blocks:
                        with_main.add(url)
                    for b in blocks:
                        cnt[str(b.get("language"))] += 1
        lang[host] = dict(cnt)
        ok_urls = [norm(p["url"]) for p in crawl[host]["pages"] if p.get("resource_type") == "html" and p.get("status_code") == 200]
        missing = [u for u in ok_urls if u not in with_main]
        cover[host] = {"html_200": len(ok_urls), "with_main_text": len(ok_urls) - len(missing),
                       "without_main_text": len(missing), "without_main_text_examples": missing[:EX]}
    m["content_language_main_topic_blocks"] = lang
    m["main_text_coverage"] = cover

    # domain name
    m["domain"] = {"registered_domain": "stevens.edu", "has_hyphen": "-" in "stevens", "has_digit": bool(re.search(r"\d", "stevens"))}

    OUT.write_text(json.dumps(m, indent=1, ensure_ascii=False, default=str) + "\n")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
