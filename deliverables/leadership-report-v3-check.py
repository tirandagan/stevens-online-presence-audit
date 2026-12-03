#!/usr/bin/env python3
"""Checks leadership-report-v3.md against its frozen label, marketing-phrase and readability rules.

Run from any folder: python3 -I -B leadership-report-v3-check.py
Writes leadership-report-v3-check-log.json beside this script. Standard library only; no network.
Exit code 0 when every rule passes, 1 otherwise.
A sentence ends at ., ! or ? followed by whitespace or the end of the text, or at a line break,
so that a decimal such as 0.42 is not split. Web addresses are replaced by one word.
The block before the first section is measured too, at the detail-section limits.
"""
import hashlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPORT = HERE / "leadership-report-v3.md"
LOG = HERE / "leadership-report-v3-check-log.json"

PATTERNS = [r"\[(RAW|FETCH|SEARCH|INFER)\]", r"\b[FBC]\d{1,2}\b", r"\bAI-\d{2}\b",
            r"\b(GL|SOP|WF|TM)-\d{3}\b", r"needs_reverification", r"needs_input", r"\brung\b",
            r"\bURL \d+\b", r"\[\[", r"deliverables/", r"\.(json|py)\b", r"\d{4}-\d{2}-\d{2}t\d{6}z"]
SECTIONS = ["Executive summary", "What works", "AI readiness", "Speed", "Site issues and SEO",
            "Areas needing dramatic improvement", "The proposed partnership", "Punch list in priority order"]
MARKETING = [r"core statement", r"voice guide", r"proposed wording", r"premier", r"student-centric", r"info for", r"innovation university",
             r"tagline", r"no\. 1 in new jersey", r"return on tuition", r"career services", r"students and parents", r"audience we recommend",
             r"self-description", r"describes itself", r"school-count"]
TERMINALS = {"Executive summary": (8.0, 25)}
DEFAULT = (10.0, 35)
EXEC_MAX_WORDS = 500


def strip_for_reading(text):
    """Remove headings, tables, quotations and URLs, as the frozen rule requires."""
    kept = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("#") or s.startswith("|"):
            continue
        kept.append(line)
    t = "\n".join(kept)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1", t)
    t = re.sub(r"https?://\S+", " ", t)
    t = re.sub(r"\b[\w.-]+\.edu\b(?:/\S*)?", " stevens ", t)
    t = re.sub(r"[“\"][^”\"\n]*[”\"]", " ", t)
    t = t.replace("**", "").replace("*", "").replace("`", "")
    t = re.sub(r"^\s*[-+]\s+", "", t, flags=re.M)
    t = re.sub(r"^\s*\d+\.\s+", "", t, flags=re.M)
    return t


def sentences(text):
    parts = re.split(r"(?<=[.!?])(?=\s|$)|\n+", text)
    return [p.strip() for p in parts if re.search(r"[A-Za-z0-9]", p)]


def words(sentence):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’,.%$-]*", sentence)


def syllables(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 1
    count = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith("le") and count > 1:
        count -= 1
    return max(count, 1)


def split_sections(md):
    found = {}
    pieces = re.split(r"^## +(.+?)\s*$", md, flags=re.M)
    for name, body in zip(pieces[1::2], pieces[2::2]):
        found[name] = body
    return found


def main():
    raw = REPORT.read_bytes()
    md = raw.decode("utf-8")
    log = {"report_sha256": hashlib.sha256(raw).hexdigest(), "formula":
           "0.39*(words/sentences)+11.8*(syllables/words)-15.59", "label_matches": {}, "sections": {}, "failures": []}
    for pat in PATTERNS:
        hits = re.findall(pat, md)
        log["label_matches"][pat] = len(hits)
        if hits:
            lines = [i for i, l in enumerate(md.splitlines(), 1) if re.search(pat, l)]
            log["failures"].append(f"label pattern {pat} matches on lines {lines[:12]}")
    log["marketing_matches"] = {}
    for pat in MARKETING:
        hits = re.findall(pat, md, flags=re.I)
        log["marketing_matches"][pat] = len(hits)
        if hits:
            lines = [i for i, l in enumerate(md.splitlines(), 1) if re.search(pat, l, flags=re.I)]
            log["failures"].append(f"marketing pattern {pat} matches on lines {lines[:12]}")
    secs = split_sections(md)
    order = [n for n in secs]
    log["section_order"] = order
    if order != SECTIONS:
        log["failures"].append(f"section order differs from required: {order}")
    for name in SECTIONS:
        body = secs.get(name)
        if body is None:
            log["failures"].append(f"missing section {name}")
            continue
        limit, max_len = TERMINALS.get(name, DEFAULT)
        ss = sentences(strip_for_reading(body))
        wc = [words(s) for s in ss]
        wc_nonempty = [w for w in wc if w]
        tw = sum(len(w) for w in wc_nonempty)
        sy = sum(syllables(x) for w in wc_nonempty for x in w)
        grade = 0.39 * (tw / len(wc_nonempty)) + 11.8 * (sy / tw) - 15.59
        long_s = [" ".join(w) for w in wc_nonempty if len(w) > max_len]
        visible_words = len(re.findall(r"\S+", re.sub(r"^#+.*$", "", body, flags=re.M)))
        log["sections"][name] = {"words_measured": tw, "sentences": len(wc_nonempty), "syllables": sy,
                                 "grade": round(grade, 2), "grade_limit": limit, "max_sentence_words": max(len(w) for w in wc_nonempty),
                                 "sentence_limit": max_len, "sentences_over_limit": long_s, "visible_words": visible_words}
        if grade > limit:
            log["failures"].append(f"{name}: grade {grade:.2f} above {limit}")
        if long_s:
            log["failures"].append(f"{name}: {len(long_s)} sentence(s) over {max_len} words")
        if name == "Executive summary" and visible_words > EXEC_MAX_WORDS:
            log["failures"].append(f"{name}: {visible_words} words above {EXEC_MAX_WORDS}")
    fm = md.split("\n## ", 1)[0]
    ss = [words(x) for x in sentences(strip_for_reading(fm))]
    ss = [w for w in ss if w]
    tw = sum(len(w) for w in ss); sy = sum(syllables(x) for w in ss for x in w)
    g = 0.39 * (tw / len(ss)) + 11.8 * (sy / tw) - 15.59
    over = [" ".join(w) for w in ss if len(w) > DEFAULT[1]]
    log["front_matter"] = {"grade": round(g, 2), "grade_limit": DEFAULT[0], "sentences_over_limit": over}
    if g > DEFAULT[0]:
        log["failures"].append(f"front matter: grade {g:.2f} above {DEFAULT[0]}")
    if over:
        log["failures"].append(f"front matter: {len(over)} sentence(s) over {DEFAULT[1]} words")
    log["passed"] = not log["failures"]
    LOG.write_text(json.dumps(log, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"passed": log["passed"], "failures": log["failures"],
                      "grades": {k: v["grade"] for k, v in log["sections"].items()}}, indent=1))
    return 0 if log["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
