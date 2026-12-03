# Capture pack: online.stevens.edu

Assignment: [[AI Team/Sessions/assignments/2026-11-07t113009z-stevens-crawl-plan-website-02|2026-11-07t113009z-stevens-crawl-plan-website-02]]
Task: [[Projects/Active/Stevens online presence audit/_tasks/size-online-programs-site|Size online programs site]]
Fetch log: [[Projects/Active/Stevens online presence audit/deliverables/online-fetch-log|online-fetch-log]]
Shape: [[Workspaces/AI Marketing Hub/Templates/TM-023-website-evidence-package|TM-023 Website Evidence Package]]

## Evidence files

Every locator below names one of these four saved files and quotes text that appears in it verbatim, between backticks. Counts name the command that reproduces them, run inside the folder. All four were retrieved on 2026-11-07 by `capture-pages.py` under the member's approval recorded in the fetch log. Saved files are under `Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t113009z-stevens-crawl-plan-website-02/`; their SHA-256 values are in the fetch log.

| Key | Source URL | File | Retrieved (UTC) |
| --- | --- | --- | --- |
| H | https://online.stevens.edu/ | `001-index.html` | 2026-11-07T11:37:00Z |
| T | https://online.stevens.edu/ (visible text) | `001-index.txt` | 2026-11-07T11:37:00Z |
| R | https://online.stevens.edu/robots.txt | `002-robots.txt` | 2026-11-07T11:37:00Z |
| S | https://online.stevens.edu/sitemap.xml | `003-sitemap.xml` | 2026-11-07T11:37:01Z |

## Assignment and coverage

- Question, intended downstream use and selected modules: How large is online.stevens.edu, and what page cap should its DataForSEO crawl use? Downstream use: the whole-site crawl plan, and first evidence for the brand, audience and SEO tasks. Selected modules: Assignment and coverage, robots policy, Site views, Page record (home page), discovered logo and CSS URLs. Observed design proposal: not selected.
- Site, allowed paths, locale, dates and excluded effects: https://online.stevens.edu only; exactly the three approved URLs; page language `en`; retrieved 2026-11-07. Excluded: any other URL, any crawl, any paid tool, JavaScript rendering, screenshots.
- Required evidence and output owner: the four saved files and the fetch log; output owner is the Website role under the Assignment above.
- Fetch-log criterion: "Rows with a response outside 2xx or a redirect, and rows refused by robots.txt are no data. Rows marked robots unavailable or unparsable, errors, responses over 5 MB and HTML under 200 visible characters are no data too. Successful robots.txt rows describe the policy; they are not site-page evidence." All three rows returned 200 with no flag, so none is no data.
- Rights/handling and supplied approved Brand version: public pages of the client's own site, saved for analysis inside this Project only. No approved Brand version exists.

| Page identity | Discovered | Selected | Attempted | Captured | Body read | Visual inspected | Exact evidence/date | Gap or exclusion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| https://online.stevens.edu/ | Linked from the www home page (accepted initial capture pack) | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | H, T; 2026-11-07T11:37:00Z | Content added only by JavaScript is not observed; no screenshot |
| https://online.stevens.edu/robots.txt | Approved by member | Yes | Yes | Yes, 200 | Yes | Not applicable | R; 2026-11-07T11:37:00Z | Policy evidence only |
| https://online.stevens.edu/sitemap.xml | Approved by member; also named in robots.txt | Yes | Yes | Yes, 200 | Yes, parsed | Not applicable | S; 2026-11-07T11:37:01Z | None |
| The other 106 URLs listed in the sitemap | Listed in S | No | No | No | No | No | S | no data: not fetched |

## Prior work disposition

| Imported source or manifest | What it supports | Evidence label and locator | Disposition: use, needs checking or leave out | Reason or follow-up task |
| --- | --- | --- | --- | --- |
| None | Nothing | no data | Not applicable | No prior work for Stevens was supplied or imported |

## robots.txt (policy, not page evidence)

- [FETCH] All crawlers may crawl everything. Locator: R `User-agent: *` and R `Allow: /`
- [FETCH] It names the sitemap captured here. Locator: R `Sitemap: https://online.stevens.edu/sitemap.xml`
- [FETCH] It sets no crawl delay and names no specific crawler. Check: `grep -ci 'crawl-delay\|gptbot' 002-robots.txt` returns 0.

## Site views: sitemap structure

- [FETCH] The sitemap is a single page list. Locator: S `<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">`. Check: `grep -c '<sitemap>' 003-sitemap.xml` returns 0.
- [FETCH] It lists 107 URLs, all on online.stevens.edu over https, each ending in a slash, none listed twice. Locator: S `<loc>https://online.stevens.edu/</loc>`. Check: `grep -c '<loc>' 003-sitemap.xml` returns 107.
- [FETCH] 70 of the 107 are blog posts. Locator: S `<loc>https://online.stevens.edu/blog/`. Check: `grep -oE '<loc>https://online\.stevens\.edu/blog/' 003-sitemap.xml | wc -l` returns 70.
- [FETCH] Other sections include 8 certificate pages, 5 topic pages and 2 program pages, plus single pages for each online master's degree, admissions, tuition, outcomes, employer sponsorship and corporate partners. Locator: S `<loc>https://online.stevens.edu/employer-sponsorship/</loc>` and S `<loc>https://online.stevens.edu/corporate-partners/</loc>`. Check: `grep -oE '<loc>https://online\.stevens\.edu/certificates/' 003-sitemap.xml | wc -l` returns 8.
- [FETCH] `lastmod` dates run from 2021-06-03 to 2026-11-05 and vary by page. Earliest: S `<lastmod>2021-06-03</lastmod>`. Latest: S `<lastmod>2026-11-05</lastmod>`. Check: `grep -oE '<lastmod>[^<]+' 003-sitemap.xml | sort | sed -n '1p;$p'`.
- [FETCH] 106 URLs say `weekly` and the home page says `daily`. Locator: S `<changefreq>weekly</changefreq>`. Check: `grep -c '<changefreq>weekly</changefreq>' 003-sitemap.xml` returns 106.
- [INFER] Unlike the www sitemap recorded in the accepted initial capture pack, where every page shares one generation time, this sitemap carries dates that look like real per-page edit dates. To be compared in the SEO health audit.

## Page record: home page

- Original URL and canonical: [FETCH] H `<link rel="canonical" href="https://online.stevens.edu/">`
- Evidence types, dates and locale: static HTML and extracted text, retrieved 2026-11-07T11:37:00Z; no screenshot. [FETCH] H `<html lang="en"`. [FETCH] The fetch log records 8,765 visible text characters.
- Title and metadata:
  - [FETCH] Title: H `<title>Stevens Online | Online Master's Degrees &amp; Certificates</title>`
  - [FETCH] Meta description: H `content="Stevens Online offers accredited online master's degrees and graduate certificates from Stevens Institute of Technology - 100% online for working professionals."`
  - [FETCH] One H1, "Stevens Online & Corporate Education". Locator: H `Stevens Online &amp;<br>Corporate Education`. Check: `grep -c '<h1' 001-index.html` returns 1.
  - [FETCH] One structured data block, of type EducationalOrganization, naming Stevens Institute of Technology as the parent organization. Locator: H `"@type":"EducationalOrganization"` and H `"parentOrganization":{"@type":"CollegeOrUniversity","name":"Stevens Institute of Technology"`
  - [FETCH] That block links Stevens to its official profiles. Locator: H `"sameAs":["https://www.stevens.edu","https://www.linkedin.com/school/stevens-institute-of-technology/"`
  - [INFER] The accepted initial capture pack records that the www home page's structured data has no such profile links. The online site's structured data is the more complete of the two. To be weighed in the SEO and AI search tasks.
- Audiences the page names:
  - [FETCH] It splits visitors into learners and employers. Locator: T `For learners` and T `For employers`
  - [FETCH] An employer section offers workforce partnerships. Locator: T `Partner with Stevens to develop your workforce`
  - [INFER] This is the first Stevens page captured so far with an explicit path for employers, the member's second audience.
- Claims the page makes, quoted and not verified:
  - [FETCH] T `Expanding and building on 150 years of exceptional technology education`
  - [FETCH] T `Three graduate courses, 9 credits, $5,250 tuition.`
  - [FETCH] T `#1 In NJ for` followed by T `Graduate Earnings` and the source line T `U.S. Dept. of Education 2025`
- Links: [FETCH] 71 links to 54 distinct addresses. Check: `grep -oE '<a [^>]*href="' 001-index.html | wc -l` returns 71.

## Discovered logo and CSS URLs

Listed for the member to approve or decline before the brand and messaging task fetches any of them. None was fetched.

- [FETCH] Logo files: H `/assets/logos/Stevens-CPE-logo-RGB_Linear-WHT.svg?v=20261105`, H `/assets/logos/Stevens-CPE-logo-RGB_Primary-WHT.svg?v=20261105`, H `/assets/logos/Stevens-CPE-logo-RGB_Abbreviated-WHT.svg?v=20261105`, and the structured data logo H `https://online.stevens.edu/assets/logos/Stevens-CPE-logo-RGB_Primary-4C.svg`
- [FETCH] Site stylesheet: H `/assets/index-BtAdbgAN.css`
- [FETCH] Two stylesheets from a third-party chat tool: H `https://aiden.learnwise.ai/notification_cards.css`. These are not Stevens brand files.

## Proposed page cap for the DataForSEO crawl

For the member to decide, inside the whole-site crawl plan.

- [INFER] The sitemap lists 107 pages. A crawl that follows links may find more, such as blog tag or paging pages; that number is no data until a crawl runs.
- Proposal: cap the online.stevens.edu crawl at 300 pages, roughly three times the sitemap, so the cap bounds the cost without cutting the crawl short. At the rate the crawl plan will verify, this costs well under a dollar.

## Author and human decisions

Review results live in the review records linked from the Task Result. Write no review status, table or verdict in this package.

- Author: Website role, carried out by claude-opus-5-5 in Claude Code VS Code session 0ec735d6-6bf7-4377-b92b-98540900c5eb.
- Human decisions: on 2026-11-07 the member approved fetching exactly nine URLs, three of them on this host; the approval is quoted verbatim in the fetch log. The member chose earlier the same day to include this host in the crawl.
- Unperformed external actions: no crawl, no paid provider call, no further fetch, no publication.
