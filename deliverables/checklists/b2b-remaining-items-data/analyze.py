"""Compute the evidence and run state for the B2B checklist remaining items task from saved Project files only.

Run from the vault root:
    python3 -I "Projects/Active/Stevens online presence audit/deliverables/checklists/b2b-remaining-items-data/analyze.py"

Makes no network call. Writes metrics.json next to this file. Each top-level key is a locator used in the
summary and in the run items' evidence, written as `B <key>.<subkey>`. `sources` gives the SHA-256 of each
named file and, for the crawl folders read in bulk, a file count and one digest over all their files.

Page groups (the mapping of checklist page types to Stevens pages is an inference, stated in the summary):
- program: www pages that answered 200 as HTML in the main crawl, whose path starts with /program/ and
  which have no query string. This is the same rule as On-page SEO batch 02.
- online_offer: online.stevens.edu pages that answered 200 as HTML at /online-masters-<name>/, /online-mba/
  or /certificates/<name>/ with no query string. This is the same rule as On-page SEO batch 02.
- news: www pages that answered 200 as HTML under /news/ with no query string.
- online_blog: online.stevens.edu pages that answered 200 as HTML at /blog/<name>/.
- events: www pages that answered 200 as HTML at /events/<name> with no query string.
- named_employer_pages: www pages whose path contains /corporate-education-for- or /graduate-corporate-education-.
  They are reported separately and are not part of the offer pages.

Known limits:
- The text comes from the crawler's content parser. The crawl did not run JavaScript, so text a page adds
  with JavaScript is not counted.
- The parser does not keep bylines (On-page SEO batch 02), so its author field cannot show that a page has no
  byline. Bylines are read only from the pages with saved source.
- The parser also leaves out page buttons, so the next-step count is a floor. Saved source shows Request
  Information and Apply Now directly under the heading on the www offer pages it covers.
- The evaluation-detail, exclusion and next-step tests are keyword tests. They show whether the words are
  present, not whether the statement is accurate or complete. The bare words apply, prerequisite, online and
  on-campus are deliberately not counted, because they usually appear for other reasons.
- op18_reading_sample holds the text of the 48 pages that were read for the heading and opening check: every
  sixth www program page with parsed text, in address order, and all 12 online offer pages. "Opening" means the
  first 190 characters of the page's parsed text. The reading itself is a judgement, recorded on the item.
- list_placement says where each main-content list sits relative to the headings before it. It reads only the
  three offer pages with saved source.
- ad_tags_in_pagespeed_runs reads the network requests the 22 saved PageSpeed runs recorded. These runs do not
  record where they ran from, made no choice on any banner, and show tags requested rather than cookies set.
"""
import glob
import hashlib
import json
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

PJ = Path("Projects/Active/Stevens online presence audit")
D = PJ / "deliverables"
CRAWL = D / "crawl/2026-11-07"
DATA = D / "checklists/b2b-remaining-items-data"
STATE = DATA / "starting-state.json"
OUT = DATA / "metrics.json"
RUN = PJ / "Checklists/b2b-lead-gen-2026-11-07-01"
MANIFEST = Path("Workspaces/AI Marketing Hub/Checklists/_data/b2b-lead-gen-manifest.json")
PSI = D / "agent-readiness/raw/psi-key"
HOME = {
    "www": D / "fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/001-index.html",
    "online": D / "fetch/2026-11-07t113009z-stevens-crawl-plan-website-02/001-index.html",
}
CAP = D / "fetch/2026-11-08t235917z-stevens-capture-chosen-pages-website-01"
OFFER_SOURCE = (
    ("computer_science_masters", "https://www.stevens.edu/program/computer-science-masters", D / "agent-readiness/raw/markdown/05-accept-markdown.body"),
    ("computer_science_bachelor", "https://www.stevens.edu/program/computer-science-bachelor-degree", CAP / "008-computer-science-bachelor-degree.html"),
    ("online_mscs", "https://online.stevens.edu/online-masters-computer-science-mscs/", D / "agent-readiness/raw/markdown/07-accept-markdown.body"),
)
ARTICLE_HTML = CAP / "019-stevens-research-enterprise-sets-new-records.html"
ARTICLE_TEXT = CAP / "019-stevens-research-enterprise-sets-new-records.txt"
SOCIAL_DIRECTORY = CRAWL / "www/06528-content-5423.json"
PRIVACY = "https://www.stevens.edu/privacy-notice"
ACCESSIBILITY = "https://www.stevens.edu/accessibility-statement"
EX = 5  # examples kept per list

DETAIL = re.compile(
    r"\$\s?[\d,]+|\b\d+\s*(?:-|\s)?(?:credits?|credit hours?|months?|weeks?|years?|semesters?)\b"
    r"|100%\s*online|part-time|full-time|AACSB|ABET|no GRE|GMAT",
    re.I,
)
LIMITS = re.compile(
    r"not included|does not include|do not include|excludes?\b|exclusions?|not eligible|not available"
    r"|not offered|does not cover",
    re.I,
)
PREREQUISITE = re.compile(r"prerequisite", re.I)
NEXT_STEP = re.compile(
    r"apply now|apply today|apply online|how to apply|ready to apply|start your application"
    r"|request (?:more )?info|contact (?:us|our|admissions|graduate|undergraduate|the )|schedule a|get started|talk to",
    re.I,
)
REGISTER = re.compile(r"\bregist(?:er|ration)\b|\bRSVP\b|sign up", re.I)
AD_HOSTS = {
    "google_ads": r"googleadservices\.com|googleads\.|doubleclick\.net|google\.com/(?:pagead|ccm|ads)",
    "linkedin": r"px\.ads\.linkedin\.com|snap\.licdn\.com|linkedin\.com/(?:px|li/track)",
    "meta": r"connect\.facebook\.net|facebook\.com/tr",
    "tiktok": r"analytics\.tiktok\.com|tiktok\.com/i18n/pixel",
}
CONSENT_TOOLS = re.compile(r"cookielaw|onetrust|cookiebot|osano|cookieyes|trustarc|termly|iubenda|usercentrics|consentmanager|cookie-script|quantcast", re.I)
YEAR_OR_SEASON = re.compile(r"\b(?:19|20)\d{2}\b|\b(?:spring|summer|fall|autumn|winter)\b", re.I)
PRICE = re.compile(r"\$\s?\d")
SOURCES = {}


def digest(b):
    return hashlib.sha256(b).hexdigest()


def read_named(p):
    b = Path(p).read_bytes()
    SOURCES[str(p)] = digest(b)
    return b


def texts(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "text" and isinstance(v, str):
                yield v
            else:
                yield from texts(v)
    elif isinstance(o, list):
        for v in o:
            yield from texts(v)


def bulk(folder, pattern):
    """Yield parsed JSON for each matching file and record one digest for the folder and pattern."""
    files = sorted(glob.glob(str(folder / pattern)))
    h = hashlib.sha256()
    for f in files:
        b = Path(f).read_bytes()
        h.update(f.encode("utf-8") + b"\0" + digest(b).encode("ascii") + b"\n")
        d = json.loads(b)
        for task in d.get("tasks") or []:
            task["file_saved"] = str(Path(f).relative_to(D))
        yield d
    SOURCES[f"{folder}/{pattern}"] = {"files": len(files), "sha256_of_sorted_path_and_hash": h.hexdigest()}


def load():
    """Return page records keyed by URL: page meta from the page lists and parsed text from the content files."""
    pages = {}
    for host in ("www", "online", "admissions"):
        for d in bulk(CRAWL / host, "*-pages-*.json"):
            for t in d.get("tasks") or []:
                for r in t.get("result") or []:
                    for it in r.get("items") or []:
                        if it.get("resource_type") == "html" and it.get("status_code") == 200:
                            m = it.get("meta") or {}
                            pages[it["url"]] = {
                                "url": it["url"],
                                "host": host,
                                "description": m.get("description") or "",
                                "h1": (m.get("htags") or {}).get("h1") or [],
                                "body": None,
                                "authors": [],
                                "file": None,
                            }
        for d in bulk(CRAWL / host, "*-content-*.json"):
            for t in d.get("tasks") or []:
                url = (t.get("data") or {}).get("url")
                if url not in pages or pages[url]["body"] is not None:
                    continue
                for r in t.get("result") or []:
                    for it in r.get("items") or []:
                        pc = it.get("page_content") or {}
                        mains = pc.get("main_topic") or []
                        pages[url]["body"] = " \n ".join(list(texts(mains)) + list(texts(pc.get("secondary_topic") or [])))
                        pages[url]["authors"] = sorted({x["author"] for x in mains if x.get("author")})
                        pages[url]["file"] = t["file_saved"] if "file_saved" in t else None
    return pages


def path(u):
    return urlsplit(u).path


def groups(pages):
    g = {"program": [], "online_offer": [], "news": [], "online_blog": []}
    for u, p in pages.items():
        if "?" in u:
            continue
        pa = path(u)
        if p["host"] == "www" and pa.startswith("/program/"):
            g["program"].append(p)
        elif p["host"] == "www" and re.fullmatch(r"/news/[^/]+/?", pa):
            g["news"].append(p)
        elif p["host"] == "online" and re.fullmatch(r"/(?:online-masters-[^/]+|online-mba|certificates/[^/]+)/", pa):
            g["online_offer"].append(p)
        elif p["host"] == "online" and re.fullmatch(r"/blog/[^/]+/", pa):
            g["online_blog"].append(p)
    return g


def op08(L):
    c, ex = Counter(n=len(L)), []
    for p in L:
        d = p["description"].strip()
        if not d:
            c["no_description"] += 1
            continue
        found = [m.group(0) for m in DETAIL.finditer(d)]
        if not found:
            c["no_detail"] += 1
            if len(ex) < EX:
                ex.append(p["url"])
        elif p["body"] is None:
            c["detail_but_no_parsed_text"] += 1
        elif any(x.lower() in p["body"].lower() for x in found):
            c["detail_on_page"] += 1
        else:
            c["detail_not_on_page"] += 1
    return {**c, "examples_no_detail": ex}


def offer_content(L):
    c = Counter(n=len(L))
    for p in L:
        b = p["body"]
        if b is None:
            c["no_parsed_text"] += 1
            continue
        c["with_limit_or_exclusion_words"] += bool(LIMITS.search(b))
        c["with_prerequisite_word"] += bool(PREREQUISITE.search(b))
        c["with_next_step_words"] += bool(NEXT_STEP.search(b))
        c["with_dollar_figure"] += bool(PRICE.search(b))
        c["under_300_characters"] += len(b) < 300
    return dict(c)


def authors(L):
    per = Counter(a for p in L for a in p["authors"])
    return {
        "n": len(L),
        "with_parser_author": sum(1 for p in L if p["authors"]),
        "distinct_author_values": len(per),
        "top_author_values": per.most_common(EX),
    }


def page_terms(p, terms):
    b = p["body"] or ""
    return {t: len(re.findall(re.escape(t), b, re.I)) for t in terms}


def psi():
    out, failing, by_url = [], Counter(), {}
    for f in sorted(glob.glob(str(PSI / "*.json"))):
        d = json.loads(read_named(f))
        L = d.get("lighthouseResult") or {}
        cat = (L.get("categories") or {}).get("accessibility")
        if not cat:
            continue
        fails = []
        for ref in cat.get("auditRefs") or []:
            a = (L.get("audits") or {}).get(ref["id"]) or {}
            if a.get("score") == 0 and a.get("scoreDisplayMode") in ("binary", "numeric", "metricSavings"):
                fails.append(ref["id"])
                failing[ref["id"]] += 1
        url = L.get("finalUrl") or L.get("requestedUrl")
        out.append({"file": Path(f).name, "url": url, "score": cat.get("score"), "failing_audits": fails})
        by_url.setdefault(url, {"scores": [], "failing_audits": []})
        by_url[url]["scores"].append(cat.get("score"))
        by_url[url]["failing_audits"] = sorted(set(by_url[url]["failing_audits"]) | set(fails))
    scores = [r["score"] for r in out if r["score"] is not None]
    return {
        "runs": len(out),
        "distinct_urls": len({r["url"] for r in out}),
        "score_min": min(scores) if scores else None,
        "score_max": max(scores) if scores else None,
        "runs_with_a_failing_audit": sum(1 for r in out if r["failing_audits"]),
        "failing_audit_counts": failing.most_common(),
        "by_url": by_url,
        "per_run": out,
    }


def home_signals():
    social = re.compile(r"https?://(?:www\.)?(?:facebook|instagram|linkedin|twitter|x|youtube)\.com/(?!watch)[A-Za-z0-9_./@-]+")
    tag = re.compile(r"GTM-[A-Z0-9]+|AW-\d{6,}|chat\.learnwise\.ai", re.I)
    out = {}
    for name, f in HOME.items():
        t = read_named(f).decode("utf-8", "replace")
        out[name] = {
            "social_urls": sorted(set(social.findall(t))),
            "tags": dict(Counter(tag.findall(t))),
            "consent_tool_strings": len(re.findall(r"onetrust|cookiebot|osano|cookieyes|trustarc|termly", t, re.I)),
        }
    return out


class Lists(HTMLParser):
    """Collect each top-level list outside nav, header and footer, with the nearest heading before it."""

    SKIP = {"nav", "header", "footer", "script", "style", "svg", "noscript"}

    def __init__(self):
        super().__init__()
        self.skip = 0
        self.heading_tag = None
        self.buf = ""
        self.last_heading = ""
        self.text_since_heading = 0
        self.heading_is_new = False
        self.depth = 0
        self.current = None
        self.lists = []

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        elif not self.skip:
            if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
                self.heading_tag, self.buf = tag, ""
            if tag in ("ol", "ul"):
                if self.depth == 0:
                    if not self.last_heading:
                        placement = "no_heading_before_it"
                    elif not self.heading_is_new:
                        placement = "shares_heading_with_the_list_before"
                    elif self.text_since_heading == 0:
                        placement = "heading_directly_above"
                    else:
                        placement = "heading_then_lead_in_text"
                    self.current = {"tag": tag, "heading_before": self.last_heading, "placement": placement, "starts": ""}
                    self.heading_is_new = False
                self.depth += 1

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.skip = max(0, self.skip - 1)
        elif not self.skip:
            if tag == self.heading_tag:
                self.last_heading, self.heading_tag = re.sub(r"\s+", " ", self.buf).strip(), None
                self.text_since_heading, self.heading_is_new = 0, True
            if tag in ("ol", "ul") and self.depth:
                self.depth -= 1
                if self.depth == 0:
                    self.current["starts"] = re.sub(r"\s+", " ", self.current["starts"]).strip()[:70]
                    self.lists.append(self.current)
                    self.current = None

    def handle_data(self, data):
        if not self.skip:
            if self.heading_tag:
                self.buf += data
            elif self.current is not None:
                self.current["starts"] += data
            else:
                self.text_since_heading += len(data.strip())


def strip_tags(html):
    html = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()


def offer_source():
    """Read the three offer pages whose source is saved: breadcrumb markup, main-content lists, authors and images."""
    out = {}
    for name, url, f in OFFER_SOURCE:
        t = read_named(f).decode("utf-8", "replace")
        nav = re.search(r'<nav\b[^>]*aria-label(?:ledby)?="[^"]*breadcrumb[^"]*"[^>]*>.*?</nav>', t, re.S | re.I)
        links, current = [], []
        if nav:
            links = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<a\b[^>]*>(.*?)</a>", nav.group(0), re.S)]
            current = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r'aria-current="page"[^>]*>(.*?)</', nav.group(0), re.S)]
        ld_names = []
        for block in re.findall(r"<script[^>]+application/ld\+json[^>]*>(.*?)</script>", t, re.S):
            if '"BreadcrumbList"' in block:
                ld_names = [x["name"] for x in json.loads(block)["itemListElement"]]
        lp = Lists()
        lp.feed(t)
        h1 = re.search(r"<h1[^>]*>.*?</h1>", t, re.S)
        out[name] = {
            "url": url,
            "file": str(f),
            "word_breadcrumb_in_served_html": len(re.findall("breadcrumb", t, re.I)),
            "breadcrumb_nav_with_aria_label": bool(nav),
            "linked_parent_steps": links,
            "aria_current_page_steps": current,
            "breadcrumblist_json_ld_names": ld_names,
            "ld_names_match_visible_steps": bool(ld_names) and ld_names == links + current,
            "main_content_lists": lp.lists,
            "list_placement": dict(Counter(x["placement"] for x in lp.lists)),
            "option_headings_without_a_list": sorted(
                h for h in set(re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<h[2-4][^>]*>(.*?)</h[2-4]>", t, re.S))
                if re.search(r"areas? of focus|focus areas", h, re.I) and h not in {x["heading_before"] for x in lp.lists}
            ),
            "text_directly_after_h1": strip_tags(t[h1.end():h1.end() + 3000])[:200] if h1 else None,
            "profile_links": len(re.findall(r'href="/profile/', t)),
            "img_elements": len(re.findall(r"<img\b", t)),
            "inline_background_image": len(re.findall("background-image", t)),
        }
    return out


def article_source():
    """Read the one news article whose source is saved: its Article markup and its visible text."""
    t = read_named(ARTICLE_HTML).decode("utf-8", "replace")
    text = re.sub(r"\s+", " ", read_named(ARTICLE_TEXT).decode("utf-8", "replace"))
    body = text.split("Related Stories")[0]
    month = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"
    return {
        "url": re.search(r'rel="canonical"[^>]*href="([^"]+)"', t).group(1),
        "file": str(ARTICLE_HTML),
        "datePublished": re.search(r'"datePublished":"([^"]+)"', t).group(1),
        "dateModified": re.search(r'"dateModified":"([^"]+)"', t).group(1),
        "markup_author_is_empty_list": '"author":[]' in t,
        "full_dates_in_visible_text_before_related_stories": len(re.findall(month + r" \d{1,2}, \d{4}", body)),
        "by_line_in_visible_text_before_related_stories": len(re.findall(r"\bBy [A-Z][a-z]+ [A-Z]", body)),
        "full_dates_on_related_story_cards": len(re.findall(month + r" \d{1,2}, \d{4}", text)) - len(re.findall(month + r" \d{1,2}, \d{4}", body)),
    }


def events(pages):
    ev = [p for u, p in pages.items() if p["host"] == "www" and "?" not in u and re.fullmatch(r"/events/[^/]+/?", path(u))]
    reg = [p for p in ev if p["body"] and REGISTER.search(p["body"])]
    recorded = [p for p in reg if re.search(r"\brecorded\b|\brecording\b", p["body"], re.I)]
    return {
        "event_pages": len(ev),
        "with_registration_wording": len(reg),
        "with_photo_and_video_notice": sum(1 for p in reg if "Photo and video notice" in p["body"]),
        "with_privacy_policy_pointer": sum(1 for p in reg if "See Stevens' Privacy Policy" in p["body"] or "See Stevens\u2019 Privacy Policy" in p["body"]),
        "with_words_on_use_of_registration_details": sum(1 for p in reg if re.search(r"(?:your|registration) (?:information|details|data) (?:will|may|is|are)|how (?:we|stevens) use", p["body"], re.I)),
        "stating_a_session_is_recorded": [{"url": p["url"], "file": p["file"]} for p in recorded],
        "example_notice": {"url": reg[0]["url"], "file": reg[0]["file"]} if reg else None,
    }


def surveys(pages):
    rows = []
    for u, p in sorted(pages.items()):
        b = p["body"] or ""
        m = re.search(r"tech ?pulse", b, re.I)
        if not m:
            continue
        near = b[max(0, m.start() - 300):m.end() + 300]
        rows.append({
            "url": u,
            "file": p["file"],
            "margin_of_error_stated": bool(re.search("margin of error", b, re.I)),
            "sample_stated": bool(re.search(r"(?:sample of|surveyed|poll of) [\d,]+ adults", b, re.I)),
            "percent_figure_near_the_mention": bool(re.search(r"\d+\s?%|\d+ percent", near)),
            "links_to_a_techpulse_page": bool(re.search(r'https?://[^" ]*techpulse', (D / p["file"]).read_text(encoding="utf-8"), re.I)),
        })
    full = [r for r in rows if r["margin_of_error_stated"] and r["sample_stated"]]
    return {
        "pages_naming_techpulse": len(rows),
        "with_full_method_statement": full,
        "figure_near_the_mention_without_method": [r for r in rows if r["percent_figure_near_the_mention"] and not r["margin_of_error_stated"]],
    }


def testimonials(pages):
    out = {}
    for u in ("https://www.stevens.edu/school-business/industry-capstone-program-testimonials", "https://www.stevens.edu/craft/industry-testimonials"):
        b = pages[u]["body"] or ""
        out[u] = {
            "file": pages[u]["file"],
            "parsed_characters": len(b),
            "words_on_how_collected_or_checked": len(re.findall(r"collected|verified|submitted|permission|moderated", b, re.I)),
        }
    return out


def named_employers(pages):
    named = sorted(u for u in pages if re.search(r"/corporate-education-for-|/graduate-corporate-education-", path(u)))
    partner = "https://www.stevens.edu/corporate-education-partnership"
    return {
        "pages": len(named),
        "urls": named,
        "example_file": pages[named[0]]["file"] if named else None,
        "partner_page": {
            "url": partner,
            "file": pages[partner]["file"],
            "offers_dedicated_partner_landing_page": "Dedicated partner landing page" in (pages[partner]["body"] or ""),
        },
    }


def quoted(pages, url, pattern):
    b = re.sub(r"\s+", " ", pages[url]["body"] or "")
    m = re.search(pattern, b)
    return {"url": url, "file": pages[url]["file"], "quote": b[max(0, m.start() - 60):m.end() + 60] if m else None}


def international(pages):
    www = "https://www.stevens.edu"
    return {
        "student_body": quoted(pages, f"{www}/admission-aid/international-students", r"more than 50 countries"),
        "degrees_from_uk_canada_australia": quoted(pages, f"{www}/admissions-aid/graduate-admissions/test-score-exemptions-and-waivers", r"United Kingdom, Canada, Australia"),
        "citizens_of_canada": quoted(pages, f"{www}/admission-aid/pre-college-programs/pre-college-international-students", r"Citizens of Canada"),
        "gdpr_faq": quoted(pages, f"{www}/it/governance-policy-standards/european-union-general-data-protection-regulation-gdpr-faq", r"ISO27001"),
        "governance_page_lists_gdpr_faq": quoted(pages, f"{www}/it/governance-policy-standards", r"General Data Protection Regulation \(GDPR\) FAQ"),
    }


def social_directory():
    s = read_named(SOCIAL_DIRECTORY).decode("utf-8", "replace")
    return {
        "file": str(SOCIAL_DIRECTORY.relative_to(D)),
        "urls": sorted(set(re.findall(r"https?://(?:www\.)?(?:tiktok|youtube|facebook|instagram|linkedin|twitter|x)\.com/[A-Za-z0-9_./@-]+", s))),
    }


def description_dates(offers, g):
    hits = [{"url": p["url"], "description": p["description"], "file": p["file"]} for p in offers if YEAR_OR_SEASON.search(p["description"])]
    articles = {}
    for k in ("news", "online_blog"):
        with_description = [p for p in g[k] if p["description"].strip()]
        articles[k] = {
            "pages": len(g[k]),
            "with_a_description": len(with_description),
            "with_a_year_or_season": sum(1 for p in with_description if YEAR_OR_SEASON.search(p["description"])),
        }
    return {"offer_pages": len(offers), "with_a_year_or_season": hits, "articles_counted_but_not_read": articles}


def ad_tags():
    runs = []
    for f in sorted(glob.glob(str(PSI / "*.json"))):
        L = json.loads(Path(f).read_bytes()).get("lighthouseResult") or {}
        audits = L.get("audits") or {}
        urls = [i.get("url", "") for i in ((audits.get("network-requests") or {}).get("details") or {}).get("items") or []]
        cookies = audits.get("third-party-cookies")
        runs.append({
            "file": Path(f).name,
            "url": L.get("finalUrl") or L.get("requestedUrl"),
            "requests": len(urls),
            "ad_requests": {k: sum(1 for u in urls if re.search(p, u, re.I)) for k, p in AD_HOSTS.items()},
            "consent_tool_requests": sum(1 for u in urls if CONSENT_TOOLS.search(u)),
            "tag_manager_containers": sorted(set(re.findall(r"googletagmanager\.com/gtm\.js\?id=(GTM-[A-Z0-9]+)", " ".join(urls)))),
            "third_party_cookies_audit_present": cookies is not None,
            "third_party_cookies_reported": len(((cookies or {}).get("details") or {}).get("items") or []),
        })
    containers = {}
    for r in runs:
        containers.setdefault(urlsplit(r["url"]).netloc, set()).update(r["tag_manager_containers"])
    return {
        "runs": len(runs),
        "runs_with_any_ad_tag": sum(1 for r in runs if any(r["ad_requests"].values())),
        "urls_with_no_ad_tag": sorted({r["url"] for r in runs if not any(r["ad_requests"].values())}),
        "runs_by_vendor": {k: sum(1 for r in runs if r["ad_requests"][k]) for k in AD_HOSTS},
        "runs_with_a_consent_tool_request": sum(1 for r in runs if r["consent_tool_requests"]),
        "containers_by_host": {k: sorted(v) for k, v in containers.items()},
        "third_party_cookies_audit": {
            "runs_with_the_audit": sum(1 for r in runs if r["third_party_cookies_audit_present"]),
            "runs_reporting_a_cookie": sum(1 for r in runs if r["third_party_cookies_reported"]),
        },
        "per_run": runs,
    }


def calculators(pages):
    return {
        "corporate_students": quoted(pages, "https://online.stevens.edu/corporate-students/", r"interactive calculator"),
        "net_price": quoted(pages, "https://www.stevens.edu/admission-aid/tuition-financial-aid/consumer-info", r"Net Price Calculator"),
    }


def op18_sample(g):
    www = sorted((p for p in g["program"] if p["body"] is not None and re.fullmatch(r"/program/[^/]+", path(p["url"]))), key=lambda p: p["url"])
    online = sorted((p for p in g["online_offer"] if p["body"] is not None), key=lambda p: p["url"])
    rows = www[::6] + online
    return [{"url": p["url"], "h1": [re.sub(r"\s+", " ", x) for x in p["h1"]], "opening": re.sub(r"\s+", " ", p["body"])[:190]} for p in rows]


def form_screens():
    """Name the saved screenshots of the request forms. What they show was read by eye; see the item evidence."""
    base = D / "checklists/ai-search-agents-batch-04-data/screens"
    forms = {"09-desktop.webp": "undergraduate request form", "10-desktop.webp": "graduate request form", "11-desktop.webp": "online request form, first step only"}
    out = {}
    for f, label in forms.items():
        read_named(base / f)
        out[f] = {"file": str(base / f), "shows": label}
    out["read_by_eye"] = {
        "undergraduate": "required fields include birthdate, permanent address and current school; a consent line above Submit points to stevens.edu/it/governance-policy-standards; the Privacy Notice link is in the footer",
        "graduate": "required fields are name, email, country of primary citizenship and degree of interest; mobile number has no required mark; no consent line beside the form; the Privacy Notice link is in the footer",
        "online": "first step asks first and last name, and says an admissions advisor will contact you shortly; a Schedule a Consultation button sits beside it; no consent line beside the first step; the Privacy Notice link is in the footer",
    }
    return out


def frontmatter(t):
    m = re.match(r"---\n(.*?)\n---", t, re.S)
    out = {}
    for line in (m.group(1) if m else "").splitlines():
        k = re.match(r"([a-z_]+):\s?(.*)$", line)
        if k:
            v = k.group(2).strip()
            if len(v) >= 2 and v[0] == v[-1] == '"':
                v = v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
            out[k.group(1)] = v
    return out


def run_state():
    state = json.loads(read_named(STATE))
    manifest = json.loads(read_named(MANIFEST))
    sheet = {i["key"]: i["sheet"] for i in manifest["items"]}
    level = {}
    for i in manifest["items"]:
        t = Path(i["path"]).read_text(encoding="utf-8")
        m = re.search(r"^\| Level \| (.*?) \|\s*$", t, re.M)
        level[i["key"]] = m.group(1) if m else ""
    rows, combo, per_sheet = [], Counter(), {}
    for i in state["unanswered"]:
        f = RUN / "Items" / i["catalog_file"]
        row = {"id": i["id"], "sheet": sheet[i["key"]], "level": level[i["key"]], "old": "To do / Not checked"}
        if f.exists():
            fm = frontmatter(f.read_text(encoding="utf-8"))
            row.update(
                status=fm.get("workbook_status", ""),
                evaluation=fm.get("evaluation", ""),
                evidence=fm.get("evidence", ""),
                notes=fm.get("client_notes", ""),
                reason=fm.get("applicability_reason", ""),
                answered=True,
            )
            key = f'{row["status"]} / {row["evaluation"]}'
        else:
            row.update(status="", evaluation="", evidence="", notes="", reason="", answered=False)
            key = "unanswered"
        combo[key] += 1
        per_sheet.setdefault(row["sheet"], Counter())[key] += 1
        rows.append(row)
    changed = [
        k for k, v in state["answered_before"].items()
        if digest((RUN / "Items" / v["file"]).read_bytes()) != v["sha256"]
    ]
    run_text = read_named(RUN / "Run.md").decode("utf-8")
    progress = re.search(r"^- Progress: (.*)$", run_text, re.M)
    dash = read_named(RUN / "Dashboard.md").decode("utf-8")
    total = re.search(r"^\| Total \|(.*)$", dash, re.M)
    no_data_ok = sum(1 for r in rows if r["evaluation"] == "Not checked" and r["notes"].startswith("no data:"))
    return {
        "items_in_scope": len(rows),
        "answered": sum(1 for r in rows if r["answered"]),
        "by_status_and_evaluation": dict(combo.most_common()),
        "no_data_notes": no_data_ok,
        "by_sheet": {k: dict(v.most_common()) for k, v in per_sheet.items()},
        "earlier_notes_checked": len(state["answered_before"]),
        "earlier_notes_changed": changed,
        "run_page_progress": progress.group(1) if progress else None,
        "dashboard_total_row": total.group(1).strip() if total else None,
        "rows": rows,
    }


def main():
    pages = load()
    g = groups(pages)
    offers = g["program"] + g["online_offer"]
    m = {
        "generated_from": "saved Project files only; see the module docstring of analyze.py",
        "groups": {k: len(v) for k, v in g.items()},
        "offer_pages_total": len(offers),
        "op08_descriptions": {"program": op08(g["program"]), "online_offer": op08(g["online_offer"])},
        "offer_h1": {
            "n": len(offers),
            "exactly_one_h1": sum(1 for p in offers if len(p["h1"]) == 1),
        },
        "offer_content": {"program": offer_content(g["program"]), "online_offer": offer_content(g["online_offer"])},
        "authors": {
            "program": authors(g["program"]),
            "online_offer": authors(g["online_offer"]),
            "news": authors(g["news"]),
            "online_blog": authors(g["online_blog"]),
        },
        "privacy_notice": {
            "url": PRIVACY,
            "parsed_characters": len(pages[PRIVACY]["body"] or ""),
            "file": pages[PRIVACY]["file"],
            "term_counts": page_terms(pages[PRIVACY], ["inquiry", "event", "enrich", "CRM", "customer relationship", "third party", "GDPR", "European", "California", "retention", "rights", "Google AdWords"]),
        },
        "accessibility_statement": {
            "url": ACCESSIBILITY,
            "parsed_characters": len(pages[ACCESSIBILITY]["body"] or ""),
            "file": pages[ACCESSIBILITY]["file"],
            "term_counts": page_terms(pages[ACCESSIBILITY], ["WCAG 2.1", "WCAG 2.2", "contact", "updated", "reviewed", "tested on"]),
        },
        "psi_accessibility": psi(),
        "home_source_signals": home_signals(),
        "offer_source": offer_source(),
        "article_source": article_source(),
        "events": events(pages),
        "surveys": surveys(pages),
        "testimonials": testimonials(pages),
        "named_employer_pages": named_employers(pages),
        "international_signals": international(pages),
        "social_directory": social_directory(),
        "description_dates": description_dates(offers, g),
        "ad_tags_in_pagespeed_runs": ad_tags(),
        "calculator_pages": calculators(pages),
        "op18_reading_sample": op18_sample(g),
        "form_screens": form_screens(),
        "comparison_urls": sorted(u for u in pages if "-vs-" in u),
        "review_platform_mentions": {
            t: sum(1 for p in pages.values() if re.search(t, p["body"] or "", re.I))
            for t in ("trustpilot", r"niche\.com", r"g2\.com")
        },
        "run_state": run_state(),
    }
    m["sources"] = SOURCES
    OUT.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in m.items() if k not in ("sources", "run_state", "psi_accessibility", "op18_reading_sample", "offer_source", "named_employer_pages", "ad_tags_in_pagespeed_runs")}, indent=1, ensure_ascii=False)[:7000])
    print("psi:", {k: v for k, v in m["psi_accessibility"].items() if k != "per_run"})
    print("run:", {k: v for k, v in m["run_state"].items() if k not in ("rows", "by_sheet")})


if __name__ == "__main__":
    main()
