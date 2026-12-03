"""Counts for the Publisher checklist remaining items (run publisher-2026-11-07-01).

Run from the vault root:
    python3 -I -B "Projects/Active/Stevens online presence audit/deliverables/checklists/publisher-remaining-items-data/analyze.py"

Standard library only. Makes no network call. Writes metrics.json next to this file.
Reads the saved 2026-11-07 crawl, the saved www and online sitemaps and robots.txt files, the
starting list starting-state.json and, once it exists, answers.json. Item evidence cites a metric
as `Q <key>`, for example `Q news.h1`. metrics.json lists the key files read with SHA-256 under
`sources`, and a single digest over every crawl file read under `sources_digest`.

Under `run` it also checks the run itself: every one of the 188 item notes against answers.json,
the 116 earlier item notes against the SHA-256 values in starting-state.json, that each `Q` locator
cited by an answer exists in this file, and the Run page and Dashboard totals.

Group definitions:
- news: www pages whose path starts with /news/, no query string, HTML, status 200 (the same rule
  as Technical SEO batch 01, crawl.www.news_articles).
- online_blog: online.stevens.edu pages whose path starts with /blog/ (stands for evergreen guides,
  an inference recorded in the item answers).
"""
import glob
import hashlib
import html
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

PJ = Path("Projects/Active/Stevens online presence audit")
D = PJ / "deliverables"
HERE = D / "checklists/publisher-remaining-items-data"
CRAWL = D / "crawl/2026-11-07"
FETCH = D / "fetch"
OUT = HERE / "metrics.json"
STATE = HERE / "starting-state.json"
ANSWERS = HERE / "answers.json"
SUFFIX = " | Stevens Institute of Technology"
EX = 10

KEY_FILES = {
    "www_sitemap": FETCH / "2026-11-07t104532z-stevens-online-presence-audit-website-01/003-sitemap.xml",
    "online_sitemap": FETCH / "2026-11-07t113009z-stevens-crawl-plan-website-02/003-sitemap.xml",
    "www_robots": FETCH / "2026-11-08t020000z-stevens-ai-search-website-01/002-robots.raw",
    "online_robots": FETCH / "2026-11-08t020000z-stevens-ai-search-website-03/002-robots.raw",
    "admissions_robots": FETCH / "2026-11-08t020000z-stevens-ai-search-website-02/002-robots.raw",
    "www_home": FETCH / "2026-11-07t104532z-stevens-online-presence-audit-website-01/001-index.html",
}

SOURCES = []
DIGEST = hashlib.sha256()


def read_json(p):
    b = Path(p).read_bytes()
    DIGEST.update(b)
    return json.loads(b.decode("utf-8", errors="replace"))


def read_key(p):
    b = Path(p).read_bytes()
    SOURCES.append({"file": str(p), "sha256": hashlib.sha256(b).hexdigest()})
    return b.decode("utf-8", errors="replace")


def num(p):
    return int(Path(p).name.split("-")[0])


def latest(folder, kind):
    """Result files of one kind from the last retrieval in a crawl task folder."""
    files = sorted(glob.glob(str(CRAWL / folder / "*.json")), key=num)
    start = num([f for f in files if "-summary-final" in f][-1])
    keep = {}
    for f in files:
        if num(f) > start and re.search(r"-%s(-\d+)?\.json$" % kind, Path(f).name):
            keep[Path(f).name.split("-", 1)[1]] = f
    return sorted(keep.values(), key=num)


def page_items(folder):
    out = []
    for f in latest(folder, "pages"):
        d = read_json(f)
        for r in d["tasks"][0].get("result") or []:
            for it in r.get("items") or []:
                it["_file"] = f
                out.append(it)
    return out


def content_map(folder):
    out = {}
    for f in latest(folder, "content"):
        d = read_json(f)
        t = d["tasks"][0]
        res = t.get("result") or []
        if not res:
            continue
        its = res[0].get("items") or []
        if its:
            out[t["data"].get("url")] = {"file": f, "item": its[0]}
    return out


def supplement_map():
    out = {}
    for f in sorted(glob.glob(str(CRAWL / "www-supplement/batch-*/*-content.json"))):
        d = read_json(f)
        if "tasks" not in d:
            continue
        t = d["tasks"][0]
        res = t.get("result") or []
        if not res:
            continue
        its = res[0].get("items") or []
        if its:
            out[t["data"].get("url")] = {"file": f, "item": its[0]}
    return out


def strs(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("text", "h_title") and isinstance(v, str):
                yield v
            if isinstance(v, (dict, list)):
                yield from strs(v)
    elif isinstance(o, list):
        for x in o:
            yield from strs(x)


def page_text(c, keys):
    pc = c["item"]["page_content"]
    return list(s for k in keys for s in strs(pc.get(k)))


def norm(s):
    return re.sub(r"\s+", " ", s or "").strip()


def path_of(u):
    return urlsplit(u).path


def meta(p, k):
    return (p.get("meta") or {}).get(k)


def og(p, k):
    return (meta(p, "social_media_tags") or {}).get(k)


def sample(lst, n=EX):
    return sorted(lst)[:n]


def urls_only(pairs):
    return [u for u, *_ in pairs]


def main():
    www = page_items("www")
    online = page_items("online")
    www_c = content_map("www")
    online_c = content_map("online")
    admissions_c = content_map("admissions")
    sup_c = supplement_map()
    all_c = {}
    all_c.update(www_c)
    all_c.update(online_c)
    all_c.update(admissions_c)
    all_c.update(sup_c)
    by_url = {p["url"]: p for p in www}

    www_html = [p for p in www if p.get("resource_type") == "html" and p.get("status_code") == 200]
    news = [p for p in www_html if path_of(p["url"]).startswith("/news/") and "?" not in p["url"]]
    news_urls = {p["url"] for p in news}
    online_html = [p for p in online if p.get("resource_type") == "html" and p.get("status_code") == 200]
    blog = [p for p in online_html if path_of(p["url"]).startswith("/blog/")]

    q = {
        "counts": {
            "www_page_records": len(www),
            "www_html_200": len(www_html),
            "online_page_records": len(online),
            "online_html_200": len(online_html),
            "content_records_www": len(www_c),
            "content_records_online": len(online_c),
            "content_records_admissions": len(admissions_c),
            "content_records_supplement": len(sup_c),
        },
    }

    # --------- news ----------
    n = {"n": len(news)}
    h1_counter = Counter()
    h1_differs = []
    first_main_h1 = 0
    first_main_other = []
    pub_present = 0
    pub_missing = []
    midnight = Counter()
    pub_offset = Counter()
    mod_present = 0
    og_desc_diff = []
    og_title_diff = []
    desc_missing = []
    og_title_n = og_desc_n = og_image_n = 0
    og_image_missing = []
    og_logo = []
    og_hosts = Counter()
    tcons_lt1 = dcons_lt1 = 0
    dcons_low = []
    numbers_absent = []
    numbers_absent_norm = []
    alt_missing = []
    render_blocking = Counter()
    footer_ok = 0
    footer_bad = []
    comments_field = 0
    no_content = []
    media_rel = 0
    footer_copyright = 0
    site_name = 0
    for p in news:
        m = p.get("meta") or {}
        h = m.get("htags") or {}
        h1 = h.get("h1") or []
        h1_counter["exactly_one" if len(h1) == 1 else "none" if not h1 else "two_or_more"] += 1
        title = m.get("title") or ""
        base = title[: -len(SUFFIX)] if title.endswith(SUFFIX) else title
        if h1:
            if norm(h1[0]) != norm(base):
                h1_differs.append((p["url"], norm(h1[0]), norm(base)))
        rb = m.get("render_blocking_stylesheets_count")
        render_blocking[str(rb)] += 1
        pub = og(p, "article:published_time")
        if pub:
            pub_present += 1
            tail = pub[10:]
            pub_offset[tail[-6:] if re.search(r"[+-]\d\d:\d\d$", tail) else ("Z" if tail.endswith("Z") else "none")] += 1
            if tail.startswith("T00:00:00"):
                midnight["midnight"] += 1
            else:
                midnight["other_time"] += 1
        else:
            pub_missing.append(p["url"])
        if og(p, "article:modified_time"):
            mod_present += 1
        if og(p, "og:title"):
            og_title_n += 1
            if norm(og(p, "og:title")) != norm(base):
                og_title_diff.append(p["url"])
        desc = m.get("description") or ""
        if not desc:
            desc_missing.append(p["url"])
        if og(p, "og:description"):
            og_desc_n += 1
            if norm(og(p, "og:description")) != norm(desc):
                og_desc_diff.append(p["url"])
        img = og(p, "og:image")
        if img:
            og_image_n += 1
            og_hosts[urlsplit(img).netloc] += 1
            low = re.sub(r"%2F", "/", img).lower()
            if "logo" in low.split("?")[0].rsplit("/", 1)[-1] or re.search(r"logo", low):
                og_logo.append((p["url"], img[:200]))
        else:
            og_image_missing.append(p["url"])
        c = m.get("content") or {}
        tc = c.get("title_to_content_consistency")
        dc = c.get("description_to_content_consistency")
        if tc is not None and tc < 1:
            tcons_lt1 += 1
        if dc is not None and dc < 1:
            dcons_lt1 += 1
            if dc < 0.5:
                dcons_low.append((p["url"], desc[:160], round(dc, 3)))
        if (p.get("checks") or {}).get("no_image_alt"):
            alt_missing.append(p["url"])
        rec = www_c.get(p["url"])
        if not rec:
            no_content.append(p["url"])
            continue
        pc = rec["item"]["page_content"]
        if pc.get("comments"):
            comments_field += 1
        mt = pc.get("main_topic") or []
        if mt and h1 and norm(mt[0].get("h_title")) == norm(h1[0]):
            first_main_h1 += 1
        else:
            first_main_other.append(p["url"])
        foot = " ".join(strs(pc.get("footer")))
        ok = "Stevens Institute of Technology" in foot and "1 Castle Point Terrace" in foot and "201.216.5000" in foot
        if ok:
            footer_ok += 1
        else:
            footer_bad.append(p["url"])
        if "Media Relations" in foot:
            media_rel += 1
        if re.search(r"©\s*20\d\d Stevens Institute of Technology", foot):
            footer_copyright += 1
        if og(p, "og:site_name") == "Stevens Institute of Technology":
            site_name += 1
        body = " ".join(page_text(rec, ("main_topic", "secondary_topic")))
        previews = [m.get("title") or "", desc, og(p, "og:title") or "", og(p, "og:description") or ""]
        missing = sorted({tok for s in previews for tok in re.findall(r"\$?\d[\d,.]*(?:[A-Za-z]{1,3})?", s)
                          if len(re.sub(r"\D", "", tok)) >= 2 and tok.rstrip(".,") not in body})
        if missing:
            numbers_absent.append((p["url"], missing[:6]))
            # A figure written differently in the article is a style difference, not a missing detail.
            body_low = body.lower().replace(",", "")
            left = []
            for tok in missing:
                core = tok.lstrip("$").rstrip(".,").lower()
                alts = {core, core.replace(",", "")}
                m_num = re.fullmatch(r"([\d.]+)m", core)
                k_num = re.fullmatch(r"([\d.]+)k", core)
                if m_num:
                    alts.add(m_num.group(1) + " million")
                if k_num:
                    alts.add(str(int(float(k_num.group(1)) * 1000)))
                if re.fullmatch(r"\d{1,3},000", core):
                    alts.add(core[:-4] + "k")
                if not any(a in body_low for a in alts):
                    left.append(tok)
            if left:
                numbers_absent_norm.append((p["url"], left))
    n.update({
        "h1": dict(sorted(h1_counter.items())),
        "first_h1_differs_from_title_without_suffix": {"count": len(h1_differs), "examples": sample(h1_differs)},
        "first_h1_equals_title": len(news) - h1_counter.get("none", 0) - len(h1_differs),
        "first_main_topic_heading_equals_h1": first_main_h1,
        "first_main_topic_heading_other": {"count": len(first_main_other), "examples": sample(first_main_other)},
        "published_time": {"present": pub_present, "missing": pub_missing, "midnight_local": midnight.get("midnight", 0),
                           "other_time": midnight.get("other_time", 0), "by_offset": dict(sorted(pub_offset.items()))},
        "modified_time_tag_present": mod_present,
        "og_title_present": og_title_n,
        "og_title_differs_from_title": len(og_title_diff),
        "og_description_present": og_desc_n,
        "og_description_differs_from_meta_description": len(og_desc_diff),
        "meta_description_missing": len(desc_missing),
        "og_image_present": og_image_n,
        "og_image_missing": {"count": len(og_image_missing), "examples": sample(og_image_missing)},
        "og_image_hosts": dict(sorted(og_hosts.items())),
        "og_image_file_named_logo": {"count": len(og_logo), "list": sample(og_logo, 20)},
        "title_to_content_consistency_below_1": tcons_lt1,
        "description_to_content_consistency_below_1": dcons_lt1,
        "description_consistency_below_half": dcons_low,
        "preview_numbers_absent_from_saved_text": {"count": len(numbers_absent), "examples": sample(numbers_absent, 25)},
        "preview_numbers_absent_after_normalising": {"count": len(numbers_absent_norm), "list": sample(numbers_absent_norm, 25)},
        "images_flagged_no_alt": len(alt_missing),
        "render_blocking_stylesheets_count": dict(sorted(render_blocking.items())),
        "footer_names_university_address_phone": {"count": footer_ok, "not": sample(footer_bad)},
        "footer_links_media_relations": media_rel,
        "footer_copyright_stevens": footer_copyright,
        "og_site_name_stevens": site_name,
        "content_field_comments_nonempty": comments_field,
        "no_content_record": sample(no_content),
    })
    q["news"] = n

    # --------- text searches ----------
    searches = {
        "editorial_standards": r"editorial (standards|polic|ethic)|corrections? polic|correction request|request a correction|journalism ethics|code of ethics for",
        "corrections_word": r"\bcorrection:|\bcorrected on\b|\bwe regret\b",
        "sponsored_strict": r"\bsponsored (content|post|article)\b|\badvertorial\b|\bpaid (partnership|post)\b|\bpartner content\b",
        "comments_widget": r"\bleave a comment|\bpost a comment|\bcomments? (are )?(closed|policy|section)\b|\badd a comment\b",
        "republished_strict": r"originally (appeared|published|ran)\b|\breprinted (from|with permission)\b|\brepublished\b|first (appeared|published) (in|on)\b|\bsyndicat",
        "content_license_or_reuse": r"\b(licens(e|ing) (request|inquir|our content|this content)|permission to (re)?(use|print|publish|reproduce))\b|\breprint (request|permission)\b",
        "editor_note": r"editor.?s note",
    }
    res = {}
    for key, pat in searches.items():
        hits = []
        for u, rec in all_c.items():
            for s in page_text(rec, ("main_topic", "secondary_topic")):
                if re.search(pat, s, re.I):
                    hits.append((u, norm(s)[:200]))
        res[key] = {"pattern": pat, "matching_text_blocks": len(hits),
                    "pages": len({u for u, _ in hits}),
                    "in_news": len({u for u, _ in hits if u in news_urls}),
                    "examples": sample(hits, 12)}
    res["comments_field_nonempty_all_pages"] = sum(1 for r in all_c.values() if r["item"]["page_content"].get("comments"))
    res["pages_searched"] = len(all_c)
    q["text_search"] = res

    # --------- sitemap ----------
    www_sm = read_key(KEY_FILES["www_sitemap"])
    online_sm = read_key(KEY_FILES["online_sitemap"])
    q["news_sitemap"] = {
        "www_url_count": len(re.findall(r"<loc>", www_sm)),
        "www_declares_news_namespace": "xmlns:news" in www_sm,
        "www_news_news_tags": len(re.findall(r"<news:news", www_sm)),
        "online_url_count": len(re.findall(r"<loc>", online_sm)),
        "online_news_news_tags": len(re.findall(r"<news:news", online_sm)),
        "www_robots_sitemap_lines": re.findall(r"(?im)^sitemap:\s*(\S+)", read_key(KEY_FILES["www_robots"])),
        "online_robots_sitemap_lines": re.findall(r"(?im)^sitemap:\s*(\S+)", read_key(KEY_FILES["online_robots"])),
        "www_robots_disallow_lines": re.findall(r"(?im)^disallow:\s*(\S*)", read_key(KEY_FILES["www_robots"])),
    }
    read_key(KEY_FILES["admissions_robots"])

    # --------- newsletter archives ----------
    def links(rec):
        out = []

        def walk(o):
            if isinstance(o, dict):
                if o.get("urls"):
                    for u in o["urls"]:
                        out.append((u.get("url"), u.get("anchor_text")))
                for v in o.values():
                    if isinstance(v, (dict, list)):
                        walk(v)
            elif isinstance(o, list):
                for x in o:
                    walk(x)
        walk(rec["item"]["page_content"].get("main_topic"))
        walk(rec["item"]["page_content"].get("secondary_topic"))
        return out

    newsletters = {}
    for path in ("/news/publications/newspoints", "/news/publications/impact"):
        u = "https://www.stevens.edu" + path
        rec = www_c.get(u)
        ll = links(rec) if rec else []
        newsletters[path] = {
            "file": rec["file"] if rec else None,
            "issue_links": sorted(set(ll)),
            "email_platform_hosts": sorted({urlsplit(x).netloc for x, _ in ll if x and "e2ma" in x}),
            "issue_link_count": len(set(ll)),
        }
    q["newsletter_archives"] = newsletters

    # --------- online blog / evergreen ----------
    blog_urls = [p["url"] for p in blog]
    date_in_url = [u for u in blog_urls if re.search(r"/\d{4}[/-]|-(19|20)\d\d($|/|-)", path_of(u))]
    online_status = Counter(p.get("status_code") for p in online if path_of(p["url"]).startswith("/blog/"))
    q["evergreen_blog"] = {
        "n_html_200": len(blog_urls),
        "with_a_year_or_date_in_url": sample(date_in_url, 30),
        "with_a_year_or_date_in_url_count": len(date_in_url),
        "status_counts_all_blog_records": dict(sorted((str(k), v) for k, v in online_status.items())),
        "non_200_blog_records": sample([(p["url"], p.get("status_code")) for p in online
                                        if path_of(p["url"]).startswith("/blog/") and p.get("status_code") != 200], 20),
    }

    # --------- year or season in descriptions ----------
    per = re.compile(r"\b(20\d\d|19\d\d|spring|summer|fall|autumn|winter)\b", re.I)
    desc_hits = []
    not_in_body = []
    for p in news:
        desc = meta(p, "description") or ""
        rec = www_c.get(p["url"])
        toks = {m.group(0).lower() for m in per.finditer(desc)}
        if toks and rec:
            desc_hits.append(p["url"])
            body = " ".join(page_text(rec, ("main_topic", "secondary_topic"))).lower()
            miss = sorted(t for t in toks if t not in body)
            if miss:
                not_in_body.append((p["url"], desc[:160], miss))
    q["descriptions_with_year_or_season"] = {
        "news_articles_matching": len(desc_hits),
        "year_or_season_word_absent_from_saved_text": {"count": len(not_in_body), "examples": sample(not_in_body, 15)},
    }

    # --------- review round 1: the one saved article, page sets, TechPulse ----------
    capture = FETCH / "2026-11-08t235917z-stevens-capture-chosen-pages-website-01"
    art_url = "https://www.stevens.edu/news/stevens-research-enterprise-sets-new-records"
    art = read_key(capture / "019-stevens-research-enterprise-sets-new-records.html")
    main_part = art[art.find("<main"):art.find("</main>")]

    def attr(tag, name):
        m = re.search(r'\s%s="([^"]*)"' % name, tag)
        return html.unescape(m.group(1)) if m else None

    def asset_file(u):
        m = re.search(r"mviowpldu823/([^/]+)/[^/]+/([^?&]+)", unquote(u or ""))
        return "%s/%s" % (m.group(1), m.group(2)) if m else None

    blocks = [json.loads(b) for b in re.findall(r"<script[^>]*application/ld\+json[^>]*>(.*?)</script>", art, re.S)]
    na = [b for b in blocks if b.get("@type") == "NewsArticle"][0]
    imgs = []
    for m in re.finditer(r"<img\b[^>]*>", art):
        t = m.group(0)
        imgs.append({"alt": attr(t, "alt"), "loading": attr(t, "loading"), "fetchpriority": attr(t, "fetchPriority"),
                     "has_srcset": attr(t, "srcSet") is not None, "sizes": attr(t, "sizes"), "has_src": attr(t, "src") is not None,
                     "width": attr(t, "width"), "height": attr(t, "height"), "src_host": urlsplit(attr(t, "src") or "").netloc,
                     "file": asset_file(attr(t, "src"))})
    og_tag = re.search(r'<meta property="og:image" content="([^"]*)"', art)
    og_file = asset_file(html.unescape(og_tag.group(1)))
    ld_file = asset_file(na["image"][0])
    preload = [t for t in re.findall(r"<link[^>]*>", art) if 'as="image"' in t and 'rel="preload"' in t]
    next_data = json.loads(re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', art, re.S).group(1))["props"]["pageProps"]["pageData"]
    trail = re.search(r'article-hero_f--category__[^"]*">(.*?)</div>', main_part, re.S).group(1)
    own_date = re.search(r'<span>([A-Z][a-z]+ \d\d, \d{4})</span></div><div class="article-related-stories_f--description[^"]*"><a href="/news/stevens-research-enterprise-sets-new-records"', main_part)
    q["saved_article"] = {
        "url": art_url,
        "file": str(capture / "019-stevens-research-enterprise-sets-new-records.html"),
        "h1": [norm(re.sub(r"<[^>]+>", "", x)) for x in re.findall(r"<h1\b[^>]*>(.*?)</h1>", art, re.S)],
        "robots_meta": (re.search(r'<meta name="robots" content="([^"]*)"', art) or [None, None])[1],
        "jsonld_types": [b.get("@type") for b in blocks],
        "news_article": {"headline": norm(na.get("headline")), "author": na.get("author"), "datePublished": na.get("datePublished"),
                         "dateModified": na.get("dateModified")},
        "nav_elements": len(re.findall(r"<nav\b", art, re.I)),
        "aria_current": len(re.findall(r"aria-current", art)),
        "word_breadcrumb": len(re.findall(r"breadcrumb", art, re.I)),
        "trail": {"steps": [[norm(html.unescape(t)), html.unescape(h)] for h, t in re.findall(r'<a href="([^"]*)">(.*?)</a>', trail)],
                  "starts_with_home": False if not re.search(r">\s*Home\s*<", trail) else True, "in_a_nav_element": len(re.findall(r"<nav\b", art[:art.find("article-hero_f--category__")], re.I)) > len(re.findall(r"</nav>", art[:art.find("article-hero_f--category__")], re.I))},
        "hero_slots": {"subheading_empty": bool(re.search(r'article-hero_f--subheading__[^"]*"></div>', main_part)),
                       "submitted_wrapper_empty": bool(re.search(r'article-hero_submitted-wrapper__[^"]*"><div></div></div>', main_part))},
        "embedded_data": {"date": next_data.get("date"), "authors_items": next_data.get("authorsCollection", {}).get("items")},
        "related_stories_own_date": own_date.group(1) if own_date else None,
        "images": imgs,
        "same_image_file_in_og_jsonld_and_main_image": og_file == ld_file == imgs[0]["file"],
        "main_image_file": imgs[0]["file"],
        "main_image_preloaded": any(imgs[0]["file"].split("/")[-1] in t for t in preload),
        "in_main": {k: len(re.findall(p, main_part, re.I)) for k, p in (("ol", r"<ol\b"), ("ul", r"<ul\b"), ("figure", r"<figure\b"),
                    ("figcaption", r"<figcaption\b"), ("background_image", r"background-image"), ("caption_or_credit_class", r'class="[^"]*(?:caption|credit)'))},
        "fonts_preloaded": sorted(set(re.findall(r'href="(/fonts/[^"]+)"', art))),
        "font_face_rules_in_html": len(re.findall(r"@font-face", art)),
        "stylesheet_links": len(re.findall(r'<link[^>]*rel="stylesheet"', art)),
        "signup_words": len(re.findall(r"newsletter|subscribe|sign up", art, re.I)),
        "crawl_status": (by_url.get(art_url) or {}).get("status_code"),
    }
    chosen = sorted(glob.glob(str(capture / "*.html")))
    hits = 0
    for f in chosen:
        hits += len(re.findall(r"nosnippet|max-snippet", read_key(f), re.I))
    q["chosen_pages"] = {"html_files": len(chosen), "snippet_directive_hits": hits}

    # the 2,441 include some pages that are not stories
    other = sorted(p["url"] for p in news if path_of(p["url"]).startswith("/news/publications/") or path_of(p["url"]) == "/news/site-alert"
                   or path_of(p["url"]).startswith("/news/calnewsletter"))
    q["news"]["non_story_pages_in_set"] = {"count": len(other), "list": other,
                                           "publication_landing_pages": sum("/news/publications/" in u for u in other),
                                           "site_alert": sum(u.endswith("/news/site-alert") for u in other),
                                           "cal_newsletter_issues": sum("/news/calnewsletter" in u for u in other)}
    by_blocks = []
    parser_author = 0
    for p in news:
        rec = www_c.get(p["url"])
        if not rec:
            continue
        mt = rec["item"]["page_content"].get("main_topic") or []
        if mt and mt[0].get("author") == "Stevens Institute of Technology":
            parser_author += 1
        for t in page_text(rec, ("main_topic", "secondary_topic")):
            if re.match(r"By [A-Z]", t) and len(t) < 120:
                by_blocks.append((p["url"], norm(t)))
    q["news"]["text_blocks_beginning_by_and_a_name"] = {"count": len(by_blocks), "list": sample(by_blocks, 15)}
    q["news"]["parser_author_is_the_institution"] = parser_author

    # guides: the blog folder holds its own listing page
    posts = [u for u in blog_urls if path_of(u).rstrip("/") != "/blog"]
    q["evergreen_blog"]["listing_pages"] = sorted(set(blog_urls) - set(posts))
    q["evergreen_blog"]["posts_n"] = len(posts)
    q["evergreen_blog"]["posts_with_a_year_or_date_in_url"] = sum(u in date_in_url for u in posts)

    # About pages
    ur_about = "https://www.stevens.edu/universityrelations/about"
    q["about_pages"] = {
        "site_wide_about_record_on_www": sorted(u for u in by_url if path_of(u).rstrip("/") == "/about"),
        "www_pages_ending_in_about_200": sum(1 for p in www_html if path_of(p["url"]).rstrip("/").endswith("/about")),
        "university_relations_about": {"status": (by_url.get(ur_about) or {}).get("status_code"), "content_file": (www_c.get(ur_about) or {}).get("file")},
        "online_about_content_file": (online_c.get("https://online.stevens.edu/about/") or {}).get("file"),
    }

    # the two descriptions the review named: the season word is scene-setting or another meaning
    named = {}
    for slug, phrase in (("philip-odonkor-career-award-smart-energy-systems", "It's a bustling summer day in the city"),
                         ("exxonmobil-speaker-details-energy-giants-plan-meeting-rising-demand-while-lowering-emissions", "while emissions fall")):
        u = "https://www.stevens.edu/news/" + slug
        named[slug] = {"description_contains_phrase": phrase in ((by_url.get(u) or {}).get("meta") or {}).get("description", ""),
                       "phrase": phrase, "content_file": (www_c.get(u) or {}).get("file")}
    q["descriptions_with_year_or_season"]["review_examples"] = named

    # TechPulse: original survey data, the nearest saved thing to "articles built on original data"
    def walk_links(rec):
        out = []

        def walk(o):
            if isinstance(o, dict):
                if o.get("urls"):
                    out.extend((u.get("url"), u.get("anchor_text")) for u in o["urls"])
                for v in o.values():
                    if isinstance(v, (dict, list)):
                        walk(v)
            elif isinstance(o, list):
                for x in o:
                    walk(x)
        walk(rec["item"]["page_content"].get("main_topic"))
        walk(rec["item"]["page_content"].get("secondary_topic"))
        return out

    tp_news = []
    targets = set()
    for p in news:
        rec = www_c.get(p["url"])
        if not rec:
            continue
        text = " ".join(page_text(rec, ("main_topic", "secondary_topic")))
        if not re.search(r"tech\s?pulse", text, re.I):
            continue
        ll = sorted({u for u, a in walk_links(rec) if u and re.search(r"tech-?pulse", u + " " + (a or ""), re.I)})
        targets.update(ll)
        tp_news.append({"url": p["url"], "file": rec["file"], "links": ll,
                        "states_who_ran_it_or_margin_of_error": bool(re.search(r"Morning Consult|margin of error", text, re.I))})
    instant = {}
    for f in sorted(glob.glob(str(CRAWL / "www-supplement/batch-*/*-instant.json"))):
        d = read_json(f)
        t = (d.get("tasks") or [{}])[0]
        u = (t.get("data") or {}).get("url")
        if u in targets and t.get("result"):
            instant[u] = (t["result"][0].get("items") or [{}])[0].get("status_code")
    reports = []
    for p in www_html:
        if re.fullmatch(r"/stevens-techpulse-report/20\d\d-techpulse-report", path_of(p["url"])):
            rec = www_c[p["url"]]
            reports.append({"url": p["url"], "file": rec["file"], "pdf_links": sorted({u for u, _ in walk_links(rec) if u and u.lower().endswith(".pdf")})})
    q["techpulse"] = {
        "news_pages": {"count": len(tp_news), "list": tp_news},
        "news_pages_linking_to_a_techpulse_page": sum(1 for x in tp_news if x["links"]),
        "news_pages_stating_who_ran_it_or_margin_of_error": sum(1 for x in tp_news if x["states_who_ran_it_or_margin_of_error"]),
        "link_target_status": {u: (by_url.get(u) or {}).get("status_code") or instant.get(u) for u in sorted(targets)},
        "report_pages": {"count": len(reports), "with_pdf_links": sum(1 for r in reports if r["pdf_links"]), "list": reports},
    }

    # --------- pages cited by item answers ----------
    cited = [
        "https://www.stevens.edu/media-relations",
        "https://www.stevens.edu/media-relations/contactus",
        "https://www.stevens.edu/discover-stevens/news",
        "https://www.stevens.edu/universityrelations/editorial-style-guide",
        "https://www.stevens.edu/universityrelations/licensing",
        "https://www.stevens.edu/universityrelations/expertise/social-media-department",
        "https://www.stevens.edu/universityrelations/expertise/website-and-digital-strategy/web-and-digital-governance-committee",
        "https://www.stevens.edu/accessibility-statement",
        "https://www.stevens.edu/privacy-notice",
        "https://www.stevens.edu/policies-library",
        "https://www.stevens.edu/it/programs-projects/artificial-intelligence",
        "https://www.stevens.edu/news/publications/newspoints",
        "https://www.stevens.edu/news/publications/impact",
        "https://www.stevens.edu/indicator",
        "https://www.stevens.edu/universityrelations/staff-directory",
        "https://www.stevens.edu/universityrelations/about",
    ]
    q["cited_pages"] = {u: {"status": (by_url.get(u) or {}).get("status_code"),
                            "content_file": (all_c.get(u) or {}).get("file")} for u in cited}

    # --------- answers ----------
    state = json.loads(read_key(STATE))
    want = [x["id"] for x in state["unanswered"]]
    v = {"expected_ids": len(want), "answers_file_present": ANSWERS.exists()}
    if ANSWERS.exists():
        ans = json.loads(read_key(ANSWERS))
        ids = [a.get("id") for a in ans]
        dup = sorted(k for k, c in Counter(ids).items() if c > 1)
        missing = sorted(set(want) - set(ids))
        extra = sorted(set(ids) - set(want))
        v.update({
            "answer_count": len(ans),
            "duplicates": dup,
            "missing": missing,
            "extra": extra,
            "ok_exact_188": not dup and not missing and not extra and len(ans) == len(want),
        })
        cats = Counter(a.get("category") for a in ans)
        statuses = Counter(a.get("status") for a in ans)
        evals = Counter(a.get("evaluation") for a in ans)
        pair = Counter("%s / %s" % (a.get("status"), a.get("evaluation")) for a in ans)
        cat_pair = {}
        for a in ans:
            cat_pair.setdefault(a.get("category"), Counter())["%s / %s" % (a.get("status"), a.get("evaluation"))] += 1
        v.update({
            "by_category": dict(sorted(cats.items())),
            "by_status": dict(sorted(statuses.items())),
            "by_evaluation": dict(sorted(evals.items())),
            "by_status_and_evaluation": dict(sorted(pair.items())),
            "by_category_and_answer": {k: dict(sorted(c.items())) for k, c in sorted(cat_pair.items())},
            "uncertain_ids": sorted(a["id"] for a in ans if a.get("uncertain")),
            "no_data_notes_without_prefix": sorted(a["id"] for a in ans if a.get("evaluation") == "Not checked"
                                                   and not (a.get("notes") or "").startswith("no data:")),
            "not_relevant_without_reason": sorted(a["id"] for a in ans if a.get("evaluation") == "Not relevant"
                                                  and not (a.get("reason") or "").strip()),
        })
    q["answers"] = v

    # --------- the run: item notes against answers.json, earlier notes, Run page and Dashboard ----------
    run_dir = PJ / "Checklists/publisher-2026-11-07-01"
    items_dir = run_dir / "Items"

    def frontmatter(text):
        block = text.split("---", 2)[1]
        out = {}
        for line in block.splitlines():
            m = re.match(r"^([a-z_]+): ?(.*)$", line)
            if not m:
                continue
            val = m.group(2)
            if val.startswith('"') and val.endswith('"') and len(val) >= 2:
                try:
                    val = json.loads(val)
                except ValueError:
                    val = val[1:-1]
            out[m.group(1)] = val
        return out

    run = {"earlier_notes_expected": len(state["answered_before"])}
    changed = []
    for i, entry in sorted(state["answered_before"].items()):
        b = (items_dir / entry["file"]).read_bytes()
        if hashlib.sha256(b).hexdigest() != entry["sha256"]:
            changed.append(i)
    run["earlier_notes_changed"] = changed
    run["earlier_notes_unchanged"] = run["earlier_notes_expected"] - len(changed)
    if ANSWERS.exists():
        ans = json.loads(ANSWERS.read_text(encoding="utf-8"))
        cat_files = {x["id"]: x["key"] for x in state["unanswered"]}
        mismatches = []
        absent = []
        for a in ans:
            p = items_dir / (cat_files[a["id"]] + ".md")
            if not p.exists():
                absent.append(a["id"])
                continue
            fm = frontmatter(p.read_text(encoding="utf-8"))
            pairs = (("workbook_status", a["status"]), ("evaluation", a["evaluation"]), ("evidence", a.get("evidence") or ""),
                     ("client_notes", a.get("notes") or ""), ("applicability_reason", a.get("reason") or ""),
                     ("checked_at", "2026-11-08"), ("evaluator", "strategy"))
            for field, want_val in pairs:
                if (fm.get(field) or "") != want_val:
                    mismatches.append([a["id"], field])
        run["recorded_notes_expected"] = len(ans)
        run["recorded_notes_missing"] = absent
        run["recorded_notes_field_mismatches"] = mismatches
        run["recorded_notes_match"] = len(ans) - len(absent) - len({m[0] for m in mismatches})
        roots = "saved_article|chosen_pages|techpulse|about_pages|news|text_search|news_sitemap|newsletter_archives|evergreen_blog|descriptions_with_year_or_season|cited_pages"
        unresolved = set()
        for a in ans:
            blob = " ".join([a.get("evidence") or "", a.get("reason") or "", a.get("notes") or ""])
            for m in re.finditer(r"(?<![/\w.-])((?:%s)(?:\.[a-z0-9_]+)*)(?![/\w-])" % roots, blob):
                tok = m.group(1)
                if "." not in tok and not re.search(r"\bQ %s\b" % re.escape(tok), blob):
                    continue
                node = q
                for part in tok.split("."):
                    if isinstance(node, dict) and part in node:
                        node = node[part]
                    else:
                        unresolved.add(tok)
                        break
        run["q_locators_unresolved"] = sorted(unresolved)
    run_page = (run_dir / "Run.md").read_text(encoding="utf-8")
    m = re.search(r"Progress: (\d+) of (\d+) items done \((\d+)%\), (\d+) open Essentials, (\d+) open legal-risk items", run_page)
    run["run_page"] = {"line": m.group(0), "done": int(m.group(1)), "items": int(m.group(2)), "percent_done": int(m.group(3)),
                       "open_essentials": int(m.group(4)), "open_legal_risk": int(m.group(5))} if m else None
    dash = (run_dir / "Dashboard.md").read_text(encoding="utf-8")
    rows = {}
    for line in dash.splitlines():
        if not line.startswith("|") or line.startswith("| Area") or line.startswith("|---"):
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
        label = cells[0]
        lm = re.search(r"\\?\|([^\]]+)\]\]", label)
        label = lm.group(1) if lm else label
        rows[label] = {"items": int(cells[2]), "done": int(cells[3]), "in_progress": int(cells[4]), "percent_done": cells[5],
                       "open_essentials": int(cells[7]), "open_legal_risk": int(cells[8]), "top_open_priority": int(cells[9])}
    run["dashboard"] = rows
    run["dashboard_total"] = rows.get("Total")
    q["run"] = run
    q["sources"] = SOURCES
    q["sources_digest"] = DIGEST.hexdigest()
    OUT.write_text(json.dumps(q, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
