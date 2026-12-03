# Capture pack: www.stevens.edu chosen pages, batch 01

Assignment: [[AI Team/Sessions/assignments/2026-11-08t235917z-stevens-capture-chosen-pages-website-01|2026-11-08t235917z-stevens-capture-chosen-pages-website-01]]
Task: [[Projects/Active/Stevens online presence audit/_tasks/capture-chosen-pages|Capture chosen pages]]
Fetch log: [[Projects/Active/Stevens online presence audit/deliverables/chosen-pages-fetch-log|chosen-pages-fetch-log]]
Shape: [[Workspaces/AI Marketing Hub/Templates/TM-023-website-evidence-package|TM-023 Website Evidence Package]]

## Evidence files

Every locator below names a key from this table and quotes text that appears in that file verbatim, between backticks. A key ending in `.H` is the page's saved HTML and `.T` its extracted visible text. Page files are in `Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-08t235917z-stevens-capture-chosen-pages-website-01/`. SHA-256 values for the saved files are in L. Each HTML file has at most 7 line breaks, so quotes are checked with `grep -F`, and `grep -c` does not count occurrences.

| Key | What it is | File | Label when cited |
| --- | --- | --- | --- |
| L | This Assignment's fetch log | `Projects/Active/Stevens online presence audit/deliverables/chosen-pages-fetch-log.md` | [FETCH] |
| R | https://www.stevens.edu/robots.txt, retrieved 2026-11-09T00:02:40Z | `001-robots.txt` | [FETCH] |
| S | The www sitemap saved by the accepted first site capture, retrieved 2026-11-07T10:52:02Z | `Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/003-sitemap.xml` | [RAW] |
| I | The accepted initial capture pack for www.stevens.edu | `Projects/Active/Stevens online presence audit/deliverables/initial-capture-pack.md` | [RAW] |
| P02 | https://www.stevens.edu/admissions, retrieved 2026-11-09T00:02:41Z | `002-admissions.html` (.H) and `002-admissions.txt` (.T) | [FETCH] |
| P03 | https://www.stevens.edu/admission-aid/undergraduate-admissions, retrieved 2026-11-09T00:02:42Z | `003-undergraduate-admissions.html` (.H) and `003-undergraduate-admissions.txt` (.T) | [FETCH] |
| P04 | https://www.stevens.edu/admission-aid/graduate-admissions, retrieved 2026-11-09T00:02:43Z | `004-graduate-admissions.html` (.H) and `004-graduate-admissions.txt` (.T) | [FETCH] |
| P05 | https://www.stevens.edu/admission-aid/tuition-financial-aid, retrieved 2026-11-09T00:02:44Z | `005-tuition-financial-aid.html` (.H) and `005-tuition-financial-aid.txt` (.T) | [FETCH] |
| P06 | https://www.stevens.edu/admission-aid/visit-stevens, retrieved 2026-11-09T00:02:45Z | `006-visit-stevens.html` (.H) and `006-visit-stevens.txt` (.T) | [FETCH] |
| P07 | https://www.stevens.edu/academics/program-finder: no file saved | none | no data |
| P08 | https://www.stevens.edu/program/computer-science-bachelor-degree, retrieved 2026-11-09T00:02:48Z | `008-computer-science-bachelor-degree.html` (.H) and `008-computer-science-bachelor-degree.txt` (.T) | [FETCH] |
| P09 | https://www.stevens.edu/program/computer-science-masters, retrieved 2026-11-09T00:02:50Z | `009-computer-science-masters.html` (.H) and `009-computer-science-masters.txt` (.T) | [FETCH] |
| P10 | https://www.stevens.edu/academics/academics-at-stevens, retrieved 2026-11-09T00:02:51Z | `010-academics-at-stevens.html` (.H) and `010-academics-at-stevens.txt` (.T) | [FETCH] |
| P11 | https://www.stevens.edu/school-computing, retrieved 2026-11-09T00:02:52Z | `011-school-computing.html` (.H) and `011-school-computing.txt` (.T) | [FETCH] |
| P12 | https://www.stevens.edu/research/research-pillars, retrieved 2026-11-09T00:02:53Z | `012-research-pillars.html` (.H) and `012-research-pillars.txt` (.T) | [FETCH] |
| P13 | https://www.stevens.edu/research/research-centers-and-labs, retrieved 2026-11-09T00:02:55Z | `013-research-centers-and-labs.html` (.H) and `013-research-centers-and-labs.txt` (.T) | [FETCH] |
| P14 | https://www.stevens.edu/research/partner-with-us, retrieved 2026-11-09T00:02:56Z | `014-partner-with-us.html` (.H) and `014-partner-with-us.txt` (.T) | [FETCH] |
| P15 | https://www.stevens.edu/info-for/why-stevens, retrieved 2026-11-09T00:02:57Z | `015-why-stevens.html` (.H) and `015-why-stevens.txt` (.T) | [FETCH] |
| P16 | https://www.stevens.edu/discover-stevens/stevens-by-the-numbers, retrieved 2026-11-09T00:02:58Z | `016-stevens-by-the-numbers.html` (.H) and `016-stevens-by-the-numbers.txt` (.T) | [FETCH] |
| P17 | https://www.stevens.edu/information-for-parents-and-families, retrieved 2026-11-09T00:02:59Z | `017-information-for-parents-and-families.html` (.H) and `017-information-for-parents-and-families.txt` (.T) | [FETCH] |
| P18 | https://www.stevens.edu/corporate-relations, retrieved 2026-11-09T00:03:00Z | `018-corporate-relations.html` (.H) and `018-corporate-relations.txt` (.T) | [FETCH] |
| P19 | https://www.stevens.edu/news/stevens-research-enterprise-sets-new-records, retrieved 2026-11-09T00:03:02Z | `019-stevens-research-enterprise-sets-new-records.html` (.H) and `019-stevens-research-enterprise-sets-new-records.txt` (.T) | [FETCH] |
| P20 | https://www.stevens.edu/profile/hwang2, retrieved 2026-11-09T00:03:03Z | `020-hwang2.html` (.H) and `020-hwang2.txt` (.T) | [FETCH] |

## Assignment and coverage

- Question, intended downstream use and selected modules: What do these 19 chosen pages contain as served, for the website prototype? Selected modules: Assignment and coverage, robots policy, Page record, Site view, discovered logo and CSS URLs. Not selected: a cleaned or summarised body (the full static text of each page is in its `.T` file, including its header and footer text), omitted chrome, unresolved link targets, named entities, video and map observations, page hierarchy, the asset table and the observed design proposal.
- Site, allowed paths, locale, dates and excluded effects: https://www.stevens.edu only; exactly the 20 URLs the member approved; page language as recorded per page; retrieved on the dates in L. Excluded: any other URL, any crawl, any paid tool, JavaScript rendering, screenshots.
- Required evidence and output owner: the saved files and the fetch log; output owner is the Website role under the Assignment above.
- Fetch-log criterion: "Rows with a response outside 2xx or a redirect, and rows refused by robots.txt are no data. Rows marked robots unavailable or unparsable, errors, responses over 5 MB and HTML under 200 visible characters are no data too. Successful robots.txt rows describe the policy; they are not site-page evidence." One row is no data: P07, whose response exceeded 5 MB.
- Rights/handling and supplied approved Brand version: public pages of the client's own site, saved for analysis inside this Project only. Logo and imagery rights are unknown. No approved Brand version exists.

| Page identity | Discovered | Selected | Attempted | Captured | Body read | Visual inspected | Exact evidence/date | Gap or exclusion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| https://www.stevens.edu/robots.txt | Approved by member | Yes | Yes | Yes, 200 | Yes | Not applicable | R; 2026-11-09T00:02:40Z | Policy evidence only |
| https://www.stevens.edu/admissions | S `<loc>https://www.stevens.edu/admissions</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P02.H, P02.T; 2026-11-09T00:02:41Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/admission-aid/undergraduate-admissions | S `<loc>https://www.stevens.edu/admission-aid/undergraduate-admissions</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P03.H, P03.T; 2026-11-09T00:02:42Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/admission-aid/graduate-admissions | S `<loc>https://www.stevens.edu/admission-aid/graduate-admissions</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P04.H, P04.T; 2026-11-09T00:02:43Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/admission-aid/tuition-financial-aid | S `<loc>https://www.stevens.edu/admission-aid/tuition-financial-aid</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P05.H, P05.T; 2026-11-09T00:02:44Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/admission-aid/visit-stevens | S `<loc>https://www.stevens.edu/admission-aid/visit-stevens</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P06.H, P06.T; 2026-11-09T00:02:45Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/academics/program-finder | S `<loc>https://www.stevens.edu/academics/program-finder</loc>` | Yes | Yes | No | No | No | L; 2026-11-09T00:02:47Z | no data: response exceeded 5 MB, nothing saved |
| https://www.stevens.edu/program/computer-science-bachelor-degree | S `<loc>https://www.stevens.edu/program/computer-science-bachelor-degree</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P08.H, P08.T; 2026-11-09T00:02:48Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/program/computer-science-masters | S `<loc>https://www.stevens.edu/program/computer-science-masters</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P09.H, P09.T; 2026-11-09T00:02:50Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/academics/academics-at-stevens | S `<loc>https://www.stevens.edu/academics/academics-at-stevens</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P10.H, P10.T; 2026-11-09T00:02:51Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/school-computing | S `<loc>https://www.stevens.edu/school-computing</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P11.H, P11.T; 2026-11-09T00:02:52Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/research/research-pillars | S `<loc>https://www.stevens.edu/research/research-pillars</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P12.H, P12.T; 2026-11-09T00:02:53Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/research/research-centers-and-labs | S `<loc>https://www.stevens.edu/research/research-centers-and-labs</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P13.H, P13.T; 2026-11-09T00:02:55Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/research/partner-with-us | S `<loc>https://www.stevens.edu/research/partner-with-us</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P14.H, P14.T; 2026-11-09T00:02:56Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/info-for/why-stevens | S `<loc>https://www.stevens.edu/info-for/why-stevens</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P15.H, P15.T; 2026-11-09T00:02:57Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/discover-stevens/stevens-by-the-numbers | S `<loc>https://www.stevens.edu/discover-stevens/stevens-by-the-numbers</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P16.H, P16.T; 2026-11-09T00:02:58Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/information-for-parents-and-families | S `<loc>https://www.stevens.edu/information-for-parents-and-families</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P17.H, P17.T; 2026-11-09T00:02:59Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/corporate-relations | S `<loc>https://www.stevens.edu/corporate-relations</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P18.H, P18.T; 2026-11-09T00:03:00Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/news/stevens-research-enterprise-sets-new-records | S `<loc>https://www.stevens.edu/news/stevens-research-enterprise-sets-new-records</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P19.H, P19.T; 2026-11-09T00:03:02Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/profile/hwang2 | S `<loc>https://www.stevens.edu/profile/hwang2</loc>` | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | P20.H, P20.T; 2026-11-09T00:03:03Z | Content added only by JavaScript is not observed; no screenshot |
| https://www.stevens.edu/ | Captured earlier | No | No | Not in this batch | No | No | I | Already recorded in the accepted initial capture pack |
| The other 5,691 URLs listed in S | Listed in S | No | No | No | No | No | S | no data: not fetched |

## Prior work disposition

| Imported source or manifest | What it supports | Evidence label and locator | Disposition: use, needs checking or leave out | Reason or follow-up task |
| --- | --- | --- | --- | --- |
| Accepted initial capture pack (I) and its saved sitemap (S) | Where the 19 pages were chosen from, and the home page record that this batch does not repeat | [RAW] I `It lists 5,711 URLs` | Use | The task requires pages chosen from the accepted first capture |
| The 2026-11-07 whole-site crawl | Nothing in this pack | no data | Leave out | This pack records only what the approved fetch saved |

## robots.txt (policy, not page evidence)

- [FETCH] All crawlers may crawl everything. Locator: R `User-agent: *` and R `Allow: /`
- [FETCH] It names the site's sitemap. Locator: R `Sitemap: https://www.stevens.edu/sitemap.xml`
- [FETCH] It has one user-agent group and no crawl delay. Check: `grep -c '^User-agent' 001-robots.txt` returns 1, and `grep -ci 'crawl-delay' 001-robots.txt` returns 0.

## Counting script

Every count below comes from this script. To reproduce one, save the block as `count.py` outside the fetch folder and run `python3 -I count.py <file>` on the page's HTML file. Links exclude `#`, `mailto:`, `tel:` and `javascript:` addresses. Internal means a relative address or www.stevens.edu or stevens.edu; every other host is external, including other stevens.edu subdomains. Page content means everything between the end of `<header>` and the start of `<footer>`. An action link is a link in page content whose visible text is 60 characters or fewer and contains apply, request, visit, register or contact as a whole word. Exact duplicates (same address and label) among a page's content action links are listed once; `header_action_links` and `footer_action_links` keep them. A Cloudflare-hidden email link (an address under `/cdn-cgi/l/email-protection`) is a relative address, so it counts as internal. Structured data lists top-level items only, so items nested inside them are not named.

```python
import hashlib, html, json, re, sys
from urllib.parse import urlsplit

ACT = re.compile(r"\b(apply|request|visit|register|contact)\b", re.I)
SKIP = ("#", "mailto:", "tel:", "javascript:")
LINK = re.compile(r'<a\s(?:[^>]*?\s)?href="([^"]*)"[^>]*>(.*?)</a>', re.S)

def text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()

def links(s):
    return [(m.group(1), text(m.group(2))) for m in LINK.finditer(s)
            if m.group(1) and not m.group(1).startswith(SKIP)]

def marked(s):
    return [p for p in links(s) if len(p[1]) <= 60 and ACT.search(p[1])]

def internal(u):
    return urlsplit(html.unescape(u)).netloc.lower() in ("", "www.stevens.edu", "stevens.edu")

def split(found):
    inside = sum(1 for u, _ in found if internal(u))
    return {"total": len(found), "internal": inside, "external": len(found) - inside}

def ld_types(h):
    out = []
    for block in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', h, re.S):
        data = json.loads(block)
        items = data if isinstance(data, list) else data.get("@graph", [data])
        out += [item.get("@type") for item in items]
    return out

def measure(path):
    h = open(path, encoding="utf-8").read()
    head = h[h.index("<header"):h.index("</header>")]
    content = h[h.index("</header>"):h.index("<footer")]
    foot = h[h.index("<footer"):h.index("</footer>")]
    same = re.sub(r'class="([^"]*)"', lambda m: 'class="' + " ".join(m.group(1).split()) + '"',
                  re.sub(r"is-active(?:-path)?", "", head))
    imgs = re.findall(r"<img\b[^>]*>", h)
    with_alt = sum(1 for t in imgs if re.search(r'\salt="\s*[^"\s][^"]*"', t))
    actions = []
    for pair in marked(content):
        if pair not in actions:
            actions.append(pair)
    hosts = {}
    for t in imgs:
        host = urlsplit(html.unescape(re.search(r'\ssrc="([^"]*)"', t).group(1))).netloc
        hosts[host] = hosts.get(host, 0) + 1
    return {"file": path.split("/")[-1],
            "h1": len(re.findall(r"<h1\b", h)), "h2": len(re.findall(r"<h2\b", h)),
            "links_page": split(links(h)), "links_content": split(links(content)),
            "images": len(imgs), "images_with_alt": with_alt,
            "structured_data": ld_types(h), "action_links": actions,
            "header_action_links": marked(head), "footer_action_links": marked(foot),
            "img_hosts": hosts,
            "forms": len(re.findall(r"<form\b", h)),
            "header_sha": hashlib.sha256(same.encode()).hexdigest()[:12],
            "footer_sha": hashlib.sha256(foot.encode()).hexdigest()[:12]}

if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(json.dumps(measure(p)))
```

## Page records

The action links listed under each page are those in its page content. The action links in the header and footer are the same on all 18 captured pages, so they are listed once under Site view and form part of every page record.

### P02: Admissions | Stevens Institute of Technology

URL: https://www.stevens.edu/admissions

- Canonical: [FETCH] P02.H `<link rel="canonical" href="https://www.stevens.edu/admissions" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:02:41Z; no screenshot. [FETCH] Language: P02.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 131400 | 5740 |`
- Title: [FETCH] P02.H `<title data-next-head="">Admissions  | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P02.H `<meta name="description" content="Explore Stevens admissions requirements, application steps, deadlines, and resources for undergraduate and graduate students." data-next-head=""/>`
- H1: [FETCH] P02.H `<h1>Admissions </h1>`
- H2 headings, in page order:
  - [FETCH] P02.H `<h2>Undergraduate Admissions </h2>`
  - [FETCH] P02.H `<h2>Graduate Admissions </h2>`
- Action links in page content:
  - [FETCH] "Visit Undergraduate Admissions" links to /admission-aid/undergraduate-admissions. Locator: P02.H `href="/admission-aid/undergraduate-admissions"` and P02.T `Visit Undergraduate Admissions`
  - [FETCH] "Visit Graduate Admissions" links to /admission-aid/graduate-admissions. Locator: P02.H `href="/admission-aid/graduate-admissions"` and P02.T `Visit Graduate Admissions`
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 133 (internal 118, external 15). Page content only 2 (internal 2, external 0). Locator: P02.H. Check: counting script on 002-admissions.html.
- Images: [FETCH] 3 `<img>` elements, 3 with non-empty alt text. Locator: P02.H. Check: counting script on 002-admissions.html.
- Structured data: [FETCH] 3 items of types WebPage, CollegeOrUniversity, ImageObject. Locator: P02.H `"@type":"WebPage"`, P02.H `"@type":"CollegeOrUniversity"`, P02.H `"@type":"ImageObject"`
- Conflicting evidence: [FETCH] The WebPage URL in the structured data differs from the canonical above. Locator: P02.H `"url":"https://www.stevens.edu/page-branding-landing/admissions"`

### P03: Undergraduate Admissions | Stevens Institute of Technology

URL: https://www.stevens.edu/admission-aid/undergraduate-admissions

- Canonical: [FETCH] P03.H `<link rel="canonical" href="https://www.stevens.edu/admission-aid/undergraduate-admissions" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:02:42Z; no screenshot. [FETCH] Language: P03.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 162645 | 7196 |`
- Title: [FETCH] P03.H `<title data-next-head="">Undergraduate Admissions | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P03.H `<meta name="description" content="Explore undergraduate admissions at Stevens, including how to apply, key deadlines, financial aid, and support for first-year and transfer students." data-next-head=""/>`
- H1: [FETCH] P03.H `<h1>Undergraduate Admissions</h1>`
- H2 headings, in page order:
  - [FETCH] P03.H `<h2>Choose Your Application Path</h2>`
  - [FETCH] P03.H `<h2>Admissions Timeline</h2>`
  - [FETCH] P03.H `<h2>By The Numbers</h2>`
  - [FETCH] P03.H `<h2>A National Leader in Career Outcomes and Return on Investment</h2>`
  - [FETCH] P03.H `<h2>Ready For The Next Step?</h2>`
  - [FETCH] P03.H `<h2>Request Information</h2>`
  - [FETCH] P03.H `<h2>Contact Us</h2>`
- Action links in page content:
  - [FETCH] "Request Info" links to /page-minisite-landing/undergraduate-admissions#undergradrequestinfo. Locator: P03.H `href="/page-minisite-landing/undergraduate-admissions#undergradrequestinfo"` and P03.T `Request Info`
  - [FETCH] "Visit Campus" links to /admission-aid/undergraduate-admissions/visit-campus. Locator: P03.H `href="/admission-aid/undergraduate-admissions/visit-campus"` and P03.T `Visit Campus`
  - [FETCH] "Apply Now" links to /admission-aid/undergraduate-admissions/how-to-apply. Locator: P03.H `href="/admission-aid/undergraduate-admissions/how-to-apply"` and P03.T `Apply Now`
  - [FETCH] "How to Apply" links to /admission-aid/undergraduate-admissions/how-to-apply. Locator: P03.H `href="/admission-aid/undergraduate-admissions/how-to-apply"` and P03.T `How to Apply`
  - [FETCH] "Request Information" links to /admission-aid/undergraduate-admissions/request-undergraduate-info. Locator: P03.H `href="/admission-aid/undergraduate-admissions/request-undergraduate-info"` and P03.T `Request Information`
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 154 (internal 138, external 16). Page content only 23 (internal 22, external 1). Locator: P03.H. Check: counting script on 003-undergraduate-admissions.html.
- Images: [FETCH] 10 `<img>` elements, 10 with non-empty alt text. Locator: P03.H. Check: counting script on 003-undergraduate-admissions.html.
- Structured data: [FETCH] 3 items of types WebPage, CollegeOrUniversity, ImageObject. Locator: P03.H `"@type":"WebPage"`, P03.H `"@type":"CollegeOrUniversity"`, P03.H `"@type":"ImageObject"`
- Conflicting evidence: [FETCH] The WebPage URL in the structured data differs from the canonical above. Locator: P03.H `"url":"https://www.stevens.edu/page-minisite-landing/undergraduate-admissions"`

### P04: Graduate Admissions | Stevens Institute of Technology

URL: https://www.stevens.edu/admission-aid/graduate-admissions

- Canonical: [FETCH] P04.H `<link rel="canonical" href="https://www.stevens.edu/admission-aid/graduate-admissions" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:02:43Z; no screenshot. [FETCH] Language: P04.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 164056 | 7435 |`
- Title: [FETCH] P04.H `<title data-next-head="">Graduate Admissions  | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P04.H `<meta name="description" content="Explore graduate admissions at Stevens Institute of Technology, including requirements, application deadlines, and incites from current students. " data-next-head=""/>`
- H1: [FETCH] P04.H `<h1>Graduate Admissions</h1>`
- H2 headings, in page order:
  - [FETCH] P04.H `<h2>Open your door to career opportunities and lifelong returns.  </h2>`
  - [FETCH] P04.H `<h2>Explore Our Programs</h2>`
  - [FETCH] P04.H `<h2>By the Numbers </h2>`
  - [FETCH] P04.H `<h2>Application Requirements and Deadlines</h2>`
  - [FETCH] P04.H `<h2>Attend an Event</h2>`
  - [FETCH] P04.H `<h2>Meet Our Students</h2>`
  - [FETCH] P04.H `<h2>Take the Next Step </h2>`
  - [FETCH] P04.H `<h2>Request Information</h2>`
- Action links in page content:
  - [FETCH] "Apply Now" links to https://gradadmissions.stevens.edu/apply/. Locator: P04.H `href="https://gradadmissions.stevens.edu/apply/"` and P04.T `Apply Now`
  - [FETCH] "Request Information" links to /page-minisite-landing/graduate-admissions-new#gradrequestinfo. Locator: P04.H `href="/page-minisite-landing/graduate-admissions-new#gradrequestinfo"` and P04.T `Request Information`
  - [FETCH] "Apply to a Graduate Program" links to /admission-aid/graduate-admissions/apply-grad/apply-to-a-grad-program. Locator: P04.H `href="/admission-aid/graduate-admissions/apply-grad/apply-to-a-grad-program"` and P04.T `Apply to a Graduate Program`
  - [FETCH] "Contact Graduate Admissions" links to /contact-graduate-admissions. Locator: P04.H `href="/contact-graduate-admissions"` and P04.T `Contact Graduate Admissions`
  - [FETCH] "Apply now" links to https://gradadmissions.stevens.edu/apply/. Locator: P04.H `href="https://gradadmissions.stevens.edu/apply/"` and P04.T `Apply now`
  - [FETCH] "Request More Info" links to /admission-aid/graduate-admissions/request-graduate-info. Locator: P04.H `href="/admission-aid/graduate-admissions/request-graduate-info"` and P04.T `Request More Info`
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 154 (internal 137, external 17). Page content only 23 (internal 21, external 2). Locator: P04.H. Check: counting script on 004-graduate-admissions.html.
- Images: [FETCH] 11 `<img>` elements, 11 with non-empty alt text. Locator: P04.H. Check: counting script on 004-graduate-admissions.html.
- Structured data: [FETCH] 3 items of types WebPage, CollegeOrUniversity, ImageObject. Locator: P04.H `"@type":"WebPage"`, P04.H `"@type":"CollegeOrUniversity"`, P04.H `"@type":"ImageObject"`
- Conflicting evidence: [FETCH] The WebPage URL in the structured data differs from the canonical above. Locator: P04.H `"url":"https://www.stevens.edu/page-minisite-landing/graduate-admissions-new"`

### P05: Tuition and Financial Aid | Stevens Institute of Technology

URL: https://www.stevens.edu/admission-aid/tuition-financial-aid

- Canonical: [FETCH] P05.H `<link rel="canonical" href="https://www.stevens.edu/admission-aid/tuition-financial-aid" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:02:44Z; no screenshot. [FETCH] Language: P05.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 154106 | 7330 |`
- Title: [FETCH] P05.H `<title data-next-head="">Tuition and Financial Aid | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P05.H `<meta name="description" content="Explore tuition and financial aid options at Stevens Institute of Technology, including scholarships, grants, loans, and resources to fund your education." data-next-head=""/>`
- H1: [FETCH] P05.H `<h1>Tuition and Financial Aid</h1>`
- H2 headings, in page order:
  - [FETCH] P05.H `<h2><b>Invest in Your Future</b> — With Support Every Step of the Way</h2>`
  - [FETCH] P05.H `<h2>Helpful Reminders</h2>`
  - [FETCH] P05.H `<h2>Financing your Education</h2>`
  - [FETCH] P05.H `<h2>The Stevens Investment</h2>`
  - [FETCH] P05.H `<h2>By the Numbers</h2>`
  - [FETCH] P05.H `<h2>Contact Us</h2>`
- Action links in page content:
  - [FETCH] "Contact Financial Aid" links to /admission-aid/tuition-financial-aid/contact-financial-aid. Locator: P05.H `href="/admission-aid/tuition-financial-aid/contact-financial-aid"` and P05.T `Contact Financial Aid`
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 145 (internal 129, external 16). Page content only 14 (internal 13, external 1). Locator: P05.H. Check: counting script on 005-tuition-financial-aid.html.
- Images: [FETCH] 7 `<img>` elements, 7 with non-empty alt text. Locator: P05.H. Check: counting script on 005-tuition-financial-aid.html.
- Structured data: [FETCH] 3 items of types WebPage, CollegeOrUniversity, ImageObject. Locator: P05.H `"@type":"WebPage"`, P05.H `"@type":"CollegeOrUniversity"`, P05.H `"@type":"ImageObject"`
- Conflicting evidence: [FETCH] The WebPage URL in the structured data differs from the canonical above. Locator: P05.H `"url":"https://www.stevens.edu/page-minisite-landing/tuition-financial-aid"`

### P06: Visit Stevens - Stevens Institute of Technology | Stevens Institute of Technology

URL: https://www.stevens.edu/admission-aid/visit-stevens

- Canonical: [FETCH] P06.H `<link rel="canonical" href="https://www.stevens.edu/admission-aid/visit-stevens" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:02:45Z; no screenshot. [FETCH] Language: P06.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 146635 | 6481 |`
- Title: [FETCH] P06.H `<title data-next-head="">Visit Stevens - Stevens Institute of Technology  | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P06.H `<meta name="description" content="Nothing can compare with seeing our campus for yourself! Green lawns, distinctive buildings, and helpful people greet Stevens visitors." data-next-head=""/>`
- H1: [FETCH] P06.H `<h1>Visit Stevens </h1>`
- H2 headings, in page order:
  - [FETCH] P06.H `<h2>Plan Your Visit</h2>`
  - [FETCH] P06.H `<h2>Take a Virtual Campus Tour </h2>`
- Action links in page content:
  - [FETCH] "Schedule an Undergraduate Visit" links to https://undergradadmissions.stevens.edu/portal/campus-visit. Locator: P06.H `href="https://undergradadmissions.stevens.edu/portal/campus-visit"` and P06.T `Schedule an Undergraduate Visit`
  - [FETCH] "Undergraduate Admissions Visit" links to /admission-aid/undergraduate-admissions/visit-campus. Locator: P06.H `href="/admission-aid/undergraduate-admissions/visit-campus"` and P06.T `Undergraduate Admissions Visit`
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 148 (internal 126, external 22). Page content only 17 (internal 10, external 7). Locator: P06.H. Check: counting script on 006-visit-stevens.html.
- Images: [FETCH] 4 `<img>` elements, 4 with non-empty alt text. Locator: P06.H. Check: counting script on 006-visit-stevens.html.
- Structured data: [FETCH] 3 items of types WebPage, CollegeOrUniversity, ImageObject. Locator: P06.H `"@type":"WebPage"`, P06.H `"@type":"CollegeOrUniversity"`, P06.H `"@type":"ImageObject"`
- Conflicting evidence: [FETCH] The WebPage URL in the structured data differs from the canonical above. Locator: P06.H `"url":"https://www.stevens.edu/page-minisite-landing/visit-stevens"`

### P07: https://www.stevens.edu/academics/program-finder

- no data. [FETCH] The server answered 200, but the response exceeded the tool's 5 MB limit and nothing was saved. Locator: L `response exceeds 5 MB; no data` and L `| 5242881 | 0 |`
- Canonical, language, title, meta description, H1, H2 headings, action links, link counts, image counts and structured data: no data.

### P08: Bachelor's Degree in Computer Science | Stevens Institute of Technology

URL: https://www.stevens.edu/program/computer-science-bachelor-degree

- Canonical: [FETCH] P08.H `<link rel="canonical" href="https://www.stevens.edu/program/computer-science-bachelor-degree" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:02:48Z; no screenshot. [FETCH] Language: P08.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 180337 | 13608 |`
- Title: [FETCH] P08.H `<title data-next-head="">Bachelor&#x27;s Degree in Computer Science | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P08.H `<meta name="description" content="Earn a bachelor’s in computer science at Stevens and build strong foundations in programming, algorithms, and applied technology skills." data-next-head=""/>`
- H1: [FETCH] P08.H `<h1>Bachelor&#x27;s Degree in Computer Science </h1>`
- H2 headings, in page order:
  - [FETCH] P08.H `<h2>Program Details</h2>`
  - [FETCH] P08.H `<h2>Focus Areas</h2>`
  - [FETCH] P08.H `<h2>An ABET Accredited Program</h2>`
  - [FETCH] P08.H `<h2>Putting You on Track for <b>Professional Success</b></h2>`
  - [FETCH] P08.H `<h2>A Tech Forward Education</h2>`
  - [FETCH] P08.H `<h2>Undergraduate Programs Facts &amp; Statistics </h2>`
  - [FETCH] P08.H `<h2>Related Programs</h2>`
- Action links in page content:
  - [FETCH] "Apply Now" links to https://www.stevens.edu/admissions/undergraduate-admissions/how-apply. Locator: P08.H `href="https://www.stevens.edu/admissions/undergraduate-admissions/how-apply"` and P08.T `Apply Now`
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 161 (internal 131, external 30). Page content only 30 (internal 15, external 15). Locator: P08.H. Check: counting script on 008-computer-science-bachelor-degree.html.
- Images: [FETCH] 8 `<img>` elements, 8 with non-empty alt text. Locator: P08.H. Check: counting script on 008-computer-science-bachelor-degree.html.
- Structured data: [FETCH] 3 items of types WebPage, CollegeOrUniversity, ImageObject. Locator: P08.H `"@type":"WebPage"`, P08.H `"@type":"CollegeOrUniversity"`, P08.H `"@type":"ImageObject"`
- Conflicting evidence: None observed between the canonical and the structured data URL. [FETCH] P08.H `"url":"https://www.stevens.edu/program/computer-science-bachelor-degree"`

### P09: Master’s Degree in Computer Science | Stevens Institute of Technology

URL: https://www.stevens.edu/program/computer-science-masters

- Canonical: [FETCH] P09.H `<link rel="canonical" href="https://www.stevens.edu/program/computer-science-masters" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:02:50Z; no screenshot. [FETCH] Language: P09.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 216791 | 18759 |`
- Title: [FETCH] P09.H `<title data-next-head="">Master’s Degree in Computer Science | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P09.H `<meta name="description" content="Earn your master’s in computer science at Stevens and gain advanced skills in AI, machine learning, data science, and cutting-edge technology fields." data-next-head=""/>`
- H1: [FETCH] P09.H `<h1>Master&#x27;s Degree in Computer Science</h1>`
- H2 headings, in page order:
  - [FETCH] P09.H `<h2>Program Details</h2>`
  - [FETCH] P09.H `<h2>Areas of Focus</h2>`
  - [FETCH] P09.H `<h2><b>The Stevens Advantage:</b> Widen Your Career Options</h2>`
  - [FETCH] P09.H `<h2>An NCAE-Validated Program</h2>`
  - [FETCH] P09.H `<h2>Program Admission Requirements</h2>`
  - [FETCH] P09.H `<h2>Graduate Programs That <b>Advance Your Career</b></h2>`
  - [FETCH] P09.H `<h2>A Tech Forward Education</h2>`
  - [FETCH] P09.H `<h2>Computer Science Program Facts and Statistics</h2>`
  - [FETCH] P09.H `<h2>Related Programs</h2>`
- Action links in page content:
  - [FETCH] "Apply Now" links to https://gradadmissions.stevens.edu/apply/. Locator: P09.H `href="https://gradadmissions.stevens.edu/apply/"` and P09.T `Apply Now`
  - [FETCH] "Apply Online >" links to https://gradadmissions.stevens.edu/apply. Locator: P09.H `href="https://gradadmissions.stevens.edu/apply"` and P09.T `Apply Online >`
  - [FETCH] "Apply Now" links to /application-requirements. Locator: P09.H `href="/application-requirements"` and P09.T `Apply Now`
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 173 (internal 139, external 34). Page content only 42 (internal 23, external 19). Locator: P09.H. Check: counting script on 009-computer-science-masters.html.
- Images: [FETCH] 10 `<img>` elements, 10 with non-empty alt text. Locator: P09.H. Check: counting script on 009-computer-science-masters.html.
- Structured data: [FETCH] 3 items of types WebPage, CollegeOrUniversity, ImageObject. Locator: P09.H `"@type":"WebPage"`, P09.H `"@type":"CollegeOrUniversity"`, P09.H `"@type":"ImageObject"`
- Conflicting evidence: None observed between the canonical and the structured data URL. [FETCH] P09.H `"url":"https://www.stevens.edu/program/computer-science-masters"`

### P10: Academics | Stevens Institute of Technology

URL: https://www.stevens.edu/academics/academics-at-stevens

- Canonical: [FETCH] P10.H `<link rel="canonical" href="https://www.stevens.edu/academics/academics-at-stevens" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:02:51Z; no screenshot. [FETCH] Language: P10.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 163525 | 11954 |`
- Title: [FETCH] P10.H `<title data-next-head="">Academics | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P10.H `<meta name="description" content="Stevens is a student-centric research university, with technology at its core. Our three schools and one college uniquely prepare students for bright futures in diverse fields including tech, finance, medicine, energy, engineering — even art and music. " data-next-head=""/>`
- H1: [FETCH] P10.H `<h1>Academics at Stevens</h1>`
- H2 headings, in page order:
  - [FETCH] P10.H `<h2>Studying at Stevens: A World of Possibilities</h2>`
  - [FETCH] P10.H `<h2>Find the Right Program for You </h2>`
  - [FETCH] P10.H `<h2>One Mission, Many Paths</h2>`
  - [FETCH] P10.H `<h2>Stevens Online: Award-Winning Remote Programs</h2>`
  - [FETCH] P10.H `<h2>Greening the Grid</h2>`
  - [FETCH] P10.H `<h2>Ready for the Next Step?</h2>`
- Action links in page content:
  - [FETCH] "Request Info" links to /admission-aid/request-information. Locator: P10.H `href="/admission-aid/request-information"` and P10.T `Request Info`
  - [FETCH] "Visit Campus" links to /admission-aid/visit-stevens. Locator: P10.H `href="/admission-aid/visit-stevens"` and P10.T `Visit Campus`
  - [FETCH] "Apply to Stevens" links to /apply. Locator: P10.H `href="/apply"` and P10.T `Apply to Stevens`
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 147 (internal 131, external 16). Page content only 16 (internal 15, external 1). Locator: P10.H. Check: counting script on 010-academics-at-stevens.html.
- Images: [FETCH] 10 `<img>` elements, 10 with non-empty alt text. Locator: P10.H. Check: counting script on 010-academics-at-stevens.html.
- Structured data: [FETCH] 3 items of types WebPage, CollegeOrUniversity, ImageObject. Locator: P10.H `"@type":"WebPage"`, P10.H `"@type":"CollegeOrUniversity"`, P10.H `"@type":"ImageObject"`
- Conflicting evidence: [FETCH] The WebPage URL in the structured data differs from the canonical above. Locator: P10.H `"url":"https://www.stevens.edu/page-landing/academics-at-stevens"`

### P11: School of Computing | Stevens Institute of Technology

URL: https://www.stevens.edu/school-computing

- Canonical: [FETCH] P11.H `<link rel="canonical" href="https://www.stevens.edu/school-computing" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:02:52Z; no screenshot. [FETCH] Language: P11.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 155805 | 7778 |`
- Title: [FETCH] P11.H `<title data-next-head="">School of Computing  | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P11.H `<meta name="description" content="Discover Stevens’ School of Computing, leading the AI era with innovative programs in computer science, artificial intelligence, cybersecurity, and data science. Launching Fall 2026." data-next-head=""/>`
- H1: [FETCH] P11.H `<h1>School of Computing</h1>`
- H2 headings, in page order:
  - [FETCH] P11.H `<h2>Leading the <b>AI Era</b> </h2>`
  - [FETCH] P11.H `<h2>By the Numbers</h2>`
  - [FETCH] P11.H `<h2>Ready for What&#x27;s Next</h2>`
  - [FETCH] P11.H `<h2>Computing With Purpose</h2>`
  - [FETCH] P11.H `<h2>Next Steps</h2>`
- Action links in page content:
  - [FETCH] "Request Undergraduate Info" links to /admission-aid/undergraduate-admissions/request-undergraduate-info. Locator: P11.H `href="/admission-aid/undergraduate-admissions/request-undergraduate-info"` and P11.T `Request Undergraduate Info`
  - [FETCH] "Request Graduate Info" links to /admission-aid/graduate-admissions/request-graduate-info. Locator: P11.H `href="/admission-aid/graduate-admissions/request-graduate-info"` and P11.T `Request Graduate Info`
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 150 (internal 135, external 15). Page content only 19 (internal 19, external 0). Locator: P11.H. Check: counting script on 011-school-computing.html.
- Images: [FETCH] 4 `<img>` elements, 4 with non-empty alt text. Locator: P11.H. Check: counting script on 011-school-computing.html.
- Structured data: [FETCH] 3 items of types WebPage, CollegeOrUniversity, ImageObject. Locator: P11.H `"@type":"WebPage"`, P11.H `"@type":"CollegeOrUniversity"`, P11.H `"@type":"ImageObject"`
- Conflicting evidence: [FETCH] The WebPage URL in the structured data differs from the canonical above. Locator: P11.H `"url":"https://www.stevens.edu/page-minisite-landing/school-of-computing"`

### P12: Research Pillars | Stevens Institute of Technology

URL: https://www.stevens.edu/research/research-pillars

- Canonical: [FETCH] P12.H `<link rel="canonical" href="https://www.stevens.edu/research/research-pillars" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:02:53Z; no screenshot. [FETCH] Language: P12.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 152106 | 7458 |`
- Title: [FETCH] P12.H `<title data-next-head="">Research Pillars | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P12.H `<meta name="description" content="Discover the research priorities shaping Stevens. Explore the university&#x27;s research pillars and the questions driving work across disciplines." data-next-head=""/>`
- H1: [FETCH] P12.H `<h1>Research Pillars</h1>`
- H2 headings, in page order:
  - [FETCH] P12.H `<h2>Artificial Intelligence (AI)</h2>`
  - [FETCH] P12.H `<h2>Business &amp; Finance</h2>`
  - [FETCH] P12.H `<h2>Energy &amp; Sustainability</h2>`
  - [FETCH] P12.H `<h2>Health &amp; Medicine</h2>`
  - [FETCH] P12.H `<h2>Quantum Science &amp; Engineering</h2>`
  - [FETCH] P12.H `<h2>Security</h2>`
  - [FETCH] P12.H `<h2>Urban &amp; Coastal Resilience</h2>`
  - [FETCH] P12.H `<h2>Contact</h2>`
- Action links in page content: [FETCH] None. Check: counting script returns an empty `action_links` for 012-research-pillars.html.
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 145 (internal 130, external 15). Page content only 14 (internal 14, external 0). Locator: P12.H. Check: counting script on 012-research-pillars.html.
- Images: [FETCH] 8 `<img>` elements, 8 with non-empty alt text. Locator: P12.H. Check: counting script on 012-research-pillars.html.
- Structured data: [FETCH] 4 items of types WebPage, Organization, ImageObject, CollegeOrUniversity. Locator: P12.H `"@type":"WebPage"`, P12.H `"@type":"Organization"`, P12.H `"@type":"ImageObject"`, P12.H `"@type":"CollegeOrUniversity"`
- Conflicting evidence: [FETCH] The WebPage URL in the structured data differs from the canonical above. Locator: P12.H `"url":"https://www.stevens.edu/page-right-nav/research-pillars"`

### P13: Research Centers and Labs in New Jersey | Stevens Institute of Technology

URL: https://www.stevens.edu/research/research-centers-and-labs

- Canonical: [FETCH] P13.H `<link rel="canonical" href="https://www.stevens.edu/research/research-centers-and-labs" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:02:55Z; no screenshot. [FETCH] Language: P13.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 148108 | 7183 |`
- Title: [FETCH] P13.H `<title data-next-head="">Research Centers and Labs in New Jersey | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P13.H `<meta name="description" content="Explore New Jersey research centers and labs at Stevens advancing engineering, science, and technology innovation." data-next-head=""/>`
- H1: [FETCH] P13.H `<h1>Research Centers &amp; Labs</h1>`
- H2 headings, in page order:
  - [FETCH] P13.H `<h2>Our National Centers of Excellence </h2>`
  - [FETCH] P13.H `<h2>Additional Research Centers &amp; Labs at Stevens</h2>`
  - [FETCH] P13.H `<h2>Core Research Areas</h2>`
- Action links in page content: [FETCH] None. Check: counting script returns an empty `action_links` for 013-research-centers-and-labs.html.
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 146 (internal 130, external 16). Page content only 15 (internal 14, external 1). Locator: P13.H. Check: counting script on 013-research-centers-and-labs.html.
- Images: [FETCH] 4 `<img>` elements, 4 with non-empty alt text. Locator: P13.H. Check: counting script on 013-research-centers-and-labs.html.
- Structured data: [FETCH] 3 items of types WebPage, CollegeOrUniversity, ImageObject. Locator: P13.H `"@type":"WebPage"`, P13.H `"@type":"CollegeOrUniversity"`, P13.H `"@type":"ImageObject"`
- Conflicting evidence: [FETCH] The WebPage URL in the structured data differs from the canonical above. Locator: P13.H `"url":"https://www.stevens.edu/page-branding-landing/research-centers-and-labs"`

### P14: Partner with Us | Stevens Institute of Technology

URL: https://www.stevens.edu/research/partner-with-us

- Canonical: [FETCH] P14.H `<link rel="canonical" href="https://www.stevens.edu/research/partner-with-us" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:02:56Z; no screenshot. [FETCH] Language: P14.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 132919 | 5842 |`
- Title: [FETCH] P14.H `<title data-next-head="">Partner with Us | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P14.H `<meta name="description" content="Stevens welcomes interactions with start-up companies and established enterprises that are interested in collaborating to commercialize and develop Stevens innovations." data-next-head=""/>`
- H1: [FETCH] P14.H `<h1>Partner with Us</h1>`
- H2 headings, in page order:
  - [FETCH] P14.H `<h2>Partner with Stevens </h2>`
  - [FETCH] P14.H `<h2>Research Partnerships </h2>`
  - [FETCH] P14.H `<h2>Contact</h2>`
- Action links in page content: [FETCH] None. Check: counting script returns an empty `action_links` for 014-partner-with-us.html.
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 136 (internal 119, external 17). Page content only 5 (internal 3, external 2). Locator: P14.H. Check: counting script on 014-partner-with-us.html.
- Images: [FETCH] 1 `<img>` elements, 1 with non-empty alt text. Locator: P14.H. Check: counting script on 014-partner-with-us.html.
- Structured data: [FETCH] 3 items of types WebPage, CollegeOrUniversity, ImageObject. Locator: P14.H `"@type":"WebPage"`, P14.H `"@type":"CollegeOrUniversity"`, P14.H `"@type":"ImageObject"`
- Conflicting evidence: [FETCH] The WebPage URL in the structured data differs from the canonical above. Locator: P14.H `"url":"https://www.stevens.edu/page-branding-landing/partner-with-us"`

### P15: Why Stevens | Stevens Institute of Technology

URL: https://www.stevens.edu/info-for/why-stevens

- Canonical: [FETCH] P15.H `<link rel="canonical" href="https://www.stevens.edu/info-for/why-stevens" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:02:57Z; no screenshot. [FETCH] Language: P15.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 160933 | 8098 |`
- Title: [FETCH] P15.H `<title data-next-head="">Why Stevens | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P15.H `<meta name="description" content="Learn more about Stevens&#x27; unique blend of technological education and applied learning opportunities, as well as our vibrant campus located across the river from New York City." data-next-head=""/>`
- H1: [FETCH] P15.H `<h1>Why Stevens</h1>`
- H2 headings, in page order:
  - [FETCH] P15.H `<h2><b>ROI so good, it’s basically a hack.</b></h2>`
  - [FETCH] P15.H `<h2>By The Numbers</h2>`
  - [FETCH] P15.H `<h2>Home of AI disruptors, fintech rebels and cyber game-changers</h2>`
  - [FETCH] P15.H `<h2>NYC Dreams, Hoboken Hustle</h2>`
  - [FETCH] P15.H `<h2>Find Your Program</h2>`
  - [FETCH] P15.H `<h2>Facts and Statistics</h2>`
  - [FETCH] P15.H `<h2>Areas of Study at Stevens</h2>`
  - [FETCH] P15.H `<h2> </h2>`
  - [FETCH] P15.H `<h2>Ready to Learn More?</h2>`
- Action links in page content:
  - [FETCH] "Visit Campus" links to /admission-aid/visit-stevens. Locator: P15.H `href="/admission-aid/visit-stevens"` and P15.T `Visit Campus`
  - [FETCH] "Request Undergraduate Info" links to /admission-aid/undergraduate-admissions/request-undergraduate-info. Locator: P15.H `href="/admission-aid/undergraduate-admissions/request-undergraduate-info"` and P15.T `Request Undergraduate Info`
  - [FETCH] "Request Graduate Info" links to https://gradadmissions.stevens.edu/register/inquire. Locator: P15.H `href="https://gradadmissions.stevens.edu/register/inquire"` and P15.T `Request Graduate Info`
  - [FETCH] "Apply Now" links to https://www.stevens.edu/apply. Locator: P15.H `href="https://www.stevens.edu/apply"` and P15.T `Apply Now`
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 146 (internal 129, external 17). Page content only 15 (internal 13, external 2). Locator: P15.H. Check: counting script on 015-why-stevens.html.
- Images: [FETCH] 13 `<img>` elements, 12 with non-empty alt text. Locator: P15.H. Check: counting script on 015-why-stevens.html.
- Structured data: [FETCH] 3 items of types WebPage, CollegeOrUniversity, ImageObject. Locator: P15.H `"@type":"WebPage"`, P15.H `"@type":"CollegeOrUniversity"`, P15.H `"@type":"ImageObject"`
- Conflicting evidence: [FETCH] The WebPage URL in the structured data differs from the canonical above. Locator: P15.H `"url":"https://www.stevens.edu/page-branding-landing/why-stevens"`

### P16: By the Numbers - Stevens Institute of Technology | Stevens Institute of Technology

URL: https://www.stevens.edu/discover-stevens/stevens-by-the-numbers

- Canonical: [FETCH] P16.H `<link rel="canonical" href="https://www.stevens.edu/discover-stevens/stevens-by-the-numbers" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:02:58Z; no screenshot. [FETCH] Language: P16.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 130498 | 5220 |`
- Title: [FETCH] P16.H `<title data-next-head="">By the Numbers - Stevens Institute of Technology | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P16.H `<meta name="description" content="Stevens has been defining the future for more than 150 years, but you don’t have to just take our word for it. Year after year, we continue to be recognized among the nation’s premier research universities by college guides and industry publications. " data-next-head=""/>`
- H1: [FETCH] P16.H `<h1>Stevens By the Numbers </h1>`
- H2 headings, in page order:
  - [FETCH] P16.H `<h2>Rankings and Recognition </h2>`
  - [FETCH] P16.H `<h2>Facts and Statistics </h2>`
- Action links in page content: [FETCH] None. Check: counting script returns an empty `action_links` for 016-stevens-by-the-numbers.html.
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 133 (internal 118, external 15). Page content only 2 (internal 2, external 0). Locator: P16.H. Check: counting script on 016-stevens-by-the-numbers.html.
- Images: [FETCH] 3 `<img>` elements, 3 with non-empty alt text. Locator: P16.H. Check: counting script on 016-stevens-by-the-numbers.html.
- Structured data: [FETCH] 3 items of types WebPage, CollegeOrUniversity, ImageObject. Locator: P16.H `"@type":"WebPage"`, P16.H `"@type":"CollegeOrUniversity"`, P16.H `"@type":"ImageObject"`
- Conflicting evidence: [FETCH] The WebPage URL in the structured data differs from the canonical above. Locator: P16.H `"url":"https://www.stevens.edu/page-landing/stevens-by-the-numbers"`

### P17: Information for Parents and Families | Stevens Institute of Technology

URL: https://www.stevens.edu/information-for-parents-and-families

- Canonical: [FETCH] P17.H `<link rel="canonical" href="https://www.stevens.edu/information-for-parents-and-families" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:02:59Z; no screenshot. [FETCH] Language: P17.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 145123 | 6931 |`
- Title: [FETCH] P17.H `<title data-next-head="">Information for Parents and Families  | Stevens Institute of Technology</title>`
- Meta description: [FETCH] None in the static HTML. Check: `grep -c 'name="description"' 017-information-for-parents-and-families.html` returns 0.
- H1: [FETCH] P17.H `<h1>Information for Parents and Families </h1>`
- H2 headings: [FETCH] None in the static HTML; it has 5 H3 headings. Check: counting script returns h2 0, and `grep -oE '<h3[ >]' 017-information-for-parents-and-families.html | wc -l` returns 5.
- Action links in page content:
  - [FETCH] "Visit Campus" links to /admission-aid/undergraduate-admissions/visit-campus. Locator: P17.H `href="/admission-aid/undergraduate-admissions/visit-campus"` and P17.T `Visit Campus`
  - [FETCH] "Visit Campus" links to /admission-aid/visit-stevens. Locator: P17.H `href="/admission-aid/visit-stevens"` and P17.T `Visit Campus`
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 149 (internal 127, external 22). Page content only 18 (internal 11, external 7). Locator: P17.H. Check: counting script on 017-information-for-parents-and-families.html.
- Images: [FETCH] 2 `<img>` elements, 2 with non-empty alt text. Locator: P17.H. Check: counting script on 017-information-for-parents-and-families.html.
- Structured data: [FETCH] 3 items of types WebPage, Organization, CollegeOrUniversity. Locator: P17.H `"@type":"WebPage"`, P17.H `"@type":"Organization"`, P17.H `"@type":"CollegeOrUniversity"`
- Conflicting evidence: [FETCH] The WebPage URL in the structured data differs from the canonical above. Locator: P17.H `"url":"https://www.stevens.edu/page-right-nav/information-for-parents-and-families"`

### P18: Corporate Relations. - Stevens Institute of Technology | Stevens Institute of Technology

URL: https://www.stevens.edu/corporate-relations

- Canonical: [FETCH] P18.H `<link rel="canonical" href="https://www.stevens.edu/corporate-relations" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:03:00Z; no screenshot. [FETCH] Language: P18.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 161569 | 8660 |`
- Title: [FETCH] P18.H `<title data-next-head="">Corporate Relations. - Stevens Institute of Technology  | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P18.H `<meta name="description" content="Corporations can engage with Stevens for sponsored research, talent recruitment, corporate education, corporate and foundation partnerships and more. Learn more about how Stevens can help organizations meet their goals. " data-next-head=""/>`
- H1: [FETCH] P18.H `<h1>Corporate Relations</h1>`
- H2 headings, in page order:
  - [FETCH] P18.H `<h2>Collaborate with Stevens</h2>`
  - [FETCH] P18.H `<h2>Engage with Stevens </h2>`
  - [FETCH] P18.H `<h2>Why Partner with Stevens? </h2>`
  - [FETCH] P18.H `<h2>Partner Spotlight: PSEG</h2>`
  - [FETCH] P18.H `<h2>Contact </h2>`
- Action links in page content:
  - [FETCH] "Contact Gregory Townsend" links to /cdn-cgi/l/email-protection#2d4a59425a435e48436d5e59485b48435e03484958. Locator: P18.H `href="/cdn-cgi/l/email-protection#2d4a59425a435e48436d5e59485b48435e03484958"` and P18.T `Contact Gregory Townsend`
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 147 (internal 132, external 15). Page content only 16 (internal 16, external 0). Locator: P18.H. Check: counting script on 018-corporate-relations.html.
- Images: [FETCH] 9 `<img>` elements, 9 with non-empty alt text. Locator: P18.H. Check: counting script on 018-corporate-relations.html.
- Structured data: [FETCH] 3 items of types WebPage, CollegeOrUniversity, ImageObject. Locator: P18.H `"@type":"WebPage"`, P18.H `"@type":"CollegeOrUniversity"`, P18.H `"@type":"ImageObject"`
- Conflicting evidence: [FETCH] The WebPage URL in the structured data differs from the canonical above. Locator: P18.H `"url":"https://www.stevens.edu/page-minisite-landing/corporate-relations"`

### P19: Stevens Research Enterprise Sets New Records | Stevens Institute of Technology

URL: https://www.stevens.edu/news/stevens-research-enterprise-sets-new-records

- Canonical: [FETCH] P19.H `<link rel="canonical" href="https://www.stevens.edu/news/stevens-research-enterprise-sets-new-records" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:03:02Z; no screenshot. [FETCH] Language: P19.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 164712 | 9938 |`
- Title: [FETCH] P19.H `<title data-next-head="">Stevens Research Enterprise Sets New Records  | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P19.H `<meta name="description" content="Record research funding, conferred Ph.D.’s and major faculty awards reflect the university’s growing research momentum and high-impact work " data-next-head=""/>`
- H1: [FETCH] P19.H `<h1>Stevens Research Enterprise Sets New Records </h1>`
- H2 headings, in page order:
  - [FETCH] P19.H `<h2><b>Research with far-reaching impact</b> </h2>`
  - [FETCH] P19.H `<h2><b>Expanding research infrastructure</b> </h2>`
  - [FETCH] P19.H `<h2>Related Stories</h2>`
  - [FETCH] P19.H `<h2>Stevens News</h2>`
- Action links in page content: [FETCH] None. Check: counting script returns an empty `action_links` for 019-stevens-research-enterprise-sets-new-records.html.
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 155 (internal 140, external 15). Page content only 24 (internal 24, external 0). Locator: P19.H. Check: counting script on 019-stevens-research-enterprise-sets-new-records.html.
- Images: [FETCH] 3 `<img>` elements, 3 with non-empty alt text. Locator: P19.H. Check: counting script on 019-stevens-research-enterprise-sets-new-records.html.
- Structured data: [FETCH] 3 items of types WebPage, CollegeOrUniversity, NewsArticle. Locator: P19.H `"@type":"WebPage"`, P19.H `"@type":"CollegeOrUniversity"`, P19.H `"@type":"NewsArticle"`
- Conflicting evidence: None observed between the canonical and the structured data URL. [FETCH] P19.H `"url":"https://www.stevens.edu/news/stevens-research-enterprise-sets-new-records"`

### P20: Hongjun Wang | Stevens Institute of Technology

URL: https://www.stevens.edu/profile/hwang2

- Canonical: [FETCH] P20.H `<link rel="canonical" href="https://www.stevens.edu/profile/hwang2" data-next-head=""/>`
- Evidence: static HTML and extracted text, retrieved 2026-11-09T00:03:03Z; no screenshot. [FETCH] Language: P20.H `<html lang="en">`. [FETCH] Bytes and visible text characters: L `| 148156 | 11042 |`
- Title: [FETCH] P20.H `<title data-next-head="">Hongjun Wang | Stevens Institute of Technology</title>`
- Meta description: [FETCH] P20.H `<meta name="description" content="George Meade Bond Professor of Biomedical Engineering" data-next-head=""/>`
- H1: [FETCH] P20.H `<h1>Hongjun Wang</h1>`
- H2 headings, in page order:
  - [FETCH] P20.H `<h2>Education</h2>`
  - [FETCH] P20.H `<h2>Research</h2>`
  - [FETCH] P20.H `<h2>Experience</h2>`
  - [FETCH] P20.H `<h2>Institutional Service</h2>`
  - [FETCH] P20.H `<h2>Professional Service</h2>`
  - [FETCH] P20.H `<h2>Honors and Awards</h2>`
  - [FETCH] P20.H `<h2>Professional Societies</h2>`
  - [FETCH] P20.H `<h2>Patents and Inventions</h2>`
  - [FETCH] P20.H `<h2>Selected Publications</h2>`
  - [FETCH] P20.H `<h2>Courses</h2>`
- Action links in page content: [FETCH] None. Check: counting script returns an empty `action_links` for 020-hwang2.html.
- Header and footer action links: the shared set listed under Site view.
- Links: [FETCH] Whole page 133 (internal 117, external 16). Page content only 2 (internal 1, external 1). Locator: P20.H. Check: counting script on 020-hwang2.html.
- Images: [FETCH] 1 `<img>` elements, 1 with non-empty alt text. Locator: P20.H. Check: counting script on 020-hwang2.html.
- Structured data: [FETCH] 4 items of types WebPage, CollegeOrUniversity, ImageObject, Person. Locator: P20.H `"@type":"WebPage"`, P20.H `"@type":"CollegeOrUniversity"`, P20.H `"@type":"ImageObject"`, P20.H `"@type":"Person"`
- Conflicting evidence: None observed between the canonical and the structured data URL. [FETCH] P20.H `"url":"https://www.stevens.edu/profile/hwang2"`

## Site view

Built only from the 18 captured pages. P07 is no data and is not part of any count here.

### Navigation the pages share

- [FETCH] The header is the same on 18 of 18 pages once the `is-active` and `is-active-path` class names and the spaces they leave are removed. It holds 96 links on P02, of which 93 distinct address and label pairs are on all 18 pages. Locator: P03.H `is-active-path`. Check: counting script, `header_sha` on every page. [INFER] Those class names appear to mark the section of the site the page belongs to.
- [FETCH] The footer is byte-identical on 18 of 18 pages, with 35 links. Locator: P02.H `<footer class="footer_cc--footer__4_QNh">`. Check: counting script, `footer_sha` on every page.
- [FETCH] After the skip link, the header's text starts with three action links. Locator: P02.T `Skip to Content`, P02.T `Request Info`, P02.T `Visit` and P02.T `Apply`
- [FETCH] Header menu buttons, in page order: Info For, Academics, Discover Stevens, Student Life, New Students, Supporting Your Journey, Research, Admission & Aid. Locator: P02.H `Info For</button>`, P02.H `Academics</button>`, P02.H `Discover Stevens</button>`, P02.H `Student Life</button>`, P02.H `New Students</button>`, P02.H `Supporting Your Journey</button>`, P02.H `Research</button>`, P02.H `Admission &amp; Aid</button>`
- [FETCH] In the header's text, audience labels follow Info For. Locator: P02.T `Info For`, P02.T `Future Students`, P02.T `Parents and Families` and P02.T `High School Counselors`

### Action links in the header and footer

The same links are on all 18 pages and form part of every page record.

- [FETCH] The header has 11 action links on each page, 8 distinct by address and label. Check: counting script, `header_action_links` on every page.
  - [FETCH] "Request Info" links to /admission-aid/request-information, 2 times. Locator: P02.H `href="/admission-aid/request-information"` and P02.T `Request Info`
  - [FETCH] "Visit" links to /admission-aid/visit-stevens, 2 times. Locator: P02.H `href="/admission-aid/visit-stevens"` and P02.T `Visit`
  - [FETCH] "Apply" links to /apply, 2 times. Locator: P02.H `href="/apply"` and P02.T `Apply`
  - [FETCH] "How to Apply" links to /admission-aid/undergraduate-admissions/how-to-apply. Locator: P02.H `href="/admission-aid/undergraduate-admissions/how-to-apply"` and P02.T `How to Apply`
  - [FETCH] "Visit Campus" links to /admission-aid/undergraduate-admissions/visit-campus. Locator: P02.H `href="/admission-aid/undergraduate-admissions/visit-campus"` and P02.T `Visit Campus`
  - [FETCH] "Apply to a Graduate Program" links to /admission-aid/graduate-admissions/apply-grad/apply-to-a-grad-program. Locator: P02.H `href="/admission-aid/graduate-admissions/apply-grad/apply-to-a-grad-program"` and P02.T `Apply to a Graduate Program`
  - [FETCH] "Contact Financial Aid" links to /admission-aid/tuition-financial-aid/contact-financial-aid. Locator: P02.H `href="/admission-aid/tuition-financial-aid/contact-financial-aid"` and P02.T `Contact Financial Aid`
  - [FETCH] "Visit Us" links to /admission-aid/visit-stevens. Locator: P02.H `href="/admission-aid/visit-stevens"` and P02.T `Visit Us`
- [FETCH] The footer has 2 action links on each page. Check: counting script, `footer_action_links` on every page.
  - [FETCH] "Visit" links to /admission-aid/visit-stevens. Locator: P02.H `href="/admission-aid/visit-stevens"` and P02.T `Visit`
  - [FETCH] "Apply" links to /apply. Locator: P02.H `href="/apply"` and P02.T `Apply`

### Page templates

- [FETCH] Each page's `__NEXT_DATA__` block names its route. The 18 pages use 7 routes:
  - P02, P13, P14, P15. Locator: P02.H `"page":"/page-branding-landing/[slug]"`
  - P03, P04, P05, P06, P11, P18. Locator: P03.H `"page":"/page-minisite-landing/[slug]"`
  - P08, P09. Locator: P08.H `"page":"/program/[slug]"`
  - P10, P16. Locator: P10.H `"page":"/page-landing/[slug]"`
  - P12, P17. Locator: P12.H `"page":"/page-right-nav/[slug]"`
  - P19. Locator: P19.H `"page":"/news/[slug]"`
  - P20. Locator: P20.H `"page":"/profile/[slug]"`
- [FETCH] On 14 of 18 pages, the WebPage URL in the structured data differs from the canonical, and its first path segment is the page's route; each page record above quotes it.
- [INFER] From the two lines above: each route looks like a separate content template behind the page, so these pages show 7 templates. Program, news and profile pages keep their template in their public address; the others do not.
- [FETCH] 3 pages have an `<aside>` element in page content. Locator: P12.H `<aside class="right-nav-menu_cc--right-nav-menu__XMNFq">`, P17.H `<aside class="right-nav-menu_cc--right-nav-menu__XMNFq">`, P20.H `<aside class="chapter-nav_cc--chapter-nav__r06P_">`

### Which pages represent the prototype's page types

- [INFER] Program: P08, P09, from their addresses under /program/. P07, the Program Finder, is no data. Locator: P08.H `<link rel="canonical" href="https://www.stevens.edu/program/computer-science-bachelor-degree" data-next-head=""/>`, P09.H `<link rel="canonical" href="https://www.stevens.edu/program/computer-science-masters" data-next-head=""/>`
- [INFER] Admissions: P02, P03, P04, P05, P06, from their addresses at /admissions or under /admission-aid/. Locator: P02.H `<link rel="canonical" href="https://www.stevens.edu/admissions" data-next-head=""/>`, P03.H `<link rel="canonical" href="https://www.stevens.edu/admission-aid/undergraduate-admissions" data-next-head=""/>`, P04.H `<link rel="canonical" href="https://www.stevens.edu/admission-aid/graduate-admissions" data-next-head=""/>`, P05.H `<link rel="canonical" href="https://www.stevens.edu/admission-aid/tuition-financial-aid" data-next-head=""/>`, P06.H `<link rel="canonical" href="https://www.stevens.edu/admission-aid/visit-stevens" data-next-head=""/>`
- [INFER] Research: P12, P13, P14, from their addresses under /research/. Locator: P12.H `<link rel="canonical" href="https://www.stevens.edu/research/research-pillars" data-next-head=""/>`, P13.H `<link rel="canonical" href="https://www.stevens.edu/research/research-centers-and-labs" data-next-head=""/>`, P14.H `<link rel="canonical" href="https://www.stevens.edu/research/partner-with-us" data-next-head=""/>`
- Home: not in this batch. [RAW] I `Page record: home page`

### Images and forms

- [FETCH] Of the 111 `<img>` elements on the 18 pages, 110 load from images.stevens.edu and 1, on P15, from img.youtube.com. None was fetched. Locator: P02.H `https://images.stevens.edu/` and P15.H `https://img.youtube.com/`. Check: counting script, `img_hosts` on every page.
- [FETCH] The structured data names two further image hosts. Locator: P02.H `"image":"https://images.ctfassets.net/` and P04.H `"contentUrl":"https://downloads.ctfassets.net/`
- [FETCH] 0 of 18 pages have a `<form>` element in the static HTML. Check: counting script, `forms` on every page.
- [FETCH] P03 and P04 have a form placeholder element with no `<form>` inside the static HTML, so the form itself is no data. Locator: P03.H `<div class="slate-form_cc--slate-form__xYKpt">`, P04.H `<div class="slate-form_cc--slate-form__xYKpt">`
- [FETCH] P08 and P09 offer Request Information as a `<button>`, which is not a link and so is not in their action links. Locator: P08.H `Request Information</button>`, P09.H `Request Information</button>`

## What this evidence cannot show

- Content added by JavaScript. The script does not run JavaScript. [FETCH] 18 of 18 pages carry a `__NEXT_DATA__` block. Locator: P02.H `__NEXT_DATA__`. [INFER] That block is a Next.js data payload, so more may appear in a browser than these files record.
- Screenshots and visual design. None was taken, so layout, colour and imagery as a visitor sees them are no data.
- Computed styles. No stylesheet was fetched, so applied fonts, colours and spacing are no data.
- Pages not captured. P07 is no data; the home page is in I, and the rest of the site, online.stevens.edu and undergradadmissions.stevens.edu are outside this batch.

## Discovered logo and CSS URLs

Listed for the member to approve or decline before anything fetches them. None was fetched.

- [FETCH] Icon files: P02.H `href="/favicon/apple-touch-icon.png"`, P02.H `href="/favicon/favicon-32x32.png"`, P02.H `href="/favicon/favicon-16x16.png"`, P02.H `href="/favicon/safari-pinned-tab.svg"`
- [FETCH] Logo named in the structured data: P02.H `"logo":"https://www.stevens.edu/favicon/mstile-150x150.png"`
- [FETCH] The header and footer logos are inline SVGs with no address of their own. Locator: P02.H `class="big-logo"`, P02.H `class="small-logo"` and P02.H `class="footer_logo__iXql1"`
- [FETCH] One image is labelled as an official mark, on P16. Locator: P16.H `alt="Stevens Institute of Technology Official Seal"` and P16.H `https://images.stevens.edu/mviowpldu823/b3c55ddba47d5f9759e117af5705dcd1/c9e9aca64166c36bafa9392f83a8d28c/Stevens_Institute_of_Technology_Official_Seal.jpg`
- [INFER] Two other images are captioned as photographs of the seal on the campus gate, not logo files, on P15 and P18. Locator: P15.H `alt="Stevens seal on entrance gate with campus in background"`
- [FETCH] 21 distinct site stylesheets across the 18 pages:
  - P02.H `href="/_next/static/css/f4fcd9fac7d29570.css"`
  - P02.H `href="/_next/static/css/7c81f1e1351f6790.css"`
  - P02.H `href="/_next/static/css/6353ff0ae18d55f4.css"`
  - P02.H `href="/_next/static/css/0f049e38487c295a.css"`
  - P02.H `href="/_next/static/css/d84c3851929f3d14.css"`
  - P02.H `href="/_next/static/css/eee39affda44a84d.css"`
  - P02.H `href="/_next/static/css/c1cc37874248cc6d.css"`
  - P02.H `href="/_next/static/css/795d7e0e357cdd82.css"`
  - P03.H `href="/_next/static/css/47ee5e3319b726ea.css"`
  - P03.H `href="/_next/static/css/50eae522d94b8470.css"`
  - P03.H `href="/_next/static/css/d533288b7726ca53.css"`
  - P03.H `href="/_next/static/css/958273333c1f2823.css"`
  - P03.H `href="/_next/static/css/efc0ef71cd0e086c.css"`
  - P03.H `href="/_next/static/css/22a08bc9513bcab9.css"`
  - P08.H `href="/_next/static/css/9f787dce9c60a586.css"`
  - P10.H `href="/_next/static/css/eab6fff03892083b.css"`
  - P12.H `href="/_next/static/css/d9ad65759e92786e.css"`
  - P12.H `href="/_next/static/css/294858e6cec51262.css"`
  - P19.H `href="/_next/static/css/dce4a040f843a593.css"`
  - P19.H `href="/_next/static/css/3762651bea5e73b2.css"`
  - P20.H `href="/_next/static/css/1fe2580a7323dfd4.css"`
- [FETCH] 3 preloaded font files:
  - P02.H `href="/fonts/saira-extra-condensed-v11-latin-700.woff2"`
  - P02.H `href="/fonts/saira-extra-condensed-v11-latin-regular.woff2"`
  - P02.H `href="/fonts/bitter-v28-latin-regular.woff2"`

## Author and human decisions

Review results live in the review records linked from the Task Result. Write no review status, table or verdict in this package.

- Author: Website role, carried out by claude-opus-5-5 in Claude Code VS Code session 3df9da61-e847-47d2-8529-eed55de68370.
- Human decisions: on 2026-11-08 the member approved fetching exactly 20 URLs, in two messages because the first reached the host cut off; the approval is quoted verbatim in the fetch log.
- Open for the member: whether to approve any of the discovered logo and CSS URLs, and whether Program Finder (P07) needs another route, since it exceeded this tool's limit.
- Unperformed external actions: no crawl, no paid provider call, no further fetch, no publication.
