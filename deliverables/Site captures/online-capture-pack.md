# Capture pack: online.stevens.edu

Assignment: [[AI Team/Sessions/assignments/2026-11-07t113009z-stevens-crawl-plan-website-02|2026-11-07t113009z-stevens-crawl-plan-website-02]]
Task: [[Projects/Active/Stevens online presence audit/_tasks/size-online-programs-site|Size online programs site]]
Fetch log: [[Projects/Active/Stevens online presence audit/deliverables/online-fetch-log|online-fetch-log]]
Shape: [[Workspaces/AI Marketing Hub/Templates/TM-023-website-evidence-package|TM-023 Website Evidence Package]]

## Evidence files

Every locator below names one of these files and quotes text that appears in it verbatim, between backticks. Checks name the command that reproduces a number, run inside the fetch folder. SHA-256 values for the saved files are in L.

| Key | What it is | File | Label when cited |
| --- | --- | --- | --- |
| H | https://online.stevens.edu/, retrieved 2026-11-07T11:37:00Z | `Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t113009z-stevens-crawl-plan-website-02/001-index.html` | [FETCH] |
| T | Its visible text | `.../2026-11-07t113009z-stevens-crawl-plan-website-02/001-index.txt` | [FETCH] |
| R | https://online.stevens.edu/robots.txt, retrieved 2026-11-07T11:37:00Z | `.../2026-11-07t113009z-stevens-crawl-plan-website-02/002-robots.txt` | [FETCH] |
| S | https://online.stevens.edu/sitemap.xml, retrieved 2026-11-07T11:37:01Z | `.../2026-11-07t113009z-stevens-crawl-plan-website-02/003-sitemap.xml` | [FETCH] |
| L | This Assignment's fetch log | `Projects/Active/Stevens online presence audit/deliverables/online-fetch-log.md` | [FETCH] |
| I | The accepted initial capture pack for www.stevens.edu | `Projects/Active/Stevens online presence audit/deliverables/initial-capture-pack.md` | [RAW] |
| A | The closed handoff of the member's other chat, which recorded the member's audience answer | `AI Team/Sessions/handoffs/2026-11-07t114340z-stevens-report-scope.md` | [RAW] |

## Assignment and coverage

- Question, intended downstream use and selected modules: How large is online.stevens.edu, and what page cap should its DataForSEO crawl use? Downstream use: the whole-site crawl plan, and first evidence for the brand, audience and SEO tasks. Selected modules: Assignment and coverage, robots policy, Site views, Page record (home page), discovered logo and CSS URLs. Observed design proposal: not selected.
- Site, allowed paths, locale, dates and excluded effects: https://online.stevens.edu only; exactly the three approved URLs; page language `en`; retrieved 2026-11-07. Excluded: any other URL, any crawl, any paid tool, JavaScript rendering, screenshots.
- Required evidence and output owner: the saved files and the fetch log; output owner is the Website role under the Assignment above.
- Fetch-log criterion: "Rows with a response outside 2xx or a redirect, and rows refused by robots.txt are no data. Rows marked robots unavailable or unparsable, errors, responses over 5 MB and HTML under 200 visible characters are no data too. Successful robots.txt rows describe the policy; they are not site-page evidence." All three rows returned 200 with no flag, so none is no data.
- Rights/handling and supplied approved Brand version: public pages of the client's own site, saved for analysis inside this Project only. No approved Brand version exists.

| Page identity | Discovered | Selected | Attempted | Captured | Body read | Visual inspected | Exact evidence/date | Gap or exclusion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| https://online.stevens.edu/ | Linked from the www home page | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | H, T; 2026-11-07T11:37:00Z | Content added only by JavaScript is not observed; no screenshot |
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
- [FETCH] It has a single user-agent group, the general one, and no crawl delay. Check: `grep -c '^User-agent' 002-robots.txt` returns 1, and `grep -ci 'crawl-delay' 002-robots.txt` returns 0.

## Site views: sitemap structure

- [FETCH] The sitemap is a single page list. Locator: S `<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">`. Check: `grep -c '<sitemap>' 003-sitemap.xml` returns 0.
- [FETCH] It lists 107 URLs, all on online.stevens.edu over https, each ending in a slash, none listed twice. Locator: S `<loc>https://online.stevens.edu/</loc>`. Check: `grep -c '<loc>' 003-sitemap.xml` returns 107.
- [FETCH] 70 URLs sit under `/blog/`: the blog index and 69 posts. Locator: S `<loc>https://online.stevens.edu/blog/</loc>`. Check: `grep -oE '<loc>https://online\.stevens\.edu/blog/' 003-sitemap.xml | wc -l` returns 70.
- [FETCH] 8 URLs sit under `/certificates/`: the certificates index and 7 certificate pages. Locator: S `<loc>https://online.stevens.edu/certificates/</loc>`. Check: `grep -oE '<loc>https://online\.stevens\.edu/certificates/' 003-sitemap.xml | wc -l` returns 8.
- [FETCH] Five URLs are online master's degree pages. Locator: S `<loc>https://online.stevens.edu/online-mba/</loc>`. Check: `grep -oE '<loc>https://online\.stevens\.edu/online-m' 003-sitemap.xml | wc -l` returns 5.
- [FETCH] Single pages also cover admissions, tuition, outcomes, employer sponsorship and corporate partners. Locator: S `<loc>https://online.stevens.edu/employer-sponsorship/</loc>` and S `<loc>https://online.stevens.edu/corporate-partners/</loc>`
- [FETCH] `lastmod` dates run from 2021-06-03 to 2026-11-05 and vary by page. Earliest: S `<lastmod>2021-06-03</lastmod>`. Latest: S `<lastmod>2026-11-05</lastmod>`. Check: `grep -oE '<lastmod>[^<]+' 003-sitemap.xml | sort | sed -n '1p;$p'`.
- [FETCH] 106 URLs say `weekly` and the home page says `daily`. Locator: S `<changefreq>weekly</changefreq>`. Check: `grep -c '<changefreq>weekly</changefreq>' 003-sitemap.xml` returns 106.
- [RAW] The accepted initial capture pack records that every www sitemap date falls in one two-minute window. Locator: I `value falls between 2026-11-06T22:48:58.718Z and 2026-11-06T22:50:37.288Z`
- [INFER] From the lines above: unlike the www sitemap, this sitemap carries dates that look like real per-page edit dates. To be compared in the SEO health audit.

## Page record: home page

- Original URL and canonical: [FETCH] H `<link rel="canonical" href="https://online.stevens.edu/">`
- Evidence types, dates and locale: static HTML and extracted text, retrieved 2026-11-07T11:37:00Z; no screenshot. [FETCH] H `<html lang="en"`. [FETCH] The fetch log records 8,765 visible text characters. Locator: L `| 120883 | 8765 |`
- Title and metadata:
  - [FETCH] Title: H `<title>Stevens Online | Online Master's Degrees &amp; Certificates</title>`
  - [FETCH] Meta description: H `content="Stevens Online offers accredited online master's degrees and graduate certificates from Stevens Institute of Technology - 100% online for working professionals."`
  - [FETCH] One H1, "Stevens Online & Corporate Education". Locator: H `Stevens Online &amp;<br>Corporate Education`. Check: `grep -c '<h1' 001-index.html` returns 1.
  - [FETCH] One structured data block, of type EducationalOrganization, naming Stevens Institute of Technology as the parent organization. Locator: H `"@type":"EducationalOrganization"` and H `"parentOrganization":{"@type":"CollegeOrUniversity","name":"Stevens Institute of Technology"`
  - [FETCH] That block links Stevens to its official profiles through `sameAs`. Locator: H `"sameAs":["https://www.stevens.edu","https://www.linkedin.com/school/stevens-institute-of-technology/"`
  - [RAW] The accepted initial capture pack records six structured data blocks on the www home page, none of which links to official profiles. Locator: I `Six structured data blocks are present` and I `The structured data does not link Stevens to its official profiles elsewhere`
  - [INFER] From the three lines above: the online home page has fewer structured data blocks than www, but it has the profile links that www lacks. To be weighed in the SEO and AI search tasks.
- Main sections, in page order. [FETCH] The page has 13 H2 headings. Check: `python3 -I -c "import re;h=open('001-index.html',encoding='utf-8').read();print(len(re.findall(r'<h2\b',h)))"` returns 13. Their text, from T:
  - T `Expanding and building on 150 years of exceptional technology education`
  - T `Partner with Stevens to develop your workforce`
  - T `Explore Our Programs`
  - T `THE CPE DIFFERENCE`
  - T `#1 In NJ for`
  - T `Featured testimonial from leadership`
  - T `Latest Insights`
  - T `Application Support Events`
  - T `Take the next step toward your degree`
  - T `Quick Links`
  - T `Connect With Us`
  - Two more H2s, "Experience Stevens in 360°" and "Stevens Online", are in H. Locator: H `Experience Stevens in 360°`
- Audiences the page names:
  - [FETCH] It splits visitors into learners and employers. Locator: T `For learners` and T `For employers`
  - [FETCH] An employer section offers workforce partnerships. Locator: T `Partner with Stevens to develop your workforce`
  - [RAW] The accepted initial capture pack records that the www home page reaches employers through corporate links but has no audience-labelled entry for them. Locator: I `Employers and industry partners are reached through`
  - [RAW] The member confirmed on 2026-11-07, in the other chat, that audience-02 is employers and industry partners. Locator: A `keep audience-02 as Employers and industry partners (confirmed)`
  - [INFER] From the lines above: what is new here is an entry labelled by audience, "For employers", for the member's second audience.
- Claims the page makes, quoted and not verified:
  - [FETCH] T `Expanding and building on 150 years of exceptional technology education`
  - [FETCH] T `Three graduate courses, 9 credits, $5,250 tuition.`
  - [FETCH] T `#1 In NJ for` followed by T `Graduate Earnings` and the source line T `U.S. Dept. of Education 2025`
- Links: [FETCH] 71 links to 54 distinct addresses. Check: `grep -oE '<a [^>]*href="' 001-index.html | wc -l` returns 71, and `grep -oE '<a [^>]*href="[^"]*"' 001-index.html | grep -oE 'href="[^"]*"' | sort -u | wc -l` returns 54.

## Discovered logo and CSS URLs

Listed for the member to approve or decline before the brand and messaging task fetches any of them. None was fetched.

- [FETCH] Logo files: H `/assets/logos/Stevens-CPE-logo-RGB_Linear-WHT.svg?v=20261105`, H `/assets/logos/Stevens-CPE-logo-RGB_Primary-WHT.svg?v=20261105`, H `/assets/logos/Stevens-CPE-logo-RGB_Abbreviated-WHT.svg?v=20261105`, the structured data logo H `https://online.stevens.edu/assets/logos/Stevens-CPE-logo-RGB_Primary-4C.svg`, the touch icon H `/assets/logos/cpe_logos/png/Stevens-CPE-logo-RGB_Abbreviated-4C.png`, and the favicon H `href="/favicon.svg"`
- [FETCH] Site stylesheet: H `/assets/index-BtAdbgAN.css`
- [FETCH] Web font stylesheet, naming the Saira, IBM Plex Sans and IBM Plex Sans Condensed families: H `https://fonts.googleapis.com/css2?family=Saira`
- [FETCH] Two stylesheets from learnwise.ai, a third party whose chat scripts the page also loads: H `https://aiden.learnwise.ai/notification_cards.css`, H `https://aiden.learnwise.ai/resize_drag_chat_style.css` and H `chat_launcher.js`. These are not Stevens brand files.

## Proposed page cap for the DataForSEO crawl

For the member to decide, inside the whole-site crawl plan.

- [INFER] The sitemap lists 107 URLs. A crawl that follows links may find more, such as blog tag or paging pages; that number is no data until a crawl runs.
- Proposal: cap the online.stevens.edu crawl at 300 pages, about 2.8 times the sitemap, so the cap bounds the cost without cutting the crawl short. Its cost is no data until the crawl plan saves DataForSEO's pricing pages.

## Author and human decisions

Review results live in the review records linked from the Task Result. Write no review status, table or verdict in this package.

- Author: Website role, carried out by claude-opus-5-5 in Claude Code VS Code session 0ec735d6-6bf7-4377-b92b-98540900c5eb.
- Human decisions: on 2026-11-07 the member approved fetching exactly nine URLs, three of them on this host; the approval is quoted verbatim in the fetch log. The member chose earlier the same day to include this host in the crawl.
- Unperformed external actions: no crawl, no paid provider call, no further fetch, no publication.
