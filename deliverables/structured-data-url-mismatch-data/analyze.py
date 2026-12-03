"""Compute the evidence for the structured data address mismatch review from saved Project files only.

Run from the vault root:
    python3 -I "Projects/Active/Stevens online presence audit/deliverables/structured-data-url-mismatch-data/analyze.py"

Makes no network call. Writes metrics.json next to this file. Each top-level key is a locator used in the
summary, written as `S <key>.<subkey>`. `sources` gives the SHA-256 of each named file and, for folders read in
bulk, a file count and one digest over all their files.

Terms:
- canonical: the address in the page's <link rel="canonical">, or the canonical the crawler recorded.
- WebPage address: the url property of the WebPage object in the page's JSON-LD.
- template address: a www.stevens.edu path that starts with /page-, such as /page-minisite-landing/visit-stevens.
- observed twin: a template address that answered 200 in a saved crawl record and whose recorded canonical names a
  different, non-template www address.

Reach groups:
- confirmed: pages with saved source whose WebPage address differs from their canonical.
- predicted_observed_twin: public addresses named as the canonical of an observed twin, other than confirmed pages.
- predicted_address_type: crawled pages at a public address outside the five dedicated path groups below and outside
  the template addresses. This is the widest prediction, and it is not a ceiling: the no-data groups sit outside it.
  It contains the confirmed pages and the observed-twin predictions. A path alone does not show which route a page uses.
- no_data: path groups with no saved source (events, indicator), all template addresses, addresses with a query
  string, and pages the crawl did not reach because it stopped at its 6,000-page cap.
- group_reconciliation adds every crawled page to exactly one path group.

Route data: each saved www page embeds a __NEXT_DATA__ block. Its page field gives the web application's route, such
as /page-minisite-landing/[slug], and its query.slug field gives the name. route_join is the route with the slug put in.

Known limits:
- Source is saved for 19 distinct www pages with a canonical, chosen for other purposes, not sampled at random. The address-type rule
  was drawn from those same pages, so its agreement with them is not an independent test.
- Crawl records hold the canonical but not the JSON-LD, so no crawl record can confirm a mismatch.
"""
import glob
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

PJ = Path("Projects/Active/Stevens online presence audit")
D = PJ / "deliverables"
CRAWL = D / "crawl/2026-11-07"
OUT = D / "structured-data-url-mismatch-data/metrics.json"
CAP = D / "fetch/2026-11-08t235917z-stevens-capture-chosen-pages-website-01"
FIRST = D / "fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01"
ERROR_PAGE = [D / "fetch/2026-11-08t020000z-stevens-ai-search-website-01/001-llms.html"] + [D / f"mcp-readiness/raw/discovery/www-{n}.body" for n in range(1, 6)]
ONLINE_OFFER = D / "agent-readiness/raw/markdown/07-accept-markdown.body"
RUN_SUMMARY = CRAWL / "run-summary.md"
SUPPLEMENT_SUMMARY = CRAWL / "www-supplement/run-summary.md"
SITEMAP = FIRST / "003-sitemap.xml"
WWW = "https://www.stevens.edu"
DEDICATED = ("program", "news", "profile", "events", "indicator")
EX = 8
SOURCES = {}


def digest(b):
    return hashlib.sha256(b).hexdigest()


def read_named(p):
    b = Path(p).read_bytes()
    SOURCES[str(p)] = digest(b)
    return b


def bulk(pattern):
    files = sorted(glob.glob(str(CRAWL / pattern), recursive=True))
    h = hashlib.sha256()
    for f in files:
        b = Path(f).read_bytes()
        h.update(f.encode("utf-8") + b"\0" + digest(b).encode("ascii") + b"\n")
        yield f, json.loads(b)
    SOURCES[f"{CRAWL}/{pattern}"] = {"files": len(files), "sha256_of_sorted_path_and_hash": h.hexdigest()}


def path(u):
    return urlsplit(u).path


def same(a, b):
    return (a or "").rstrip("/") == (b or "").rstrip("/")


def is_www(u):
    return urlsplit(u or "").netloc == "www.stevens.edu"


def is_template(u):
    return is_www(u) and path(u).startswith("/page-")


def route_data(t):
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', t, re.S)
    if not m:
        return {"next_route": None, "next_slug": None, "page_data_slug": None, "route_join": None}
    d = json.loads(m.group(1))
    route = d.get("page")
    slug = (d.get("query") or {}).get("slug")
    page_data = ((d.get("props") or {}).get("pageProps") or {}).get("pageData") or {}
    cms_slug = page_data.get("slug") if isinstance(page_data, dict) else None
    return {"next_route": route, "next_slug": slug, "page_data_slug": cms_slug, "route_join": route.replace("[slug]", slug) if route and slug else route}


def error_page():
    copies = []
    for f in ERROR_PAGE:
        t = read_named(f).decode("utf-8", "replace")
        web = re.search(r'"@type":"WebPage","url":"([^"]+)"', t)
        canonical = re.search(r'<link[^>]+rel="canonical"[^>]*href="([^"]+)"', t)
        og = re.search(r'property="og:url"[^>]*content="([^"]+)"', t)
        copies.append({"file": str(f.relative_to(D)), "webpage_address": web.group(1) if web else None, "canonical": canonical.group(1) if canonical else None, "og_url": og.group(1) if og else None, "sha256": digest(Path(f).read_bytes())})
    first = read_named(ERROR_PAGE[0]).decode("utf-8", "replace")
    return {"copies": copies, "route": route_data(first)}


def source_pages():
    files = sorted(CAP.glob("*.html")) + [FIRST / "001-index.html"]
    rows = []
    for f in files:
        t = read_named(f).decode("utf-8", "replace")
        route = route_data(t)
        canonical = re.search(r'<link[^>]+rel="canonical"[^>]*href="([^"]+)"', t)
        og = re.search(r'property="og:url"[^>]*content="([^"]+)"', t)
        webpage, types = None, []
        for block in re.findall(r"<script[^>]+application/ld\+json[^>]*>(.*?)</script>", t, re.S):
            data = json.loads(block)
            for o in data if isinstance(data, list) else [data]:
                types.append(o.get("@type"))
                if o.get("@type") == "WebPage":
                    webpage = o.get("url")
        rows.append({
            "file": str(f.relative_to(D)),
            "canonical": canonical.group(1) if canonical else None,
            "og_url": og.group(1) if og else None,
            "webpage_address": webpage,
            "json_ld_types": types,
            "webpage_matches_canonical": same(webpage, canonical.group(1)) if canonical and webpage else None,
            "og_url_matches_canonical": same(og.group(1), canonical.group(1)) if canonical and og else None,
            **route,
            "route_join_equals_webpage_address": same(WWW + route["route_join"], webpage) if route["route_join"] and webpage else None,
        })
    return rows


def load_main():
    pages, every_record = {}, {}
    for f, d in bulk("www/*-pages-*.json"):
        for t in d.get("tasks") or []:
            for r in t.get("result") or []:
                for it in r.get("items") or []:
                    every_record[it["url"]] = it.get("status_code")
                    if it.get("resource_type") == "html" and it.get("status_code") == 200:
                        pages[it["url"]] = {
                            "canonical": (it.get("meta") or {}).get("canonical"),
                            "micromarkup": (it.get("checks") or {}).get("has_micromarkup"),
                            "file": str(Path(f).relative_to(D)),
                        }
    return pages, every_record


def load_online():
    flags = []
    for _, d in bulk("online/*-pages-*.json"):
        for t in d.get("tasks") or []:
            for r in t.get("result") or []:
                for it in r.get("items") or []:
                    if it.get("resource_type") == "html" and it.get("status_code") == 200:
                        flags.append(bool((it.get("checks") or {}).get("has_micromarkup")))
    return flags


def load_supplement():
    rows = []
    for f, d in bulk("www-supplement/**/*instant.json"):
        for t in d.get("tasks") or []:
            requested = (t.get("data") or {}).get("url")
            for r in t.get("result") or []:
                for it in r.get("items") or []:
                    rows.append({
                        "requested": requested,
                        "url": it.get("url"),
                        "status": it.get("status_code"),
                        "canonical": (it.get("meta") or {}).get("canonical"),
                        "micromarkup": (it.get("checks") or {}).get("has_micromarkup"),
                        "file": str(Path(f).relative_to(D)),
                    })
    return rows


def load_links():
    """Count anchors whose target is a template address, by target, and whether a page links to its own template."""
    to_template, by_pair = Counter(), set()
    to_index = 0
    n = 0
    for _, d in bulk("www-supplement/retrieval/*links*.json"):
        for t in d.get("tasks") or []:
            for r in t.get("result") or []:
                for it in r.get("items") or []:
                    n += 1
                    target = it.get("link_to") or ""
                    to_index += target.split("?")[0].split("#")[0] == WWW + "/index"
                    if is_template(target):
                        target = target.split("?")[0].split("#")[0]
                        to_template[target] += 1
                        by_pair.add((it.get("link_from"), target))
    return n, to_template, by_pair, to_index


def crawl_summary(main):
    def group(u):
        p = path(u)
        first = p.split("/")[1] if p != "/" else "(root)"
        if "?" in u:
            return "query_string"
        if first.startswith("page-"):
            return "template_address"
        return first if first in DEDICATED else "other_public_address"

    groups = Counter(group(u) for u in main)
    canon = Counter("none" if not v["canonical"] else "self" if same(v["canonical"], u) else "elsewhere" for u, v in main.items())
    tpl = {u: v for u, v in main.items() if is_template(u)}
    return {
        "html_pages_answering_200": len(main),
        "canonical_state": dict(canon),
        "pages_by_path_group": dict(groups.most_common()),
        "template_addresses": {
            "pages": len(tpl),
            "own_canonical": sum(1 for u, v in tpl.items() if v["canonical"] and same(v["canonical"], u)),
            "canonical_elsewhere": sum(1 for u, v in tpl.items() if v["canonical"] and not same(v["canonical"], u)),
            "no_canonical": sum(1 for v in tpl.values() if not v["canonical"]),
            "by_template": dict(Counter(path(u).split("/")[1] for u in tpl).most_common()),
        },
    }, group


def main():
    rows = source_pages()
    mismatched = [r for r in rows if r["webpage_matches_canonical"] is False]
    matched = [r for r in rows if r["webpage_matches_canonical"] is True]
    capture = [r for r in rows if r["file"].startswith("fetch/2026-11-08")]
    known_t = {r["webpage_address"]: r["canonical"] for r in mismatched if is_template(r["webpage_address"])}

    main_pages, every_record = load_main()
    supplement = load_supplement()
    n_links, to_template, link_pairs, links_to_index = load_links()
    crawl, group = crawl_summary(main_pages)
    sitemap = re.findall(r"<loc>(.*?)</loc>", read_named(SITEMAP).decode("utf-8", "replace"))

    twins = {}
    for u, v in main_pages.items():
        if is_template(u) and v["canonical"] and not same(v["canonical"], u) and is_www(v["canonical"]) and not is_template(v["canonical"]):
            twins.setdefault(v["canonical"].rstrip("/"), []).append({"template": u, "seen_in": "main crawl", "file": v["file"]})
    for r in supplement:
        u = r["url"]
        if u and is_template(u) and r["status"] == 200 and r["canonical"] and not same(r["canonical"], u) and is_www(r["canonical"]) and not is_template(r["canonical"]):
            twins.setdefault(r["canonical"].rstrip("/"), []).append({"template": u, "seen_in": "www supplement", "file": r["file"]})

    confirmed_public = {r["canonical"].rstrip("/") for r in mismatched}
    predicted_twin = sorted(p for p in twins if p not in confirmed_public)

    supplement_by_url = {r["url"]: r for r in supplement if r["url"]}
    known = []
    for t, p in sorted(known_t.items()):
        s = supplement_by_url.get(t)
        known.append({
            "template": t,
            "canonical": p,
            "in_main_crawl": t in every_record,
            "in_www_supplement": bool(s),
            "supplement_status": s["status"] if s else None,
            "supplement_canonical": s["canonical"] if s else None,
            "anchors_pointing_to_it": to_template.get(t, 0),
            "in_sitemap": t in sitemap,
            "canonical_in_sitemap": p in sitemap or p + "/" in sitemap,
            "canonical_answered_200_in_main_crawl": p in main_pages or p + "/" in main_pages,
        })

    # the address-type rule, tested on the pages with saved source
    predicted_type = sorted(u for u in main_pages if group(u) == "other_public_address")

    test = Counter()
    for r in rows:
        if r["webpage_matches_canonical"] is None:
            continue
        predicted = group(r["canonical"]) == "other_public_address"
        test["agree" if predicted == (not r["webpage_matches_canonical"]) else "disagree"] += 1

    status_counts = Counter(r["status"] for r in supplement)
    online = load_online()
    error = error_page()
    capture_rows = [r for r in rows if r["file"].startswith("fetch/2026-11-08")]
    home = next(r for r in rows if r["canonical"].rstrip("/") == WWW)
    read_named(SUPPLEMENT_SUMMARY)
    cap_row = re.search(r"^\| www\.stevens\.edu \|.*$", read_named(RUN_SUMMARY).decode("utf-8"), re.M)
    ended = re.search(r"ending at (\S+?)\.", SUPPLEMENT_SUMMARY.read_text(encoding="utf-8"))
    redirected = [r for r in supplement if r["requested"] and r["url"] and not same(r["requested"], r["url"]) and r["status"] == 200]
    redirected_to_twin = [r for r in redirected if is_template(r["url"]) and r["canonical"] and not same(r["canonical"], r["url"])]
    twin_targets = {x["template"] for v in twins.values() for x in v}

    m = {
        "generated_from": "saved Project files only; see the module docstring of analyze.py",
        "source_pages": rows,
        "source_summary": {
            "distinct_www_pages_with_a_canonical": len(rows),
            "capture_chosen_pages": len(capture),
            "capture_mismatched": sum(1 for r in capture if r["webpage_matches_canonical"] is False),
            "capture_matched": sum(1 for r in capture if r["webpage_matches_canonical"] is True),
            "confirmed_mismatched_in_total": len(mismatched),
            "matched_in_total": len(matched),
            "og_url_matches_canonical_on": sum(1 for r in rows if r["og_url_matches_canonical"]),
            "mismatched_webpage_addresses_that_are_template_addresses": sum(1 for r in mismatched if is_template(r["webpage_address"])),
            "mismatched_webpage_addresses_other": [r["webpage_address"] for r in mismatched if not is_template(r["webpage_address"])],
            "matched_pages": [r["canonical"] for r in matched],
        },
        "known_template_addresses": known,
        "known_template_summary": {
            "pages": len(known),
            "in_main_crawl": sum(1 for k in known if k["in_main_crawl"]),
            "in_www_supplement": sum(1 for k in known if k["in_www_supplement"]),
            "with_at_least_one_saved_anchor": sum(1 for k in known if k["anchors_pointing_to_it"]),
            "in_sitemap": sum(1 for k in known if k["in_sitemap"]),
            "canonical_in_sitemap": sum(1 for k in known if k["canonical_in_sitemap"]),
            "canonical_answered_200_in_main_crawl": sum(1 for k in known if k["canonical_answered_200_in_main_crawl"]),
        },
        "crawl": crawl,
        "observed_twins": {
            "public_addresses_with_an_observed_twin": len(twins),
            "of_which_confirmed_pages": len(set(twins) & confirmed_public),
            "from_main_crawl": len({p for p, v in twins.items() if any(x["seen_in"] == "main crawl" for x in v)}),
            "from_www_supplement": len({p for p, v in twins.items() if any(x["seen_in"] == "www supplement" for x in v)}),
            "examples": [{"public": p, **twins[p][0]} for p in sorted(twins)[:EX]],
        },
        "reach": {
            "confirmed": len(mismatched),
            "predicted_observed_twin": len(predicted_twin),
            "predicted_address_type_widest": len(predicted_type),
            "confirmed_inside_the_address_type_group": sum(1 for p in confirmed_public if p in predicted_type or p + "/" in predicted_type),
            "observed_twin_addresses_inside_the_address_type_group": sum(1 for p in predicted_twin if p in predicted_type or p + "/" in predicted_type),
            "no_data_path_groups": {k: crawl["pages_by_path_group"].get(k, 0) for k in ("events", "indicator")},
            "no_data_template_addresses": crawl["template_addresses"]["pages"],
            "no_data_query_string_addresses": crawl["pages_by_path_group"].get("query_string", 0),
            "no_mismatch_seen_on_samples": {k: crawl["pages_by_path_group"].get(k, 0) for k in ("program", "news", "profile")},
            "address_type_rule_on_pages_with_source": dict(test),
            "observed_twin_rule_on_pages_with_source": {
                "confirmed_pages_with_an_observed_twin": sum(1 for p in confirmed_public if p in twins),
                "whose_webpage_address_is_that_twin": sum(
                    1 for r in mismatched if r["canonical"].rstrip("/") in twins and r["webpage_address"] in {x["template"] for x in twins[r["canonical"].rstrip("/")]}
                ),
            },
        },
        "home_page_index_address": {
            "address": WWW + "/index",
            "in_main_crawl_records": WWW + "/index" in every_record,
            "main_crawl_status": every_record.get(WWW + "/index"),
            "in_www_supplement": WWW + "/index" in supplement_by_url,
            "in_sitemap": WWW + "/index" in sitemap,
            "anchors_pointing_to_it": links_to_index,
        },
        "links": {
            "anchors_read": n_links,
            "anchors_to_a_template_address": sum(to_template.values()),
            "distinct_template_addresses_linked": len(to_template),
            "anchors_to_an_observed_twin": sum(n for t, n in to_template.items() if t in twin_targets),
            "observed_twins_linked": len(set(to_template) & twin_targets),
            "public_pages_linking_to_their_own_twin": len({
                p for p, v in twins.items() for x in v if (p, x["template"]) in link_pairs or (p + "/", x["template"]) in link_pairs
            }),
        },
        "sitemap": {
            "addresses": len(sitemap),
            "template_addresses": sum(1 for x in sitemap if is_template(x)),
            "observed_twins_in_sitemap": len(twin_targets & set(sitemap)),
        },
        "redirects": {
            "supplement_requests_redirected_to_a_200_page": len(redirected),
            "landing_on_an_observed_twin": len(redirected_to_twin),
            "examples": [{"requested": r["requested"], "landed": r["url"], "canonical": r["canonical"], "file": r["file"]} for r in redirected_to_twin[:EX]],
        },
        "group_reconciliation": {
            "groups": crawl["pages_by_path_group"],
            "sum": sum(crawl["pages_by_path_group"].values()),
            "html_pages_answering_200": crawl["html_pages_answering_200"],
            "crawl_cap_row": cap_row.group(0) if cap_row else None,
        },
        "route_data": {
            "capture_pages_where_route_join_equals_webpage_address": sum(1 for r in capture_rows if r["route_join_equals_webpage_address"]),
            "capture_pages": len(capture_rows),
            "routes_on_mismatched_capture_pages": dict(Counter(r["next_route"] for r in capture_rows if r["webpage_matches_canonical"] is False).most_common()),
            "routes_on_matched_capture_pages": dict(Counter(r["next_route"] for r in capture_rows if r["webpage_matches_canonical"] is True).most_common()),
            "capture_pages_where_slug_is_not_the_end_of_the_canonical": [r["canonical"] for r in capture_rows if r["next_slug"] and not r["canonical"].rstrip("/").endswith("/" + r["next_slug"])],
            "home_page": {
                "route": home["next_route"],
                "page_data_slug": home["page_data_slug"],
                "webpage_address": home["webpage_address"],
                "loads_a_page_code_file_named_index": bool(re.search(r"chunks/pages/index-", (D / home["file"]).read_text(encoding="utf-8", errors="replace"))),
            },
            "error_page": {"route": error["route"]["next_route"], "webpage_address": error["copies"][0]["webpage_address"]},
        },
        "error_page": error,
        "supplement_records": {
            "records": len(supplement),
            "by_status": {str(k): v for k, v in status_counts.most_common()},
            "distinct_addresses_answering_200": len({r["url"] for r in supplement if r["status"] == 200 and r["url"]}),
            "of_which_www_addresses": len({r["url"] for r in supplement if r["status"] == 200 and is_www(r["url"])}),
            "ended": ended.group(1) if ended else None,
        },
        "micromarkup_check": {
            "main_crawl_pages_flagged": sum(1 for v in main_pages.values() if v["micromarkup"]),
            "main_crawl_pages": len(main_pages),
            "supplement_records_flagged": sum(1 for r in supplement if r["micromarkup"]),
            "supplement_records": len(supplement),
            "pages_with_saved_source_and_json_ld": sum(1 for r in rows if r["json_ld_types"]),
            "online_crawl_pages": len(online),
            "online_crawl_pages_flagged": sum(1 for v in online if v),
            "online_mscs_json_ld_blocks_in_served_html": len(re.findall("application/ld\\+json", read_named(ONLINE_OFFER).decode("utf-8", "replace"))),
        },
    }
    m["sources"] = SOURCES
    OUT.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in m.items() if k not in ("sources", "source_pages", "known_template_addresses")}, indent=1, ensure_ascii=False)[:9000])
    print(json.dumps(known, ensure_ascii=False)[:2600])


if __name__ == "__main__":
    main()
