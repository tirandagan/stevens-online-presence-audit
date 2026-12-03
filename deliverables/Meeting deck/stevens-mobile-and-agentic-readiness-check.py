#!/usr/bin/env python3
"""Plain-language and internal-label check for the meeting deck.

Reads every slide's text and speaker notes from the PowerPoint file, then checks:
  1. no internal label pattern appears (the same patterns as the V3 report check);
  2. no slide sentence exceeds 20 words and no notes sentence exceeds 25
     (a footnote line of page links is a list, not a sentence, and is skipped here);
  3. no slide's notes exceed 120 words;
  4. the deck has 12 to 16 slides and every slide has notes.
Writes a JSON log beside the deck. Exit code 0 means every check passed.

Usage: python3 stevens-mobile-and-agentic-readiness-check.py <deck.pptx> [log.json]
"""
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

from pptx import Presentation

PATTERNS = [
    r"\[(RAW|FETCH|SEARCH|INFER)\]",
    r"\b[FBC]\d{1,2}\b",
    r"\bAI-\d{2}\b",
    r"\b(GL|SOP|WF|TM)-\d{3}\b",
    r"needs_reverification",
    r"needs_input",
    r"\brung\b",
    r"\bURL \d+\b",
    r"\[\[",
    r"deliverables/",
    r"\.(json|py)\b",
    r"\d{4}-\d{2}-\d{2}t\d{6}z",
]
SLIDE_MAX_WORDS = 20
NOTES_MAX_WORDS = 25
NOTES_MAX_TOTAL = 120

# Abbreviations that end with a period but do not end a sentence.
ABBREV = re.compile(r"\b(Ph\.D\.|M\.S\.|e\.g\.|i\.e\.|U\.S\.)")


def sentences(text: str):
    protected = ABBREV.sub(lambda m: m.group(0).replace(".", "§"), text)
    parts = re.split(r"(?<=[.!?])\s+", protected)
    for p in parts:
        p = p.replace("§", ".").strip()
        if p:
            yield p


def words(s: str) -> int:
    return len(re.findall(r"\S+", s))


def shape_texts(shape):
    """Yields (text, is_link_list). A paragraph whose runs carry hyperlinks is a
    footnote list of page links, not prose: it is checked for labels but not
    for sentence length."""
    if shape.has_text_frame:
        for para in shape.text_frame.paragraphs:
            t = "".join(r.text for r in para.runs).strip()
            if t:
                linked = any(r.hyperlink.address for r in para.runs)
                yield (t, linked)
    if getattr(shape, "has_table", False) and shape.has_table:
        for row in shape.table.rows:
            for cell in row.cells:
                t = cell.text.strip()
                if t:
                    yield (t, False)
    if shape.shape_type == 6 and hasattr(shape, "shapes"):  # group
        for sub in shape.shapes:
            yield from shape_texts(sub)


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    deck = Path(argv[1])
    log_path = Path(argv[2]) if len(argv) > 2 else deck.with_name(deck.stem + "-check-log.json")
    prs = Presentation(str(deck))
    findings = []
    slides_out = []
    for idx, slide in enumerate(prs.slides, start=1):
        texts = []
        for shape in slide.shapes:
            texts.extend(shape_texts(shape))
        notes = ""
        if slide.has_notes_slide:
            notes = slide.notes_slide.notes_text_frame.text.strip()
        if not notes:
            findings.append({"slide": idx, "check": "notes-present", "detail": "no speaker notes"})
        slide_text = "\n".join(t for t, _ in texts)
        for pat in PATTERNS:
            for m in re.finditer(pat, slide_text, flags=re.IGNORECASE):
                findings.append({"slide": idx, "check": "label", "pattern": pat, "match": m.group(0), "where": "slide"})
            for m in re.finditer(pat, notes, flags=re.IGNORECASE):
                findings.append({"slide": idx, "check": "label", "pattern": pat, "match": m.group(0), "where": "notes"})
        longest_slide = 0
        for t, linked in texts:
            if linked:
                continue
            for s in sentences(t):
                n = words(s)
                longest_slide = max(longest_slide, n)
                if n > SLIDE_MAX_WORDS:
                    findings.append({"slide": idx, "check": "slide-sentence-length", "words": n, "sentence": s})
        longest_notes = 0
        for s in sentences(notes):
            n = words(s)
            longest_notes = max(longest_notes, n)
            if n > NOTES_MAX_WORDS:
                findings.append({"slide": idx, "check": "notes-sentence-length", "words": n, "sentence": s})
        notes_words = words(notes)
        if notes_words > NOTES_MAX_TOTAL:
            findings.append({"slide": idx, "check": "notes-total-words", "words": notes_words})
        slides_out.append({
            "slide": idx,
            "text_items": len(texts),
            "longest_slide_sentence_words": longest_slide,
            "longest_notes_sentence_words": longest_notes,
            "notes_words": notes_words,
        })
    count = len(prs.slides)
    if not 12 <= count <= 16:
        findings.append({"check": "slide-count", "count": count})
    log = {
        "deck": deck.name,
        "checked_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "slide_count": count,
        "rules": {
            "label_patterns": PATTERNS,
            "slide_sentence_max_words": SLIDE_MAX_WORDS,
            "notes_sentence_max_words": NOTES_MAX_WORDS,
            "notes_max_total_words": NOTES_MAX_TOTAL,
            "slide_count_range": [12, 16],
        },
        "slides": slides_out,
        "findings": findings,
        "passed": not findings,
    }
    log_path.write_text(json.dumps(log, indent=2, ensure_ascii=False) + "\n")
    print(f"slides: {count}; findings: {len(findings)}; passed: {not findings}; log: {log_path}")
    for f in findings:
        print("  ", json.dumps(f, ensure_ascii=False))
    return 0 if not findings else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
