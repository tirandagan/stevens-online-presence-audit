# Initial capture pack: stevens.edu

Assignment: [[AI Team/Sessions/assignments/2026-11-07t104532z-stevens-online-presence-audit-website-01|2026-11-07t104532z-stevens-online-presence-audit-website-01]]
Task: [[Projects/Active/Stevens online presence audit/_tasks/first-site-capture|First site capture]]
Fetch log: [[Projects/Active/Stevens online presence audit/deliverables/initial-fetch-log|initial-fetch-log]]
Shape: [[Workspaces/AI Marketing Hub/Templates/TM-023-website-evidence-package|TM-023 Website Evidence Package]]

## Evidence files

Every locator below names one of these four saved files and quotes text that appears in it verbatim, between backticks. Counts name the command that reproduces them. All four were retrieved on 2026-11-07 by `capture-pages.py` under the member's approval recorded in the fetch log.

| Key | Source URL | Saved file (under `Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/`) | SHA-256 (from fetch log) | Retrieved (UTC) |
| --- | --- | --- | --- | --- |
| H | https://www.stevens.edu/ | `001-index.html` | `ba2e6886386dce5f9fc68e42ae27094c9e41e5c5df974016afd8408c9be68c0b` | 2026-11-07T10:52:01Z |
| T | https://www.stevens.edu/ (visible text) | `001-index.txt` | `ccf0f02b46a0d15cf8df34d4813397092fdcbbc24fc07d24c7c9e7055e50e16f` | 2026-11-07T10:52:01Z |
| R | https://www.stevens.edu/robots.txt | `002-robots.txt` | `a46b1cbe54b611bfff92a7b04cb56acc5006ab97a7dc009f36683c195353dd81` | 2026-11-07T10:52:00Z |
| S | https://www.stevens.edu/sitemap.xml | `003-sitemap.xml` | `0e083345180cd5a3cbb00506ded13c8094c79912da193b584dd0f43a69108aca` | 2026-11-07T10:52:02Z |

## Assignment and coverage

- Question, intended downstream use and selected modules: What do the stevens.edu home page, robots.txt and sitemap show, and how large is the site, so the whole-site crawl can be sized and costed? Downstream use: crawl planning for the SEO health audit, and first evidence for the brand and messaging and audience priority tasks. Selected modules: Assignment and coverage, Page record (home page), Site views (sitemap structure), discovered logo and CSS URLs. Observed design proposal: not selected; it belongs to the brand and messaging task.
- Site, allowed paths, locale, dates and excluded effects: https://www.stevens.edu only; exactly the three approved URLs; page language `en`; retrieved 2026-11-07. Excluded: any other URL, any crawl, any paid tool, JavaScript rendering, screenshots, publishing.
- Required evidence and output owner: the four saved files above and the fetch log; output owner is the Website role under the Assignment above.
- Fetch-log criterion: "Rows with a response outside 2xx or a redirect, and rows refused by robots.txt are no data. Rows marked robots unavailable or unparsable, errors, responses over 5 MB and HTML under 200 visible characters are no data too. Successful robots.txt rows describe the policy; they are not site-page evidence." All three rows returned 200 with no flag, so none is no data.
- Rights/handling and supplied approved Brand version: public pages of the client's own site, saved for analysis inside this Project only. No approved Brand version exists; the Brand package is a draft with no voice or visual rules.

| Page identity | Discovered | Selected | Attempted | Captured | Body read | Visual inspected | Exact evidence/date | Gap or exclusion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| https://www.stevens.edu/ | Supplied by member | Yes | Yes | Yes, 200 | Yes, static HTML and extracted text | No | H, T; 2026-11-07T10:52:01Z | Content added only by JavaScript after load is not observed; no screenshot |
| https://www.stevens.edu/robots.txt | Approved by member | Yes | Yes | Yes, 200 | Yes | Not applicable | R; 2026-11-07T10:52:00Z | Policy evidence only, not page evidence |
| https://www.stevens.edu/sitemap.xml | Approved by member; also named in robots.txt | Yes | Yes | Yes, 200 | Yes, parsed | Not applicable | S; 2026-11-07T10:52:02Z | None |
| The other 5,710 URLs listed in the sitemap | Listed in S | No | No | No | No | No | S | no data: not fetched |
| Eight other Stevens hosts linked from the home page (listed under Links) | Linked from H | No | No | No | No | No | H | no data: not fetched; outside the www sitemap |

## Prior work disposition

| Imported source or manifest | What it supports | Evidence label and locator | Disposition: use, needs checking or leave out | Reason or follow-up task |
| --- | --- | --- | --- | --- |
| None | Nothing | no data | Not applicable | No prior work for Stevens was supplied or imported |

## robots.txt (policy, not page evidence)

- [FETCH] The file has one group, for all user agents, and it allows every path. Locator: R `User-agent: *` and R `Allow: /`
- [FETCH] It names one sitemap, the one captured here. Locator: R `Sitemap: https://www.stevens.edu/sitemap.xml`
- [FETCH] It declares a preferred host. Locator: R `Host: https://www.stevens.edu/`
- [FETCH] The file is 9 lines and 123 bytes; it contains no crawl-delay line and no group naming a specific crawler. Check: `grep -c '' 002-robots.txt` returns 9; locator R `# *`
- [INFER] From the line above: robots.txt blocks no AI crawler (for example GPTBot or Google-Extended) and sets no rate limit. Whether other controls (a firewall or bot protection) block crawlers is no data. Relevant to the AI search visibility task and to crawl planning.

## Site views: sitemap structure

- [FETCH] The sitemap is a single page list, not an index of further sitemaps. Locator: S `<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"`. Check: `grep -oE '<sitemap>' 003-sitemap.xml | wc -l` returns 0.
- [FETCH] It lists 5,711 URLs. Check: `grep -oE '<loc>' 003-sitemap.xml | wc -l` returns 5711.
- [FETCH] Parsed with Python's XML parser: every URL is on `www.stevens.edu` over https, none is listed twice, none has a query string, none ends in a slash and none has capital letters in its path. Locator: S `<loc>https://www.stevens.edu</loc>`
- [FETCH] Every URL has `changefreq` daily. Locator: S `<changefreq>daily</changefreq>`. Check: `grep -oE '<changefreq>daily</changefreq>' 003-sitemap.xml | wc -l` returns 5711.
- [FETCH] Every `lastmod` value falls between 2026-11-06T22:48:58Z and 2026-11-06T22:50:37Z. Locator: S `<lastmod>2026-11-06T22:49:23.424Z</lastmod>`. Check: `grep -oE '<lastmod>2026-11-06T22:(4[89]|50):' 003-sitemap.xml | wc -l` returns 5711.
- [INFER] From the two lines above: `lastmod` appears to record when the sitemap was generated, not when each page last changed, and `changefreq` is the same for every page. If so, the sitemap gives search engines no usable freshness signal. To be tested in the SEO health audit.
- [FETCH] Priority values: 0.6 on 2,783 URLs, 0.4 on 1,324, 0.3 on 838, 0.7 on 413, 0.5 on 352 and 1 on the home page only. Locator: S `<priority>1</priority>`
- [FETCH] Path depth, counted as non-empty path segments: 0 segments 1 URL, 1 segment 413, 2 segments 4,459, 3 segments 556, 4 segments 250, 5 segments 31, 6 segments 1. There are 479 distinct first path segments.

Largest sections by first path segment. Each check is `grep -oE '<loc>https://www\.stevens\.edu/<segment>[/<]' 003-sitemap.xml | wc -l`.

| First path segment | URLs | Share of 5,711 | Locator in S |
| --- | --- | --- | --- |
| `/news` | 2,440 | 42.7% | `<loc>https://www.stevens.edu/news` |
| `/profile` | 352 | 6.2% | `<loc>https://www.stevens.edu/profile/casakiew</loc>` |
| `/events` | 345 | 6.0% | `<loc>https://www.stevens.edu/events` |
| `/page-basic` | 238 | 4.2% | `<loc>https://www.stevens.edu/page-basic` |
| `/indicator` | 231 | 4.0% | `<loc>https://www.stevens.edu/indicator</loc>` |
| `/program` | 214 | 3.7% | `<loc>https://www.stevens.edu/program` |
| `/school-engineering-science` | 167 | 2.9% | `<loc>https://www.stevens.edu/school-engineering-science` |
| `/school-business` | 157 | 2.7% | `<loc>https://www.stevens.edu/school-business` |
| `/page-right-nav` | 144 | 2.5% | `<loc>https://www.stevens.edu/page-right-nav` |
| `/admission-aid` | 136 | 2.4% | `<loc>https://www.stevens.edu/admission-aid` |
| `/research` | 22 | 0.4% | `<loc>https://www.stevens.edu/research` |

- [FETCH] Five first path segments look like page-layout names: `/page-basic` 238, `/page-right-nav` 144, `/page-chapter` 28, `/page-branding-landing` 23 and `/page-minisite-landing` 13, together 446 URLs. Locator: S `<loc>https://www.stevens.edu/page-chapter`
- [INFER] From the line above: these addresses appear to expose the website system's page templates rather than describing the content. That can weaken how clearly the URL tells people and search engines what a page is about. To be checked in the SEO health audit.

## Page record: home page

- Original URL, local ID and alias/canonical relationships:
  - [FETCH] The canonical tag points to the root with a trailing slash. Locator: H `<link rel="canonical" href="https://www.stevens.edu/"`
  - [FETCH] The sitemap lists the home page without the trailing slash. Locator: S `<loc>https://www.stevens.edu</loc>`
  - [FETCH] The page's WebPage structured data gives a different address, `/index`. Locator: H `"@type":"WebPage","url":"https://www.stevens.edu/index"`
  - [INFER] The three home page addresses do not agree. The WebPage `url` naming `/index` is the clearer inconsistency. To be checked in the SEO health audit.
- Evidence types, dates, viewport/locale and field locators: static HTML and its extracted visible text, retrieved 2026-11-07T10:52:01Z; no rendering and no screenshot. [FETCH] Language: H `<html lang="en">`. [FETCH] The page is built with Next.js. Locator: H `/_next/static/css/f4fcd9fac7d29570.css`. [FETCH] The fetch log records 6,721 visible text characters, so the main content is present in the HTML without running JavaScript.
- Observed title/metadata versus synthesized navigation label:
  - [FETCH] Document title: H `<title data-next-head="">Stevens Institute of Technology</title>`
  - [FETCH] A second `title` element belongs to the inline footer logo graphic, not to the document. Locator: H `<title>Stevens Institute of Technology 1870</title>`
  - [INFER] The document title is the institution's name only. It contains none of the terms in the meta description, such as "research university" or "Hoboken".
  - [FETCH] Meta description: H `content="Stevens Institute of Technology is a top private research university in Hoboken, New Jersey, shaping the future through innovation, STEM education, and impactful research."`
  - [FETCH] Robots meta: H `<meta name="robots" content="index,follow"`
  - [FETCH] Social sharing image file name: H `MicrosoftTeams-image__4_.png`. Its alt text: H `<meta property="og:image:alt" content="Stevens Logo"`
  - [FETCH] Six structured data blocks are present, of types CollegeOrUniversity, ImageObject, WebPage, WebSite (with a site search action), Organization and BreadcrumbList. Locator: H `"@type":"CollegeOrUniversity","name":"Stevens Institute of Technology"`
  - [FETCH] The Organization block has only a name and a URL. Locator: H `{"@context":"https://schema.org","@type":"Organization","name":"Stevens Institute of Technology","url":"https://www.stevens.edu/"}`
  - [FETCH] The CollegeOrUniversity block uses a favicon tile as its logo. Locator: H `"logo":"https://www.stevens.edu/favicon/mstile-150x150.png"`
  - [INFER] The structured data does not link Stevens to its official profiles elsewhere (no `sameAs`) and gives no postal address. That limits how clearly search engines and AI systems can identify Stevens as an entity. To be weighed in the SEO health audit and the AI search visibility task.
  - [FETCH] The only H1 is a tagline. Locator: T `Inspired by humanity, powered by technology`
- Faithful summary and permitted cleaned body. The page offers "Request Info", "Visit" and "Apply" three times, five main menus, news, program finding, a "Five Things That Make Stevens Different" section, a visit invitation and events. Claims the page makes about Stevens, quoted and not verified:
  - [FETCH] T `Stevens Institute of Technology is a student-centric research university, with technology at its core.`
  - [FETCH] T `The Innovation University`
  - [FETCH] T `With 35 undergraduate majors, 58 master`
  - [FETCH] T `20 Ph.D. programs`
  - [FETCH] T `career outcomes that rank among the best in the country`
  - [FETCH] T `Our vibrant 55-acre campus is located in Hoboken, New Jersey, across the river from New York City.`
  - [FETCH] T `research is making a difference to people and our world`
  - [FETCH] T `Stevens Research Enterprise Sets New Records`
  - [FETCH] Published contact line: T `1 Castle Point Terrace, Hoboken, NJ 07030, 201.216.5000`
- Retained contextual qualifiers and omitted chrome: the skip links, log-in links and social media feed controls are omitted from the summary.
- Main menus:
  - [FETCH] T `Academics at Stevens`
  - [FETCH] T `Discover Stevens`
  - [FETCH] T `Student Life`
  - [FETCH] T `Research Pillars`
  - [FETCH] T `Admission & Aid`
- Audiences the page names:
  - [FETCH] An "Info For" menu lists Future Students, Current Students, Faculty and Staff, Parents and Families, High School Counselors and Media. Locator: T `Info For` and T `High School Counselors`
  - [FETCH] A top utility row links Corporate Relations, Athletics, Alumni and Give. Locator: T `Corporate Relations`
  - [FETCH] The admissions menu names international students, veterans and military, and pre-college students. Locator: T `International Students` and T `Veterans and Military` and T `Pre-College Programs`
  - [FETCH] The research menu offers partnership. Locator: T `Partner with Us`
  - [FETCH] An academics link names corporate education. Locator: T `Corporate Education`
  - [INFER] Against the three audiences the member named, on this one page only: prospective students and parents are addressed throughout. Employers and industry partners are reached only through "Corporate Relations", "Partner with Us" and "Corporate Education", with no "Info For" entry. Research funders and academic peers are reached through the research menu and one research news headline, with no "Info For" entry. This is a first look at one page. The priority decision belongs to the audience priority and peer positioning task.
- Links:
  - [FETCH] The page has 168 links to 122 distinct addresses (counted by parsing H).
  - [FETCH] It links to eight Stevens hosts besides www: `assets.stevens.edu`, `ducklink.stevens.edu`, `images.stevens.edu`, `library.stevens.edu`, `login.stevens.edu`, `online.stevens.edu`, `tour.stevens.edu` and `undergradadmissions.stevens.edu`. Locator: H `https://undergradadmissions.stevens.edu` and H `https://online.stevens.edu`
  - [INFER] At least two of these hosts, undergraduate admissions and online programs, serve prospective students. Neither is in the www sitemap, so a crawl limited to www would miss them.
- Named entities with exact supporting spans:
  - [FETCH] The page says Stevens has "four schools and one college" and names them. Locator: T `Our four schools and one college`, T `Schaefer School of Engineering and Science`, T `School of Business`, T `School of Humanities, Arts and Social Sciences`, T `School of Computing`, T `College of Professional Education`
- Screenshot/body/media identity and inspection state:
  - [FETCH] 14 `img` elements, one without a non-empty `alt` attribute (counted by parsing H).
  - [FETCH] The page header and footer logos are inline SVG graphics, so they have no separate file to fetch. Locator: H `class="big-logo"` and H `class="small-logo"` and H `class="footer_logo__iXql1"`
  - No image was visually inspected.
- Video observations, map observations and separate tile-reference count: no data.
- Missing or conflicting evidence: the home page addresses disagree (see above); no screenshot was taken; any content added only by JavaScript is not observed.

## Discovered logo and CSS URLs

Listed for the member to approve or decline before the brand and messaging task fetches any of them. None was fetched.

- [FETCH] Structured data logo: H `https://www.stevens.edu/favicon/mstile-150x150.png`
- [FETCH] Social sharing image: H `https://images.stevens.edu/mviowpldu823/4DZGocvnwxYENzo7nxq7lp/9306fa698a1213cd6b47780aa0692c53/MicrosoftTeams-image__4_.png`
- [FETCH] Seven stylesheets, all under `https://www.stevens.edu/_next/static/css/`: `f4fcd9fac7d29570.css`, `7c81f1e1351f6790.css`, `6353ff0ae18d55f4.css`, `eee39affda44a84d.css`, `d533288b7726ca53.css`, `958273333c1f2823.css`, `ded1b83ade18cea4.css`. Locator: H `/_next/static/css/ded1b83ade18cea4.css`
- The inline SVG logos are already inside H and need no fetch.

## Proposed next step: sizing the whole-site crawl

For the member to decide. Nothing beyond the three approved URLs was fetched.

- [INFER] Size of www.stevens.edu: at least the 5,711 URLs in the sitemap. A crawl that follows links may find pages that the sitemap leaves out; that number is no data until a crawl runs.
- [INFER] Composition: 2,440 news articles, 352 profiles and 345 event pages make up 3,137 URLs, or 54.9% of the sitemap. The remaining 2,574 URLs hold programs, schools, admissions, research and general pages.
- Scope choices for the crawl, each with its own costed plan before any paid call:
  1. www.stevens.edu only, capped a little above the sitemap size, following robots.txt.
  2. Option 1 plus selected other Stevens hosts, starting with `undergradadmissions.stevens.edu` and `online.stevens.edu`. Each host would first get its own free capture of robots.txt and sitemap.xml under a separate approval, so its size is known before costing.
  3. A full technical crawl of www, plus full page content for only the 2,574 non-news, non-profile, non-event URLs and a sample of the rest. This lowers the cost of content analysis while keeping the technical checks site-wide, if the chosen tool allows the two to be priced separately.
- Price: no data. Firecrawl's current per-page rate and the member's plan limits have not been checked. DataForSEO's site crawler is not among the DataForSEO tools available in this session, which offer single-page checks only.

## Author and human decisions

Review results live in the review records linked from the Task Result. Write no review status, table or verdict in this package.

- Author: Website role, carried out by claude-opus-5-5 in Claude Code VS Code session 0ec735d6-6bf7-4377-b92b-98540900c5eb.
- Human decisions: on 2026-11-07 the member approved fetching exactly the three URLs; the approval is quoted verbatim in the fetch log. The same day the member said a true whole-site technical crawl may use DataForSEO or Firecrawl. That is not yet approval of any exact, costed call.
- Unperformed external actions: no crawl, no paid provider call, no further fetch, no change to any Stevens system, no publication.
