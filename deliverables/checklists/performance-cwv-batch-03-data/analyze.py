"""Compute the Performance & CWV checklist batch 03 evidence from saved Project files only.

Run from the vault root:
    python3 -I "Projects/Active/Stevens online presence audit/deliverables/checklists/performance-cwv-batch-03-data/analyze.py"

Reads the 22 keyed PageSpeed Insights v5 responses saved on 2026-11-08 under
deliverables/agent-readiness/raw/psi-key/ (11 approved URLs, mobile and desktop) and their rows in
deliverables/agent-readiness/run-log.json, and the saved www and online home page source of 2026-11-07
under deliverables/fetch/ (platform markers and image preload links). Makes no network call. Writes metrics.json next to this
file. Each top-level key is a locator used in the batch summary and in the run items' evidence,
written as `Q <key>.<subkey>`. metrics.json lists every file read with its SHA-256 under `sources`.

Three kinds of figure are kept apart:
- lab: Lighthouse 13.6.0 run by PageSpeed Insights on one load, in `runs.<n>-<strategy>.lab`;
- URL field data: Chrome UX Report data for that URL (`loadingExperience`), present only when
  PageSpeed did not fall back to the origin (`url_field_data_present`);
- origin field data: Chrome UX Report data for the whole host (`originLoadingExperience`), in
  `origin_field`.
Field figures are 75th percentiles over the previous 28 days, as PageSpeed reports them.

Template labels in TEMPLATE are this batch's mapping of checklist templates to the approved URLs;
the summary states that mapping as an inference.
"""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

PJ = Path("Projects/Active/Stevens online presence audit")
D = PJ / "deliverables"
AR = D / "agent-readiness"
OUT = D / "checklists/performance-cwv-batch-03-data/metrics.json"
SOURCES = []
TEMPLATE = {1: "home", 2: "home", 3: "inquiry", 4: "listing", 5: "offer", 6: "listing", 7: "offer",
            8: "inquiry", 9: "inquiry", 10: "inquiry", 11: "inquiry"}
PLAYER = re.compile(r"youtube\.com/(?:embed|s/player|iframe_api)|youtube-nocookie\.com|ytimg\.com/.*\.js|player\.vimeo\.com|vimeocdn\.com/.*\.js", re.I)


def read(p):
    b = Path(p).read_bytes()
    SOURCES.append({"file": str(p), "sha256": hashlib.sha256(b).hexdigest()})
    return b.decode("utf-8", errors="replace")


def audit(a, k):
    return a.get(k) or {}


def items(a, k):
    return ((audit(a, k).get("details") or {}).get("items")) or []


def field(le):
    """p75 as PageSpeed reports it, plus `value` in normal units: PageSpeed reports CLS multiplied by 100."""
    return {m: {"p75": v.get("percentile"), "category": v.get("category"),
                "value": (v.get("percentile") / 100 if m == "CUMULATIVE_LAYOUT_SHIFT_SCORE" and v.get("percentile") is not None else v.get("percentile"))}
            for m, v in sorted((le.get("metrics") or {}).items())}


def main():
    log = json.loads(read(AR / "run-log.json"))
    rows = [r for r in log if r.get("call_id", "").startswith("psikey-")]
    m = {"generated_from": str(AR), "sources": SOURCES, "runs": {}, "origin_field": {}}
    for r in rows:
        n = int(r["call_id"].split("-")[1])
        strat = r["request"]["strategy"]
        f = AR / r["file"]
        raw = read(f)
        d = json.loads(raw)
        lr = d["lighthouseResult"]
        a = lr["audits"]
        le = d.get("loadingExperience") or {}
        ole = d.get("originLoadingExperience") or {}
        url_field = bool(le.get("metrics")) and not le.get("origin_fallback")
        host = urlsplit(r["request"]["url"]).netloc
        if ole.get("metrics"):
            m["origin_field"].setdefault(host, {})[strat] = {"id": ole.get("id"), "overall": ole.get("overall_category"), "metrics": field(ole)}

        disc = items(a, "lcp-discovery-insight")
        check = next((x.get("items") for x in disc if x.get("type") == "checklist"), None)
        node = next((x for x in disc if x.get("snippet")), None) or next((x for x in items(a, "lcp-breakdown-insight") if x.get("type") == "node"), None) or {}
        snippet = node.get("snippet") or ""
        src_m = re.search(r'\bsrc="([^"…]+)', snippet)

        net = items(a, "network-requests")
        imgs = [x for x in net if x.get("resourceType") == "Image"]
        fonts = [x for x in net if x.get("resourceType") == "Font"]
        rb = items(a, "render-blocking-insight")
        cache = items(a, "cache-insight")
        own = lambda u: urlsplit(u).netloc.endswith("stevens.edu")
        idl = items(a, "image-delivery-insight")
        reasons = Counter()
        for x in idl:
            for s in ((x.get("subItems") or {}).get("items") or []):
                txt = s.get("reason") or ""
                reasons["modern format" if "modern image format" in txt else "compression" if "compression factor" in txt else
                        "larger than displayed" if "larger than it needs" in txt else "animated content" if "animated" in txt.lower() else "other"] += 1

        m["runs"]["%02d-%s" % (n, strat)] = {
            "url": r["request"]["url"], "final_url": lr.get("finalDisplayedUrl"), "template": TEMPLATE[n],
            "file": str(f), "log_sha256": r["sha256"], "matches_log_sha256": SOURCES[-1]["sha256"] == r["sha256"], "fetch_time": lr.get("fetchTime"),
            "lighthouse_version": lr.get("lighthouseVersion"),
            "lab": {"performance_score": (lr["categories"].get("performance") or {}).get("score"),
                    "lcp_ms": round(audit(a, "largest-contentful-paint").get("numericValue") or 0),
                    "cls": round(audit(a, "cumulative-layout-shift").get("numericValue") or 0, 3),
                    "tbt_ms": round(audit(a, "total-blocking-time").get("numericValue") or 0),
                    "fcp_ms": round(audit(a, "first-contentful-paint").get("numericValue") or 0),
                    "server_response_ms": audit(a, "server-response-time").get("numericValue"),
                    "document_latency_checklist": {k: v.get("value") for k, v in ((audit(a, "document-latency-insight").get("details") or {}).get("items") or {}).items()},
                    "redirect_items": len(items(a, "redirects"))},
            "url_field_data_present": url_field,
            "url_field": field(le) if url_field else None,
            "lcp": {"element_snippet": snippet[:300],
                    "is_img": snippet.startswith("<img") or check is not None,  # Lighthouse gives the discovery checklist only for an image LCP
                    "img_src_prefix": src_m.group(1) if src_m else None,
                    # Lighthouse's discovery checklist decides where present; the element snippet otherwise
                    "has_loading_lazy": ((check or {}).get("eagerlyLoaded") or {}).get("value") is False if check else 'loading="lazy"' in snippet,
                    "has_fetchpriority_high": bool(((check or {}).get("priorityHinted") or {}).get("value")) if check else 'fetchpriority="high"' in snippet,
                    "discovery_checklist": {k: v.get("value") for k, v in (check or {}).items()} if check else None,
                    "breakdown_ms": {x.get("subpart"): round(x.get("duration") or 0) for t in items(a, "lcp-breakdown-insight") if t.get("type") == "table" for x in t.get("items") or []}},
            "image_delivery": {"est_savings_bytes": audit(a, "image-delivery-insight").get("numericValue"), "images_listed": len(idl), "reasons": dict(reasons)},
            "unsized_images": {"count": len(items(a, "unsized-images")), "examples": [x.get("url") for x in items(a, "unsized-images")][:5]},
            "layout_shift_items": len(items(a, "layout-shifts")),
            "render_blocking": {"est_savings_ms": audit(a, "render-blocking-insight").get("numericValue"),
                                "stylesheets": sum(1 for x in rb if re.search(r"\.css(\?|$)", x.get("url") or "")),
                                "scripts": sum(1 for x in rb if re.search(r"\.js(\?|$)", x.get("url") or "")),
                                "other": sum(1 for x in rb if not re.search(r"\.(css|js)(\?|$)", x.get("url") or "")),
                                "script_urls": [x.get("url") for x in rb if re.search(r"\.js(\?|$)", x.get("url") or "")]},
            "cache": {"listed": len(cache), "listed_first_party": sum(1 for x in cache if own(x.get("url") or "")),
                      "listed_first_party_query_versioned": [[x.get("url"), x.get("cacheLifetimeMs")] for x in cache if own(x.get("url") or "") and re.search(r"[?&]v=", x.get("url") or "")][:5],
                      "listed_first_party_query_versioned_count": sum(1 for x in cache if own(x.get("url") or "") and re.search(r"[?&]v=", x.get("url") or "")),
                      "first_party_examples": [[x.get("url"), x.get("cacheLifetimeMs")] for x in cache if own(x.get("url") or "")][:5],
                      "listed_fingerprinted_next_static": sum(1 for x in cache if "/_next/static/" in (x.get("url") or ""))},
            "minify": {"css_audit_present": "unminified-css" in a, "js_audit_present": "unminified-javascript" in a,
                       "css_score_mode": audit(a, "unminified-css").get("scoreDisplayMode"), "js_score_mode": audit(a, "unminified-javascript").get("scoreDisplayMode"),
                       "css_savings_bytes": audit(a, "unminified-css").get("numericValue"), "js_savings_bytes": audit(a, "unminified-javascript").get("numericValue")},
            "fonts": {"files": len(fonts), "mime_types": dict(Counter(x.get("mimeType") for x in fonts)),
                      "urls": sorted({x.get("url") for x in fonts}), "font_display_items": len(items(a, "font-display-insight"))},
            "first_party_next_static_requests": sum(1 for x in net if urlsplit(x.get("url") or "").netloc == "www.stevens.edu" and "/_next/static/" in (x.get("url") or "")),
            "images": {"requests": len(imgs), "mime_types": dict(Counter(x.get("mimeType") for x in imgs if str(x.get("mimeType") or "").startswith("image/"))),
                       "non_image_responses_typed_image": sum(1 for x in imgs if not str(x.get("mimeType") or "").startswith("image/")),
                       "jpeg_png_hosts": dict(Counter(urlsplit(x.get("url") or "").netloc for x in imgs if x.get("mimeType") in ("image/jpeg", "image/png")))},
            "video_player_requests": sorted({x.get("url")[:200] for x in net if PLAYER.search(x.get("url") or "")}),
            "third_parties": [[x.get("entity"), x.get("transferSize"), round(x.get("mainThreadTime") or 0)] for x in items(a, "third-parties-insight")],
        }

    # platform markers in the saved home page source (fetched 2026-11-07)
    homes = {"www": D / "fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/001-index.html",
             "online": D / "fetch/2026-11-07t113009z-stevens-crawl-plan-website-02/001-index.html"}
    m["platform_markers"] = {}
    for h, f in homes.items():
        src = read(f)
        m.setdefault("home_image_preloads", {})[h] = [tag[:400] for tag in re.findall(r"<link\b[^>]*rel=\"preload\"[^>]*>", src, re.I) if re.search(r'as="image"', tag, re.I)]
        m["platform_markers"][h] = {"file": str(f), **{k: len(re.findall(pat, src, re.I)) for k, pat in
                                   (("wordpress_wp_content_or_includes", r"wp-content|wp-includes|wp-json"), ("nextjs_next_static", r"/_next/static/"),
                                    ("meta_generator", r"<meta[^>]+name=\"generator\""))}}

    # does the home page LCP image (by its src prefix) appear in a saved preload link? The source was fetched 2026-11-07, a day before the PageSpeed runs
    m["home_lcp_preloaded"] = {}
    for k in ("01-mobile", "01-desktop"):
        pre = runs_src = m["runs"][k]["lcp"]["img_src_prefix"]
        m["home_lcp_preloaded"][k] = bool(pre) and any(pre.split("/")[4] in tag for tag in m["home_image_preloads"].get("www", [])) if pre and len(pre.split("/")) > 4 else None

    # roll-ups used by the summary
    runs = m["runs"]
    m["rollup"] = {
        "runs": len(runs),
        "url_field_data_present": sorted(k for k, v in runs.items() if v["url_field_data_present"]),
        "lcp_img_lazy": sorted(k for k, v in runs.items() if v["lcp"]["is_img"] and v["lcp"]["has_loading_lazy"]),
        "lcp_img_without_fetchpriority": sorted(k for k, v in runs.items() if v["lcp"]["is_img"] and not v["lcp"]["has_fetchpriority_high"]),
        "lcp_not_img": sorted(k for k, v in runs.items() if not v["lcp"]["is_img"]),
        "lab_cls_over_0_1": sorted(k for k, v in runs.items() if v["lab"]["cls"] > 0.1),
        "unsized_images_listed": sorted(k for k, v in runs.items() if v["unsized_images"]["count"]),
        "image_savings_listed": sorted(k for k, v in runs.items() if v["image_delivery"]["images_listed"]),
        "render_blocking_scripts": sorted(k for k, v in runs.items() if v["render_blocking"]["scripts"]),
        "render_blocking_any": sorted(k for k, v in runs.items() if v["render_blocking"]["stylesheets"] + v["render_blocking"]["scripts"] + v["render_blocking"]["other"]),
        "redirect_hops": sorted(k for k, v in runs.items() if v["lab"]["redirect_items"] or v["lab"]["document_latency_checklist"].get("noRedirects") is False),
        "minify_savings": sorted(k for k, v in runs.items() if (v["minify"]["css_savings_bytes"] or 0) + (v["minify"]["js_savings_bytes"] or 0) > 0),
        "minify_audit_missing_or_not_numeric": sorted(k for k, v in runs.items() if not (v["minify"]["css_audit_present"] and v["minify"]["js_audit_present"])
                                                     or v["minify"]["css_savings_bytes"] is None or v["minify"]["js_savings_bytes"] is None),
        "first_party_next_static_requests": {k: v["first_party_next_static_requests"] for k, v in runs.items() if v["first_party_next_static_requests"]},
        "font_mime_types": dict(sum((Counter(v["fonts"]["mime_types"]) for v in runs.values()), Counter())),
        "font_display_items": sorted(k for k, v in runs.items() if v["fonts"]["font_display_items"]),
        "cache_first_party_listed": sorted(k for k, v in runs.items() if v["cache"]["listed_first_party"]),
        "cache_fingerprinted_listed": sorted(k for k, v in runs.items() if v["cache"]["listed_fingerprinted_next_static"]),
        "video_player_requests": sorted(k for k, v in runs.items() if v["video_player_requests"]),
        "image_mime_types": dict(sum((Counter(v["images"]["mime_types"]) for v in runs.values()), Counter())),
    }
    OUT.write_text(json.dumps(m, indent=1, ensure_ascii=False, default=str) + "\n")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
