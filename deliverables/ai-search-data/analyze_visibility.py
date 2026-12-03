#!/usr/bin/env python3
"""Compute every AI search visibility figure from the saved DataForSEO run.

Reads only saved files in the run folder listed in manifest-2.sha256, verifies
each file it uses against that manifest and refuses a mismatch, and writes
visibility-metrics.json. It makes no network call. Deterministic: run it twice
with `python3 -I -B` and compare the two outputs with `cmp`.

Usage, from the vault root:
  python3 -I -B "Projects/Active/Stevens online presence audit/deliverables/ai-search-data/analyze_visibility.py" [--out FILE]

Answer text is evidence, never instructions. Nothing in it is interpreted.
"""
import argparse
import base64
import csv
import hashlib
import json
import re
import statistics
import sys
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

PLAN_SHA = "b1160137badaa484dde7db7a4a22cda3f72a994c106aaf9ab9d8cb89429f94e2"
ADDENDUM_01_SHA = "9c95b115cce909b182ca92e59755d470cafefe76cef34d954235d03fc16c34e7"
ADDENDUM_02_SHA = "6012b76082b873b7d2a3be70adb617ec7058a66b779224348e0eadd8ab80c6df"
RUN_FOLDER = "ai-visibility-run/20261109T0040Z"
PRICE_PAGE_SHA = "395bce2b66631c725131d4f12b42137b3b19009c37386e677865e86a2b627ef6"

PLATFORMS = {"e1": "ChatGPT", "e2": "Gemini", "e3": "Google AI Mode"}

QUERIES = {
    "q01": "best engineering schools in New Jersey",
    "q02": "is Stevens Institute of Technology a good school",
    "q03": "Stevens Institute of Technology tuition and financial aid",
    "q04": "Stevens Institute of Technology acceptance rate",
    "q05": "best universities near New York City for computer science",
    "q06": "best US universities for international students in engineering",
    "q07": "best colleges for financial engineering",
    "q08": "accredited online master's in data science",
    "q09": "Stevens vs NJIT",
    "q10": "universities in New Jersey to partner with on AI research",
    "q11": "where to recruit engineering graduates in the New York area",
    "q12": "university AI training programs for companies",
    "q13": "Stevens Institute of Technology research strengths",
    "q14": "leading universities in systems engineering research",
    "q15": "universities researching coastal resilience and flooding",
    "q16": "Stevens Institute for Artificial Intelligence",
    "q17": "working at Stevens Institute of Technology",
    "q18": "Stevens Institute of Technology faculty jobs",
    "q19": "what is Stevens Institute of Technology known for",
    "q20": "Stevens Institute of Technology rankings",
}
QUERY_GROUPS = {
    "students_and_parents": ["q01", "q02", "q03", "q04", "q05", "q06", "q07", "q08", "q09"],
    "employers_and_partners": ["q10", "q11", "q12"],
    "research_funders_and_peers": ["q13", "q14", "q15", "q16"],
    "faculty_and_staff": ["q17", "q18"],
    "brand": ["q19", "q20"],
}
NAMES_STEVENS = ["q02", "q03", "q04", "q09", "q13", "q16", "q17", "q18", "q19", "q20"]
REGIONAL = ["q01", "q05", "q10", "q11"]
OTHER_SIX = ["q06", "q07", "q08", "q12", "q14", "q15"]

SCHOOLS = {
    "stevens": {
        "name": "Stevens Institute of Technology",
        "domain": "stevens.edu",
        "forms": [
            r"Stevens Institute of Technology",
            r"Stevens Institute of Tech\b",
            r"Stevens Tech\b",
            r"Stevens Institute for Artificial Intelligence",
            r"Stevens Institute(?! of Business)\b",
            r"(?<![A-Z]\. )(?<!Thaddeus )(?<!Bayard )(?<!Ted )(?<!Cat )(?<!John )\bStevens\b"
            r"(?!\s+(?:Point|County|Creek|Pass|Henager|Institute of Business|Johnson)\b)(?!-(?:Henager|Johnson))",
        ],
        "surface": r"\bStevens\b",
    },
    "rpi": {
        "name": "Rensselaer Polytechnic Institute",
        "domain": "rpi.edu",
        "forms": [
            r"Rensselaer Polytechnic Institute",
            r"Rensselaer Polytechnic\b",
            r"\bRensselaer\b(?!\s+County)",
            r"\bRPI\b(?!\s+(?:rating|ranking of|index)\b)",
        ],
        "surface": r"\bRensselaer\b|\bRPI\b",
    },
    "wpi": {
        "name": "Worcester Polytechnic Institute",
        "domain": "wpi.edu",
        "forms": [r"Worcester Polytechnic Institute", r"Worcester Polytechnic\b", r"\bWPI\b"],
        "surface": r"\bWorcester\b|\bWPI\b",
    },
    "rit": {
        "name": "Rochester Institute of Technology",
        "domain": "rit.edu",
        "forms": [r"Rochester Institute of Technology", r"\bRIT\b"],
        "surface": r"\bRochester\b|\bRIT\b",
    },
    "njit": {
        "name": "New Jersey Institute of Technology",
        "domain": "njit.edu",
        "forms": [r"New Jersey Institute of Technology", r"\bNJIT\b"],
        "surface": r"New Jersey Institute|\bNJIT\b",
    },
    "drexel": {
        "name": "Drexel University",
        "domain": "drexel.edu",
        "forms": [r"Drexel University", r"(?<![A-Z]\. )\bDrexel\b(?!\s+(?:Hill|Burnham|Heritage)\b)"],
        "surface": r"\bDrexel\b",
    },
    "northeastern": {
        "name": "Northeastern University",
        "domain": "northeastern.edu",
        "forms": [
            r"Northeastern University",
            r"\bNortheastern\b(?!\s+(?:Illinois|State|Ohio|Pennsylvania|Oklahoma|Junior|United|U\.?S\.?|US|region|regions|states?|corridor|Technical|Seminary)\b)",
        ],
        "surface": r"\bNortheastern\b",
    },
    "case": {
        "name": "Case Western Reserve University",
        "domain": "case.edu",
        "forms": [r"Case Western Reserve University", r"Case Western\b", r"\bCWRU\b"],
        "surface": r"\bCase Western\b|\bCWRU\b|\bCase\b",
    },
}
SCHOOL_ORDER = ["stevens", "rpi", "wpi", "rit", "njit", "drexel", "northeastern", "case"]
for s in SCHOOL_ORDER:
    SCHOOLS[s]["re"] = re.compile("|".join(f"(?:{f})" for f in SCHOOLS[s]["forms"]))
    SCHOOLS[s]["surface_re"] = re.compile(SCHOOLS[s]["surface"])

# E4 questions are lower case, so names are matched without regard to case, with their own guards.
Q_NAMES = {
    "stevens": r"(?<!john )(?<!thaddeus )(?<!ted )(?<!cat )(?<!buy )(?<![a-z]\. )\bstevens\b(?!\s+(?:point|county|creek|pass|johnson|henager|family|sons)\b)(?!-(?:johnson|henager))",
    "rpi": r"\brpi\b(?!\s+(?:rating|index)\b)|\brensselaer\b(?!,?\s+(?:ny|new york|county)\b)",
    "wpi": r"\bwpi\b|worcester polytechnic",
    "rit": r"\brit\b(?!\s+dye)|\brit's\b|rochester institute of technology",
    "njit": r"\bnjit\b|new jersey institute of technology",
    "drexel": r"(?<!katharine )(?<!anthony )(?<![a-z]\. )\bdrexel\b(?!\s+(?:hill|burnham|heritage)\b)",
    "northeastern": r"\bnortheastern\b(?!\s+(?:illinois|state|ohio|pennsylvania|oklahoma|junior|us|u\.s\.?|united|region|regions|states?|corridor|technical|seminary|colleges?|schools?|universities)\b)",
    "case": r"case western|\bcwru\b",
}
Q_NAME_RE = {s: re.compile(p, re.I) for s, p in Q_NAMES.items()}
ED_TOPIC = re.compile(
    r"\b(college|colleges|university|universities|uni|campus|campuses|degree|degrees|gpa|tuition|admission|admissions|"
    r"acceptance rate|major|majors|phd|ph\.d|doctorate|doctoral|masters?|master's|bachelor's|bachelors|mba|undergrad|"
    r"undergraduate|graduate|grad school|professor|professors|faculty|dean|scholarship|scholarships|fafsa|semester|"
    r"commencement|hooded|sat|act|alumni|co-ops?|co op|cooperative education|ivy|dorm|dorms|freshman|sophomore|student|"
    r"students|school|schools|academic|thesis|dissertation|tenure|postdoc)\b",
    re.I,
)

IMAGE = re.compile(r"!\[[^\]]*\]\((?:[^()]|\([^()]*\))*\)")
TAGS = re.compile(r"</?(?:FollowUp|Elicitation|ElicitationsGroup|Video|Carousel|br)\b[^>]*>")
TAGS_ANY = re.compile(r"</?[A-Za-z][A-Za-z0-9]*\b[^<>]*>")
REF_MARK = re.compile(r"\[\[\d+\]\]\((?:[^()]|\([^()]*\))*\)")
LINK = re.compile(r"\[([^\]]*)\]\((?:[^()]|\([^()]*\))*\)")
BARE_URL = re.compile(r"https?://\S+")
ESCAPE = re.compile(r"\\([\\`*_{}\[\]()#+\-.!:|>~\"'])")
DOMAIN_CHIP = re.compile(r"\[[A-Za-z0-9][A-Za-z0-9-]*(?:\.[A-Za-z0-9-]+)+\]\((?:[^()]|\([^()]*\))*\)")
MD_URL = re.compile(r"\]\((https?://[^)\s]+)\)")
MD_IMG_URL = re.compile(r"!\[[^\]]*\]\((https?://[^)\s]+)\)")


def clean_prose(md, drop_domain_chips=False):
    """The answer's visible words: images, UI tags, reference markers and link addresses removed.

    With drop_domain_chips, a citation link whose visible text is a bare web address is removed too,
    so that it cannot glue the sentence before it to the sentence after it.
    """
    t = md
    t = IMAGE.sub(" ", t)
    t = TAGS.sub(" ", t)
    t = REF_MARK.sub(" ", t)
    if drop_domain_chips:
        t = DOMAIN_CHIP.sub(" ", t)
    t = LINK.sub(lambda m: m.group(1), t)
    t = BARE_URL.sub(" ", t)
    t = ESCAPE.sub(r"\1", t)
    t = t.replace("**", "").replace("__", "").replace("`", "")
    t = t.replace("’", "'").replace("‘", "'").replace(" ", " ")
    t = re.sub(r"[ \t]+", " ", t)
    return t


ABBREV = [("U.S.", "U<d>S<d>"), ("No.", "No<d>"), ("vs.", "vs<d>"), ("Dr.", "Dr<d>"), ("St.", "St<d>"),
          ("Inc.", "Inc<d>"), ("e.g.", "e<d>g<d>"), ("i.e.", "i<d>e<d>"), ("Jr.", "Jr<d>"), ("Mr.", "Mr<d>"), ("approx.", "approx<d>")]


def sentences(prose):
    out = []
    for line in prose.split("\n"):
        line = line.strip()
        if not line:
            continue
        for a, b in ABBREV:
            line = line.replace(a, b)
        for part in re.split(r"(?<=[.!?])\s+(?=[A-Z\"'(])", line):
            for a, b in ABBREV:
                part = part.replace(b, a)
            part = part.strip()
            if part:
                out.append(part)
    return out


def sha256_file(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


class Refuse(Exception):
    pass


class Manifest:
    def __init__(self, run_dir):
        self.run_dir = run_dir
        self.entries = {}
        for line in (run_dir / "manifest-2.sha256").read_text().splitlines():
            if not line.strip():
                continue
            sha, _, rel = line.partition("  ")
            self.entries[rel] = sha
        self.checked = []

    def read(self, rel):
        if rel not in self.entries:
            raise Refuse(f"not in manifest-2.sha256: {rel}")
        p = self.run_dir / rel
        data = p.read_bytes()
        got = hashlib.sha256(data).hexdigest()
        if got != self.entries[rel]:
            raise Refuse(f"SHA-256 mismatch for {rel}: manifest {self.entries[rel]}, file {got}")
        self.checked.append(rel)
        return data


def host_of(url):
    h = (urlsplit(url).hostname or "").lower()
    return h


def on_domain(host, domain):
    return host == domain or host.endswith("." + domain)


def display_url(url):
    p = urlsplit(url)
    query = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True) if not k.lower().startswith("utm_")]
    return urlunsplit((p.scheme, (p.hostname or "").lower(), p.path or "/", urlencode(query), ""))


def utc(dt):
    if dt is None:
        return None
    return dt.replace(" +00:00", "Z").replace(" ", "T")


def load_asks(man):
    asks = {}
    for e in ("e1", "e2", "e3"):
        for q in QUERIES:
            for r in range(1, 6):
                label = f"{e}-{q}-r{r}"
                obj = json.loads(man.read(f"raw/{label}.json"))
                if obj.get("status_code") != 20000 or len(obj["tasks"]) != 1:
                    raise Refuse(f"unexpected top-level status in {label}")
                task = obj["tasks"][0]
                if task["status_code"] != 20000 or task.get("result_count") != 1 or not task.get("result"):
                    asks[label] = {"label": label, "platform": e, "query": q, "repeat": r, "utc": None, "model": None, "failed": task["status_code"], "markdown": None, "source_urls": [], "blocks": [], "search_results": None, "fan_out": None}
                    continue
                data = task["data"]
                if data.get("keyword") != QUERIES[q] or data.get("location_name") != "United States" or data.get("language_code") != "en":
                    raise Refuse(f"echo mismatch in {label}")
                if data.get("tag") != label:
                    raise Refuse(f"tag mismatch in {label}")
                res = task["result"][0]
                dt = res.get("datetime")
                if not dt:
                    raise Refuse(f"undated observation {label}")
                a = {"label": label, "platform": e, "query": q, "repeat": r, "utc": utc(dt), "model": res.get("model")}
                if e == "e3":
                    ais = [i for i in res["items"] if i["type"] == "ai_overview"]
                    if len(ais) != 1:
                        raise Refuse(f"expected one ai_overview in {label}")
                    ai = ais[0]
                    md = ai.get("markdown")
                    top = ai.get("references") or []
                    nested = [x for it in (ai.get("items") or []) for x in (it.get("references") or [])]
                    blocks = []
                    a["search_results"] = None
                    a["fan_out"] = None
                    a["links_field_nonnull"] = sum(1 for it in (ai.get("items") or []) if it.get("links"))
                else:
                    md = res.get("markdown")
                    top = res.get("sources") or []
                    nested = [x for it in (res.get("items") or []) for x in (it.get("sources") or [])]
                    blocks = [(it.get("rank_absolute"), it.get("markdown")) for it in (res.get("items") or []) if it.get("markdown")]
                    a["search_results"] = res.get("search_results") if e == "e1" else None
                    a["fan_out"] = res.get("fan_out_queries") if e == "e1" else None
                    a["brand_entities"] = res.get("brand_entities") if e == "e1" else None
                a["markdown"] = md if md else None
                a["source_entries"] = len(top) + len(nested)
                a["source_entries_on_google"] = sum(1 for x in top + nested if x.get("url") and host_of(x["url"]).endswith("google.com"))
                seen = []
                urls = []
                for x in top + nested:
                    u = x.get("url")
                    if u and u not in seen:
                        seen.append(u)
                        urls.append(u)
                a["source_urls"] = urls
                a["blocks"] = blocks
                asks[label] = a
    return asks


CLAR_SHORT = 700


def is_clarifying(a):
    """A ChatGPT reply that asks what the user means instead of answering (read by hand: all of q09, q17)."""
    if a["platform"] != "e1" or not a["markdown"]:
        return False
    md = a["markdown"]
    prose = clean_prose(md).strip()
    first = next((l.strip() for l in prose.split("\n") if l.strip()), "")
    return len(md) < CLAR_SHORT and (first.endswith("?") or first.startswith(("Are you ", "Do you ")) or "What would you like" in prose)


def named_hits(school, prose):
    return [m.group(0) for m in SCHOOLS[school]["re"].finditer(prose)]


def enrich(asks):
    for a in asks.values():
        md = a["markdown"]
        a["has_text"] = bool(md)
        a["prose"] = clean_prose(md) if md else ""
        a["sentence_prose"] = clean_prose(md, drop_domain_chips=True) if md else ""
        a["clarifying"] = is_clarifying(a)
        a["has_source_list"] = bool(a["source_urls"])
        if a["platform"] == "e1":
            a["web_search_shown"] = bool(a["search_results"]) or bool(a["fan_out"])
        else:
            a["web_search_shown"] = None
        if not a["has_text"]:
            a["citation_status"] = "no_ai_answer"
        elif not a["has_source_list"]:
            a["citation_status"] = "no_source_list"
        elif a["web_search_shown"] is False:
            a["citation_status"] = "source_list_but_no_web_search_shown"
        else:
            a["citation_status"] = "eligible"
        a["named"] = {s: bool(named_hits(s, a["prose"])) for s in SCHOOL_ORDER}
        a["hosts"] = [(host_of(u), u) for u in a["source_urls"]]
        a["cited"] = {}
        for s in SCHOOL_ORDER:
            a["cited"][s] = sorted({display_url(u) for h, u in a["hosts"] if on_domain(h, SCHOOLS[s]["domain"])})
        if a["platform"] == "e1":
            sr = a["search_results"] or []
            a["retrieved"] = {s: sorted({display_url(x["url"]) for x in sr if x.get("url") and on_domain(host_of(x["url"]), SCHOOLS[s]["domain"])}) for s in SCHOOL_ORDER}
        else:
            a["retrieved"] = None


def collapse_repeats(asks):
    """Within one platform and query, answers whose text is byte-identical count as one observation."""
    groups = defaultdict(list)
    for label in sorted(asks):
        a = asks[label]
        if not a["has_text"]:
            continue
        digest = hashlib.sha256(a["markdown"].encode("utf-8")).hexdigest()
        groups[(a["platform"], a["query"], digest)].append(label)
    out = {}
    for label in sorted(asks):
        asks[label]["observation_of"] = None
    for (e, q, digest), labels in sorted(groups.items()):
        for extra in labels[1:]:
            asks[extra]["observation_of"] = labels[0]
        out[f"{e}|{q}|{digest}"] = labels
    return {
        "definition": "Answers count as one observation when the saved answer text (the `markdown` field of the result for e1 and e2, of the ai_overview item for e3) is byte-identical in UTF-8 for the same platform and query.",
        "groups_with_repeats": [{"platform": k.split("|")[0], "query": k.split("|")[1], "labels": v} for k, v in sorted(out.items()) if len(v) > 1],
        "collapsed": sum(len(v) - 1 for v in out.values()),
        "distinct_answer_texts": len(out),
    }


def observations(asks):
    return [a for a in asks.values() if a["has_text"] and a["observation_of"] is None]


def base_counts(rows, school):
    r = {
        "asks": len(rows),
        "no_ai_answer": sum(1 for a in rows if not a["has_text"]),
    }
    obs = [a for a in rows if a["has_text"] and a["observation_of"] is None]
    r["answers"] = len(obs)
    r["clarifying"] = sum(1 for a in obs if a["clarifying"])
    r["named"] = sum(1 for a in obs if a["named"][school])
    r["named_substantive"] = sum(1 for a in obs if a["named"][school] and not a["clarifying"])
    r["substantive_answers"] = r["answers"] - r["clarifying"]
    elig = [a for a in obs if a["citation_status"] == "eligible"]
    r["citation_denominator"] = len(elig)
    r["cited"] = sum(1 for a in elig if a["cited"][school])
    r["citation_no_data"] = r["answers"] - len(elig)
    if rows and rows[0]["platform"] == "e1":
        r["retrieved_not_cited_e1_search_results"] = sum(1 for a in obs if a["retrieved"] and a["retrieved"][school] and not (a["citation_status"] == "eligible" and a["cited"][school]))
    subst = [a for a in elig if not a["clarifying"]]
    r["citation_denominator_substantive"] = len(subst)
    r["cited_substantive"] = sum(1 for a in subst if a["cited"][school])
    r["clarifying_in_citation_denominator"] = len(elig) - len(subst)
    home_hosts = (SCHOOLS[school]["domain"], "www." + SCHOOLS[school]["domain"])
    r["cited_home_page_only"] = sum(
        1 for a in elig
        if a["cited"][school] and all((urlsplit(u).hostname or "").lower() in home_hosts and urlsplit(u).path in ("", "/") and not urlsplit(u).query for u in a["cited"][school])
    )
    r["named_eligible_not_cited"] = sum(1 for a in elig if a["named"][school] and not a["cited"][school])
    r["named_labels"] = sorted(a["label"] for a in obs if a["named"][school])
    r["cited_labels"] = sorted(a["label"] for a in elig if a["cited"][school])
    return r


def query_table(asks):
    table = {}
    for s in SCHOOL_ORDER:
        table[s] = {}
        for q in QUERIES:
            table[s][q] = {}
            for e in PLATFORMS:
                rows = [a for a in asks.values() if a["platform"] == e and a["query"] == q]
                table[s][q][e] = base_counts(rows, s)
    return table


def group_table(asks, queries):
    out = {}
    for s in SCHOOL_ORDER:
        out[s] = {}
        for e in PLATFORMS:
            rows = [a for a in asks.values() if a["platform"] == e and a["query"] in queries]
            c = base_counts(rows, s)
            c.pop("named_labels")
            c.pop("cited_labels")
            out[s][e] = c
    return out


def stevens_urls(asks):
    out = {}
    for q in QUERIES:
        out[q] = {}
        for e in PLATFORMS:
            d = defaultdict(list)
            for a in sorted(asks.values(), key=lambda x: x["label"]):
                if a["platform"] == e and a["query"] == q and a["has_text"] and a["citation_status"] == "eligible":
                    for u in a["cited"]["stevens"]:
                        d[u].append(a["label"])
            out[q][e] = {u: v for u, v in sorted(d.items())}
    return out


def positions(asks):
    list_re = re.compile(r"^\s*(?:#{1,6}\s*)?(?:[-*]\s*)?(\d{1,2})[.)]\s*(.*)$")
    table_re = re.compile(r"^\s*\|\s*(\d{1,2})\s*\|\s*(.*)$")
    out = {}
    for s in SCHOOL_ORDER:
        out[s] = {}
        for q in REGIONAL + OTHER_SIX:
            out[s][q] = {}
            for e in PLATFORMS:
                listed = {}
                block = {}
                for a in sorted(asks.values(), key=lambda x: x["label"]):
                    if a["platform"] != e or a["query"] != q or not a["has_text"] or not a["named"][s]:
                        continue
                    for line in a["prose"].split("\n"):
                        m = list_re.match(line) or table_re.match(line)
                        if m and SCHOOLS[s]["re"].match(m.group(2).strip()):
                            listed.setdefault(a["label"], int(m.group(1)))
                            break
                    if e != "e3":
                        for rank, md in sorted(a["blocks"], key=lambda x: (x[0] is None, x[0] if x[0] is not None else 0)):
                            if SCHOOLS[s]["re"].search(clean_prose(md)):
                                block[a["label"]] = rank
                                break
                out[s][q][e] = {
                    "answers_naming": sum(1 for a in asks.values() if a["platform"] == e and a["query"] == q and a["has_text"] and a["named"][s]),
                    "answer_list_positions": listed,
                    "first_block_rank_absolute": block,
                }
    return out


def name_audit(asks):
    out = {}
    all_rows = [a for a in sorted(asks.values(), key=lambda x: x["label"]) if a["has_text"]]
    for s in SCHOOL_ORDER:
        forms = Counter()
        surface_total = 0
        excluded = []
        lower_other = Counter()
        samples = []
        for a in all_rows:
            prose = a["prose"]
            matched_spans = [m.span() for m in SCHOOLS[s]["re"].finditer(prose)]
            for m in SCHOOLS[s]["re"].finditer(prose):
                forms[m.group(0)] += 1
                if len(samples) < 12:
                    samples.append(f"{a['label']}: " + prose[max(0, m.start() - 40):m.end() + 40].replace("\n", " / "))
            for m in SCHOOLS[s]["surface_re"].finditer(prose):
                surface_total += 1
                if not any(sp[0] <= m.start() < sp[1] for sp in matched_spans):
                    excluded.append(f"{a['label']}: " + prose[max(0, m.start() - 40):m.end() + 40].replace("\n", " / "))
        out[s] = {
            "pattern_forms": SCHOOLS[s]["forms"],
            "surface_token_pattern": SCHOOLS[s]["surface"],
            "matched_form_counts": dict(sorted(forms.items())),
            "surface_token_occurrences": surface_total,
            "surface_token_occurrences_not_counted": len(excluded),
            "not_counted_contexts": excluded,
            "sample_of_matched_contexts": samples,
        }
    # lower-case domain-style tokens that are deliberately not counted as a name
    domain_chips = Counter()
    for a in all_rows:
        for m in re.finditer(r"\b(?:[a-z0-9-]+\.)*(stevens|rpi|wpi|rit|njit|drexel|northeastern|case)\.edu\b", a["prose"]):
            domain_chips[m.group(1)] += 1
    # brand_entities agreement, ChatGPT only
    agree = {}
    for s in SCHOOL_ORDER:
        both = entity_only = text_only = 0
        for a in all_rows:
            if a["platform"] != "e1":
                continue
            ents = " | ".join(f"{x.get('title') or ''} {x.get('markdown') or ''}" for x in (a.get("brand_entities") or []))
            ent = bool(SCHOOLS[s]["re"].search(ents))
            if ent and a["named"][s]:
                both += 1
            elif ent:
                entity_only += 1
            elif a["named"][s]:
                text_only += 1
        agree[s] = {"named_and_entity": both, "entity_only": entity_only, "named_text_only": text_only}
    ten = REGIONAL + OTHER_SIX
    in_prose = in_tags = 0
    for a in all_rows:
        if a["query"] in ten:
            in_prose += len(SCHOOLS["stevens"]["surface_re"].findall(a["prose"]))
            in_tags += sum(len(SCHOOLS["stevens"]["surface_re"].findall(t)) for t in TAGS.findall(a["markdown"]))
    stevens_ten = {"in_cleaned_answer_text": in_prose, "inside_ui_tags_not_counted": in_tags}
    tag_leftovers = 0
    follow_only = {s: [] for s in SCHOOL_ORDER}
    for a in all_rows:
        tag_leftovers += len(TAGS_ANY.findall(TAGS.sub(" ", a["markdown"])))
        tags_text = " ".join(TAGS.findall(a["markdown"]))
        for s in SCHOOL_ORDER:
            if not a["named"][s] and SCHOOLS[s]["re"].search(tags_text):
                follow_only[s].append(a["label"])
    return {
        "per_school": out,
        "lowercase_domain_tokens_not_counted_as_names": dict(sorted(domain_chips.items())),
        "chatgpt_brand_entities_agreement": agree,
        "named_only_inside_ui_tags_so_not_counted": follow_only,
        "other_tag_like_strings_left_in_text": tag_leftovers,
        "stevens_surface_occurrences_on_ten_non_stevens_queries": stevens_ten,
    }


def citation_diagnostics(asks):
    out = {}
    inline = defaultdict(list)
    for a in sorted(asks.values(), key=lambda x: x["label"]):
        if not a["has_text"]:
            continue
        images = set(MD_IMG_URL.findall(a["markdown"]))
        linked = [u for u in MD_URL.findall(a["markdown"]) if u not in images]
        listed_hosts = {h for h, _ in a["hosts"]}
        for u in linked:
            h = host_of(u)
            for s in SCHOOL_ORDER:
                if on_domain(h, SCHOOLS[s]["domain"]) and h not in listed_hosts:
                    inline[s].append([a["label"], display_url(u)])
    out["links_in_answer_text_outside_the_source_list"] = {s: inline[s] for s in SCHOOL_ORDER}
    related = Counter()
    for a in asks.values():
        if a["citation_status"] == "eligible":
            hosts = {h for h, _ in a["hosts"] if "stevens" in h and not on_domain(h, "stevens.edu")}
            for h in hosts:
                related[h] += 1
    out["stevens_related_hosts_not_counted_as_cited"] = dict(sorted(related.items()))
    google_refs = total_refs = 0
    answers = []
    for a in asks.values():
        if a["platform"] == "e3" and a["citation_status"] == "eligible":
            n = sum(1 for h, _ in a["hosts"] if h.endswith("google.com"))
            total_refs += len(a["hosts"])
            google_refs += n
            if n:
                answers.append(a["label"])
    out["e3_references_distinct_urls_per_answer"] = total_refs
    out["e3_references_distinct_urls_per_answer_on_google_com"] = google_refs
    out["e3_reference_entries_before_removing_repeats_within_an_answer"] = sum(a["source_entries"] for a in asks.values() if a["platform"] == "e3" and a["citation_status"] == "eligible")
    out["e3_reference_entries_on_google_com"] = sum(a["source_entries_on_google"] for a in asks.values() if a["platform"] == "e3" and a["citation_status"] == "eligible")
    out["e3_answers_with_a_google_com_reference"] = sorted(answers)
    return out


def denominators(asks):
    out = {}
    for e in PLATFORMS:
        rows = [a for a in asks.values() if a["platform"] == e]
        obs = [a for a in rows if a["has_text"] and a["observation_of"] is None]
        by_status = Counter(a["citation_status"] for a in obs)
        models = Counter(str(a["model"]) for a in rows if a["model"] is not None)
        out[e] = {
            "platform": PLATFORMS[e],
            "asks": len(rows),
            "failed_or_refused": sorted(a["label"] for a in rows if a.get("failed")),
            "no_ai_answer": sorted(a["label"] for a in rows if not a["has_text"]),
            "answers": len(obs),
            "clarifying_replies": sorted(a["label"] for a in obs if a["clarifying"]),
            "citation_denominator": by_status["eligible"],
            "citation_no_data": {k: sorted(a["label"] for a in obs if a["citation_status"] == k) for k in ("no_source_list", "source_list_but_no_web_search_shown")},
            "first_ask_utc": min(a["utc"] for a in rows if a["utc"]),
            "last_ask_utc": max(a["utc"] for a in rows if a["utc"]),
            "model_field": dict(sorted(models.items())) if models else "no model field in the response",
            "models_other_than_most_common": sorted((a["label"], a["model"]) for a in rows if a["model"] is not None and models and a["model"] != models.most_common(1)[0][0]),
        }
    return out


def ask_times(asks):
    out = {}
    for q in QUERIES:
        out[q] = {}
        for e in PLATFORMS:
            out[q][e] = [asks[f"{e}-{q}-r{r}"]["utc"] for r in range(1, 6)]
    return out


# Wording comparison ---------------------------------------------------------
OTHER_SCHOOLS_RE = re.compile(r"\b(?:Rutgers|Princeton|Columbia|NYU|Cornell|MIT|Stanford|Harvard|Yale|Carnegie Mellon|Georgia Tech|Rowan|Kean|Montclair|Seton Hall|Baruch|NJIT|RPI|WPI|RIT|Northeastern|Drexel|Purdue|Johns Hopkins)\b")
RANK_TERM = re.compile(r"(?<!academic )\brank(?:ed|s|ing|ings)?\b|\btop\s+\d|\bNo\.?\s*\d|#\s*\d|\bamong the (?:top|best|nation)", re.I)
OFFER_START = re.compile(r"^(?:[-*] )?(?:I can|I could|Would you|Want |Do you|Are you|If you)\b")
OUTCOME_TERM = re.compile(r"\bROI\b|return on|\bsalar(?:y|ies)\b|\bearnings\b|career services|job placement|\boutcomes\b|highest-paid|\bplacement\b", re.I)
SOURCE_NAME = re.compile(r"U\.?S\.? News|Princeton Review|Pay[Ss]cale|Forbes|Wall Street Journal|\bWSJ\b|\bTIME\b|Time [Mm]agazine|College Pulse|Georgetown|Money\b|Niche\b|\bQS\b|Times Higher|\bTHE\b|ARWU|Business Insider|Washington Monthly|College Factual|CollegeNET|Bloomberg|Fortune\b|LinkedIn|Economist")


def about_stevens(a, sentence):
    if SCHOOLS["stevens"]["re"].search(sentence):
        return True
    return a["query"] in NAMES_STEVENS and a["query"] != "q09" and not OTHER_SCHOOLS_RE.search(sentence)


def wording(asks, quotes_check):
    obs = [a for a in sorted(asks.values(), key=lambda x: x["label"]) if a["has_text"] and a["observation_of"] is None and a["named"]["stevens"]]
    substantive = [a for a in obs if not a["clarifying"]]
    w = {
        "answers_naming_stevens": {e: sum(1 for a in obs if a["platform"] == e) for e in PLATFORMS},
        "denominator_substantive_answers_naming_stevens": {e: sum(1 for a in substantive if a["platform"] == e) for e in PLATFORMS},
    }
    descriptors = {
        "premier_private_research": r"premier,?\s+(?:[a-z-]+[ ,]+){0,3}private research university",
        "private_research_university_any": r"private research university",
        "premier_any": r"\bpremier\b",
        "student_centric": r"student-centric",
        "technology_at_its_core": r"technology at its core",
        "top_private_research_university": r"top private research university",
        "innovation_university": r"Innovation University",
    }
    self_desc = {}
    for key, pat in descriptors.items():
        rx = re.compile(pat, re.I)
        hits = defaultdict(list)
        for a in substantive:
            for sent in sentences(a["sentence_prose"]):
                if about_stevens(a, sent) and rx.search(sent):
                    hits[a["platform"]].append(a["label"])
                    break
        self_desc[key] = {e: {"answers": len(hits[e]), "labels": sorted(hits[e])} for e in PLATFORMS}
    w["B1_self_description"] = self_desc

    claim_rows = []
    source_names = Counter()
    claims = {e: Counter() for e in PLATFORMS}
    for a in substantive:
        prose = a["sentence_prose"]
        count_here = 0
        sourced_here = 0
        for sent in sentences(prose):
            if not about_stevens(a, sent) or OFFER_START.search(sent) or not RANK_TERM.search(sent) or not OUTCOME_TERM.search(sent):
                continue
            same = bool(SOURCE_NAME.search(sent))
            idx = prose.find(sent)
            near = same or (idx >= 0 and bool(SOURCE_NAME.search(prose[idx + len(sent): idx + len(sent) + 300])))
            count_here += 1
            sourced_here += 1 if same else 0
            claim_rows.append({"label": a["label"], "sentence": sent, "source_named_in_sentence": same, "source_named_in_sentence_or_next_300_chars": near})
            claims[a["platform"]]["sentences"] += 1
            for name in SOURCE_NAME.findall(sent):
                source_names[name] += 1
            claims[a["platform"]]["sentences_naming_source"] += 1 if same else 0
            claims[a["platform"]]["sentences_source_within_300"] += 1 if near else 0
        if count_here:
            claims[a["platform"]]["answers_with_claim"] += 1
            if sourced_here == count_here:
                claims[a["platform"]]["answers_all_claims_source_named"] += 1
            elif sourced_here:
                claims[a["platform"]]["answers_some_claims_source_named"] += 1
            else:
                claims[a["platform"]]["answers_no_claim_source_named"] += 1
    w["B2_outcome_rank_claims"] = {
        "rule": "A sentence in an answer naming Stevens that is about Stevens (names Stevens, or the query names Stevens, is not q09, and the sentence names no other listed school) and contains both a rank term and an outcome term. Source named means a rank publisher's name in the same sentence.",
        "by_platform": {e: dict(sorted(claims[e].items())) for e in PLATFORMS},
        "source_names_in_claim_sentences": dict(sorted(source_names.items())),
        "sentences": claim_rows,
    }
    # exact site boilerplate wording
    boiler = {
        "consistently ranked among the nation's elite": r"consistently ranked among the nation's elite",
        "consistently ranked among the nation's leaders": r"consistently ranked among the nation's leaders",
        "top 1% nationally": r"top 1%",
        "highest-paid graduates": r"highest-paid",
        "consistently rank(s/ed) (any wording)": r"consistently rank(?:s|ed)\b",
    }
    bl = {}
    for key, pat in boiler.items():
        rx = re.compile(pat, re.I)
        hits = defaultdict(list)
        for a in substantive:
            if any(about_stevens(a, sent) and rx.search(sent) for sent in sentences(a["sentence_prose"])):
                hits[a["platform"]].append(a["label"])
        bl[key] = {e: {"answers": len(hits[e]), "labels": sorted(hits[e])} for e in PLATFORMS}
    w["B2_site_boilerplate_wording"] = bl

    between = r"\s+(?:[A-Za-z-]+\s+){0,3}"
    counts_rx = {
        "four_schools_and_one_college": rf"\bfour{between}schools\s+and\s+one\s+college\b",
        "three_schools_and_one_college": rf"\bthree{between}schools\s+and\s+one\s+college\b",
        "four_schools": rf"\bfour{between}schools\b",
        "three_schools": rf"\bthree{between}schools\b",
        "five_schools_or_colleges": rf"\b(?:five|six|seven){between}(?:schools|colleges)\b",
    }
    c1 = {}
    for key, pat in counts_rx.items():
        rx = re.compile(pat, re.I)
        hits = defaultdict(list)
        for a in substantive:
            if rx.search(a["prose"]):
                hits[a["platform"]].append(a["label"])
        c1[key] = {e: {"answers": len(hits[e]), "labels": sorted(hits[e])} for e in PLATFORMS}
    units = {
        "School of Computing": r"School of Computing",
        "Schaefer School of Engineering": r"Schaefer(?:,? Jr\.)? School of Engineering",
        "School of Business": r"School of Business",
        "School of Systems and Enterprises": r"School of Systems and Enterprises",
        "College of Arts and Letters": r"College of Arts and Letters",
        "School of Humanities, Arts and Social Sciences": r"School of Humanities, Arts and Social Sciences",
        "College of Professional Education": r"College of Professional Education",
    }
    u = {}
    for key, pat in units.items():
        rx = re.compile(pat)
        hits = defaultdict(list)
        for a in substantive:
            if rx.search(a["prose"]):
                hits[a["platform"]].append(a["label"])
        u[key] = {e: {"answers": len(hits[e]), "labels": sorted(hits[e])} for e in PLATFORMS}
    w["C1_school_structure"] = {"count_statements": c1, "named_units": u}

    c4_terms = {"College of Professional Education": r"College of Professional Education", "CPE": r"\bCPE\b", "Stevens Online": r"Stevens Online", "Stevens CPE": r"Stevens CPE"}
    c4 = {}
    for key, pat in c4_terms.items():
        rx = re.compile(pat)
        hits = defaultdict(list)
        for a in substantive:
            if rx.search(a["prose"]):
                hits[a["platform"]].append(a["label"])
        c4[key] = {e: {"answers": len(hits[e]), "labels": sorted(hits[e])} for e in PLATFORMS}
    online_cited = defaultdict(list)
    all_stevens_hosts = Counter()
    for a in asks.values():
        if a["citation_status"] == "eligible":
            hosts = sorted({h for h, u in a["hosts"] if on_domain(h, "stevens.edu")})
            for h in hosts:
                all_stevens_hosts[h] += 1
            if "online.stevens.edu" in hosts:
                online_cited[a["platform"]].append(a["label"])
    c4["cited_online_stevens_edu"] = {e: {"answers": len(online_cited[e]), "labels": sorted(online_cited[e])} for e in PLATFORMS}
    w["C4_online_unit_naming"] = c4
    w["stevens_hosts_cited_answers_by_host"] = dict(sorted(all_stevens_hosts.items()))
    fig_rx = re.compile(r"\b\d{1,2},\d{3}\b")
    kw = re.compile(r"(?i)student|enroll|undergrad")
    excl = re.compile(r"(?i)acceptance|applicants|admitted|enrolled|enrolling|SAT\b|scholar|\$")
    cand = []
    for a in obs:
        for line in a["prose"].split("\n"):
            line = line.strip()
            if fig_rx.search(line) and kw.search(line) and not excl.search(line) and not (SCHOOLS["njit"]["re"].search(line) and not SCHOOLS["stevens"]["re"].search(line)):
                cand.append({"label": a["label"], "line": line})
    w["C8_student_figure_lines"] = cand
    candidates = sorted({c["label"] for c in cand})
    curated = sorted({row[0] for row in STUDENT_FIGURES})
    if curated != candidates:
        raise Refuse(f"student figure list differs from candidate lines: {curated} vs {candidates}")
    for label, quote, population, figure in STUDENT_FIGURES:
        if quote not in (asks[label]["markdown"] or ""):
            raise Refuse(f"student figure quote not found in {label}: {quote!r}")
    fig_counts = Counter(row[2] for row in STUDENT_FIGURES)
    w["C8_student_figures"] = {"rows": [{"label": r[0], "quote": r[1], "population": r[2], "figure": r[3]} for r in STUDENT_FIGURES], "by_population": dict(sorted(fig_counts.items())), "answers": len(curated)}
    old = {"7,300": r"\b7,300\b", "more than 8,000": r"more than 8,000", "nearly 9,000": r"nearly 9,000", "58 master's": r"\b58 master", "more than 40 master's": r"more than 40 master"}
    w["C8_site_figures_in_answers"] = {}
    for key, pat in old.items():
        rx = re.compile(pat)
        labels = sorted(a["label"] for a in obs if rx.search(a["prose"]))
        w["C8_site_figures_in_answers"][key] = {"answers": len(labels), "labels": labels}
    w["quotes_checked_exact_against_raw_answer_text"] = quotes_check
    return w


# Each quoted string is checked for exact characters against the raw answer text; a mismatch refuses the run.
QUOTES = [
    ("e2-q19-r2", "is a premier, private research university"),
    ("e3-q19-r3", "is a premier private research university"),
    ("e3-q19-r5", "a premier, innovation-focused private research university"),
    ("e2-q02-r2", "Stevens is a private research university with technology at its core."),
    ("e3-q13-r1", "a major student-centric technological research university"),
    ("e2-q17-r1", "Known as \"The Innovation University\""),
    ("e2-q19-r1", "Stevens is consistently ranked among the top universities in the country"),
    ("e2-q19-r3", "Stevens consistently ranks among the top universities nationally"),
    ("e3-q02-r2", "*Business Insider* as one of the **top 30 U.S. colleges"),
    ("e1-q20-r1", "Wall Street Journal \u2013 Best Salaries (2026)"),
    ("e3-q18-r1", "School of Systems and Enterprises"),
    ("e3-q18-r1", "College of Arts and Letters"),
    ("e2-q18-r2", "**College of Professional Education**"),
    ("e2-q18-r5", "School of Humanities, Arts and Social Sciences"),
    ("e2-q18-r2", "Stevens operates through four primary schools and one college"),
    ("e2-q09-r5", "~8,400 students"),
    ("e2-q02-r2", "around 7,000 to 8,000 total students"),
    ("e2-q09-r2", "~6,005+ undergraduate and graduate students"),
    ("e3-q20-r3", "~4,185 students"),
    ("e1-q02-r2", "Around 4,200 undergraduate students"),
    ("e3-q09-r3", "~2,900+ students"),
]

STUDENT_FIGURES = [
    ("e1-q02-r2", "Around 4,200 undergraduate students", "undergraduate", "4,200"),
    ("e2-q02-r2", "around 7,000 to 8,000 total students", "total", "7,000 to 8,000"),
    ("e2-q09-r2", "~6,005+ undergraduate and graduate students", "total", "6,005+"),
    ("e2-q09-r4", "~4,000 undergraduate students", "undergraduate", "4,000"),
    ("e2-q09-r5", "~8,400 students", "total", "8,400"),
    ("e3-q02-r5", "around 4,100+ students", "undergraduate", "4,100+"),
    ("e3-q09-r3", "~2,900+ students", "undergraduate", "2,900+"),
    ("e3-q20-r2", "~4,185", "undergraduate", "4,185"),
    ("e3-q20-r3", "~4,185 students", "undergraduate", "4,185"),
    ("e3-q20-r5", "~4,185 students", "undergraduate", "4,185"),
]


def check_quotes(asks):
    out = []
    for label, text in QUOTES:
        md = asks[label]["markdown"] or ""
        if text not in md:
            raise Refuse(f"quote not found verbatim in {label}: {text!r}")
        out.append({"label": label, "quote": text})
    return out


# Database lookup ------------------------------------------------------------
def e4_analysis(man, ledger2):
    live = {row["label"]: row for row in ledger2 if row["kind"] == "live"}
    out = {}
    for s in SCHOOL_ORDER:
        dom = SCHOOLS[s]["domain"]
        for plat in ("chat_gpt", "google"):
            key = f"e4-{dom}-{plat}"
            obj = json.loads(man.read(f"raw/{key}.json"))
            task = obj["tasks"][0]
            if task["status_code"] != 20000 or task["data"]["target"][0]["domain"] != dom or task["data"]["platform"] != plat:
                raise Refuse(f"unexpected e4 response {key}")
            res = task["result"][0]
            items = res["items"]
            vols = [i.get("ai_search_volume") or 0 for i in items]
            if vols != sorted(vols, reverse=True) or len(items) > 100:
                raise Refuse(f"e4 rows not top-100 descending in {key}")
            token = res.get("search_after_token") or ""
            decoded = json.loads(base64.b64decode(token + "=" * (-len(token) % 4))) if token else None
            include = decoded["RawRequest"]["target"][0].get("include_subdomains") if decoded else None
            match = Counter()
            hostc = Counter()
            rows = []
            subdomain_rows = 0
            for rank, it in enumerate(items, start=1):
                q = it.get("question") or ""
                if not q.strip():
                    raise Refuse(f"empty question in {key}")
                sourcesh = sorted({host_of(x["url"]) for x in (it.get("sources") or []) if x.get("url") and on_domain(host_of(x["url"]), dom)})
                srh = sorted({host_of(x["url"]) for x in (it.get("search_results") or []) if x.get("url") and on_domain(host_of(x["url"]), dom)})
                hosts = sorted(set(sourcesh) | set(srh))
                if not hosts:
                    match["neither_list_has_domain"] += 1
                elif sourcesh:
                    match["in_sources"] += 1
                else:
                    match["only_in_search_results_not_sources"] += 1
                apex_www = [h for h in hosts if h in (dom, "www." + dom)]
                subs = [h for h in hosts if h not in (dom, "www." + dom)]
                if subs and not apex_www:
                    match["subdomain_only_rows"] += 1
                if subs:
                    subdomain_rows += 1
                for h in hosts:
                    hostc[h] += 1
                ans = clean_prose(it.get("answer") or "")
                rel = "names_school" if Q_NAME_RE[s].search(q) else ("education_topic" if ED_TOPIC.search(q) else "other")
                rows.append({
                    "rank": rank,
                    "question": q,
                    "ai_search_volume": it.get("ai_search_volume"),
                    "relevance": rel,
                    "first_response_at": utc(it.get("first_response_at")),
                    "last_response_at": utc(it.get("last_response_at")),
                    "domain_in_sources": bool(sourcesh),
                    "domain_only_in_search_results": bool(srh) and not sourcesh,
                    "answer_names_school": bool(SCHOOLS[s]["re"].search(ans)),
                    "model_name": it.get("model_name"),
                })
            firsts = [r["first_response_at"] for r in rows if r["first_response_at"]]
            lasts = [r["last_response_at"] for r in rows if r["last_response_at"]]
            rel_counts = Counter(r["relevance"] for r in rows)
            label = f"e4-{dom}-{plat}"
            out[label] = {
                "school": s,
                "domain": dom,
                "platform": plat,
                "retrieved_utc": live[label]["utc"],
                "total_count": res.get("total_count"),
                "rows": len(items),
                "ledger_cost": live[label]["reported_cost"],
                "undated_rows": len(rows) - min(len(firsts), len(lasts)),
                "first_response_at_range": [min(firsts), max(firsts)] if firsts else None,
                "last_response_at_range": [min(lasts), max(lasts)] if lasts else None,
                "model_name": dict(sorted(Counter(r["model_name"] for r in rows).items())),
                "relevance": {k: rel_counts.get(k, 0) for k in ("names_school", "education_topic", "other")},
                "match": {k: match.get(k, 0) for k in ("in_sources", "only_in_search_results_not_sources", "neither_list_has_domain", "subdomain_only_rows")},
                "rows_with_a_subdomain_url": subdomain_rows,
                "rows_where_answer_names_school": sum(1 for r in rows if r["answer_names_school"]),
                "hosts_on_domain_in_rows": dict(sorted(hostc.items())),
                "search_after_token_decoded": {
                    "include_subdomains": include,
                    "CurrentOffset": decoded.get("CurrentOffset") if decoded else None,
                    "search_scope": decoded["RawRequest"]["target"][0].get("search_scope") if decoded else None,
                },
                "rows_detail": rows,
            }
    return out


def parse_run_logs(man):
    log1 = man.read("run-log.md").decode()
    log2 = man.read("run-log-2.md").decode()
    ts = re.compile(r"^- (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\b(.*)$", re.M)
    lines1 = ts.findall(log1)
    lines2 = ts.findall(log2)
    reconciled = [{"utc": t, "text": x.strip()} for t, x in lines2 if "Reconciled" in x or "Run complete" in x or "reconciled" in x]
    subs = [x for _, x in lines2 if "Subdomain result" in x][0].strip()
    first_balance = re.search(r"Balance reading 1: ([0-9.]+)", log1).group(1)
    last_reconcile = re.findall(r"Reconciled after e4: balance ([0-9.]+) to ([0-9.]+)", log2)[-1]
    return {
        "run_log_first_entry_utc": lines1[0][0],
        "run_log_2_last_entry_utc": lines2[-1][0],
        "reconciliation_lines": reconciled,
        "subdomain_line": subs,
        "balance_before_usd": first_balance,
        "balance_after_usd": last_reconcile[1],
    }


def ledger_summary(man, logs):
    ledger1 = list(csv.DictReader(man.read("ledger.csv").decode().splitlines()))
    ledger2 = list(csv.DictReader(man.read("ledger-2.csv").decode().splitlines()))
    rep = Decimal(0)
    cnt = Decimal(0)
    for row in ledger1:
        rep += Decimal(row["reported_cost"])
        cnt += Decimal(row["reported_cost"])
    e3_coll = Decimal(0)
    for row in ledger2:
        rep += Decimal(row["reported_cost"])
        cnt += Decimal(row.get("counted_cost") or row["reported_cost"])
        if row["kind"] == "collect" and "/serp/" in row["endpoint"]:
            e3_coll += Decimal(row["reported_cost"])
    first_e3_collect = Decimal(0)
    for row in ledger1:
        if row["kind"] == "collect" and "/serp/" in row["endpoint"]:
            first_e3_collect += Decimal(row["reported_cost"])
    paid_calls = sum(1 for r in ledger1 + ledger2 if r["kind"] in ("submit", "live"))
    return {
        "ledger_rows": {"ledger.csv": len(ledger1), "ledger-2.csv": len(ledger2)},
        "paid_calls": paid_calls,
        "first_paid_call_utc": ledger1[0]["utc"],
        "last_ledger_row_utc": ledger2[-1]["utc"],
        "ledger_total_running_total_final": ledger2[-1]["running_total"],
        "sum_of_reported_cost_all_rows": str(rep),
        "sum_counted": str(cnt),
        "e3_collection_cost_reported_ledger1": str(first_e3_collect),
        "e3_collection_cost_reported_ledger2": str(e3_coll),
        "balance_before_usd": logs["balance_before_usd"],
        "balance_after_usd": logs["balance_after_usd"],
        "actually_charged_usd": str(Decimal(logs["balance_before_usd"]) - Decimal(logs["balance_after_usd"])),
        "ledger_total_less_first_attempt_e3_collect_usd": str(Decimal(ledger2[-1]["running_total"]) - first_e3_collect),
    }, ledger2


def main(argv=None):
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--deliverables", default=str(here.parent), help="deliverables folder (defaults to the folder above this script)")
    ap.add_argument("--out", default=None, help="output JSON path (default: visibility-metrics.json next to this script)")
    args = ap.parse_args(argv)
    d = Path(args.deliverables)
    run_dir = d / RUN_FOLDER
    out_path = Path(args.out) if args.out else here / "visibility-metrics.json"

    sha_plan = sha256_file(d / "ai-visibility-plan.md")
    sha_a1 = sha256_file(d / "ai-visibility-plan-addendum-01.md")
    sha_a2 = sha256_file(d / "ai-visibility-plan-addendum-02.md")
    if (sha_plan, sha_a1, sha_a2) != (PLAN_SHA, ADDENDUM_01_SHA, ADDENDUM_02_SHA):
        raise Refuse("plan or addendum SHA-256 differs from the recorded revision")

    price_page = d / "fetch/2026-11-08t020000z-stevens-ai-search-seo-04/002-llm-mentions.txt"
    if sha256_file(price_page) != PRICE_PAGE_SHA:
        raise Refuse("price page SHA-256 differs from the plan's table")
    cycle_line = price_page.read_text(encoding="utf-8").splitlines()[228]
    if "the full data update cycle is 60 days" not in cycle_line:
        raise Refuse("update-cycle line not found at P2:229")

    man = Manifest(run_dir)
    asks = load_asks(man)
    enrich(asks)
    repeats = collapse_repeats(asks)
    logs = parse_run_logs(man)
    ledger, ledger2 = ledger_summary(man, logs)

    qt = query_table(asks)
    metrics = {
        "run": {
            "run_folder": "deliverables/" + RUN_FOLDER + "/",
            "manifest": "manifest-2.sha256",
            "manifest_sha256": sha256_file(run_dir / "manifest-2.sha256"),
            "manifest_entries": len(man.entries),
            "plan_sha256": sha_plan,
            "addendum_01_sha256": sha_a1,
            "addendum_02_sha256": sha_a2,
            "ledger": ledger,
            "logs": logs,
        },
        "repeats": repeats,
        "denominators": denominators(asks),
        "ask_times_utc": ask_times(asks),
        "stevens": {"by_query_platform": qt["stevens"], "cited_urls_by_query_platform": stevens_urls(asks)},
        "totals": {
            "all_20_queries": group_table(asks, list(QUERIES)),
            "ten_queries_naming_stevens": group_table(asks, NAMES_STEVENS),
            "ten_queries_not_naming_stevens": group_table(asks, REGIONAL + OTHER_SIX),
        },
        "peers_by_query_platform": {s: qt[s] for s in SCHOOL_ORDER if s != "stevens"},
        "citation_diagnostics": citation_diagnostics(asks),
        "by_group": {g: group_table(asks, qs) for g, qs in QUERY_GROUPS.items()},
        "comparison": {
            "regional_q01_q05_q10_q11": group_table(asks, REGIONAL),
            "other_six_q06_q07_q08_q12_q14_q15": group_table(asks, OTHER_SIX),
        },
        "positions_non_stevens_queries": positions(asks),
        "name_audit": name_audit(asks),
        "wording": wording(asks, check_quotes(asks)),
        "e4": e4_analysis(man, ledger2),
        "manifest_checked_files": len(set(man.checked)),
    }
    e4 = metrics["e4"]
    logged = re.search(r"\[(.*)\]", logs["subdomain_line"]).group(1).replace("'", "").split(", ")
    found = sorted(h for h in e4["e4-stevens.edu-chat_gpt"]["hosts_on_domain_in_rows"] if h not in ("stevens.edu", "www.stevens.edu"))
    metrics["e4_subdomain_check"] = {
        "run_log_subdomain_list": sorted(logged),
        "script_found_in_stevens_chat_gpt_rows": found,
        "lists_match": sorted(logged) == found,
        "include_subdomains_in_decoded_token": dict(sorted(Counter(str(v["search_after_token_decoded"]["include_subdomains"]) for v in e4.values()).items())),
        "rows_with_subdomain_url_total": sum(v["rows_with_a_subdomain_url"] for v in e4.values()),
    }
    metrics["e4_summary"] = {
        "retrieved_utc_range": [min(v["retrieved_utc"] for v in e4.values()), max(v["retrieved_utc"] for v in e4.values())],
        "update_cycle_line_p2_229": cycle_line.strip(),
        "first_response_at_overall": [min(v["first_response_at_range"][0] for v in e4.values()), max(v["first_response_at_range"][1] for v in e4.values())],
        "last_response_at_overall": [min(v["last_response_at_range"][0] for v in e4.values()), max(v["last_response_at_range"][1] for v in e4.values())],
        "subdomain_only_rows_total": sum(v["match"]["subdomain_only_rows"] for v in e4.values()),
        "neither_list_total": sum(v["match"]["neither_list_has_domain"] for v in e4.values()),
        "rows_total": sum(v["rows"] for v in e4.values()),
        "rows_with_a_response_date_of_2026_11_09": [
            {"file": k, "rank": r["rank"], "first_response_at": r["first_response_at"], "last_response_at": r["last_response_at"]}
            for k, v in sorted(e4.items()) for r in v["rows_detail"]
            if (r["first_response_at"] or "").startswith("2026-11-09") or (r["last_response_at"] or "").startswith("2026-11-09")
        ],
        "first_ask_utc_across_platforms": min(dn["first_ask_utc"] for dn in metrics["denominators"].values()),
        "question_name_patterns": Q_NAMES,
    }
    timing = {}
    for e in PLATFORMS:
        rows = [a for a in asks.values() if a["platform"] == e and a["utc"]]
        rest = [a["utc"] for a in rows if not (a["query"] == "q19" and a["repeat"] == 1)]
        timing[e] = {"q19_r1_pilot_utc": asks[f"{e}-q19-r1"]["utc"], "other_99_first_utc": min(rest), "other_99_last_utc": max(rest)}
    metrics["run"]["ask_timing"] = timing
    metrics["run"]["first_attempt_answers_in_ledger_csv_not_ledger_2"] = [f"{e}-q19-r1" for e in PLATFORMS]
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(metrics, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {out_path}; {len(set(man.checked))} manifest files checked; {repeats['collapsed']} repeats collapsed")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Refuse as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        sys.exit(2)
