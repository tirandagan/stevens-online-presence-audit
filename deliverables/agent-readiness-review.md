# Agent readiness review: Stevens Institute of Technology

Assignment: [[AI Team/Sessions/assignments/2026-11-08t122958z-stevens-agent-readiness-pagespeed-website-01|2026-11-08t122958z-stevens-agent-readiness-pagespeed-website-01]]
Task: [[Projects/Active/Stevens online presence audit/_tasks/agent-readiness-pagespeed-runs|Agent readiness PageSpeed runs]]
Method: [[Workspaces/AI Marketing Hub/Skills/Other/agent-readiness/SKILL|Agent Readiness]], with [[Workspaces/AI Marketing Hub/Skills/Other/webmcp-readiness/SKILL|WebMCP Readiness]] for the WebMCP items
Assessment date: 2026-11-08. Every measurement of Stevens pages in this review was made on 2026-11-08. The standing of each rule (its rung on the reporting ladder) comes from the Agent Readiness and WebMCP Readiness Skills' records and carries the date those records last checked it; this review re-checked only the WebMCP implementation-status page.
Feeds: [[Projects/Active/Stevens online presence audit/_tasks/ai-opportunities-proposal|AI opportunities proposal]]

## 1. Scope and evidence

Eleven pages, approved by the member by exact URL:

| # | URL | Host |
|---|---|---|
| 1 | https://www.stevens.edu/ | www |
| 2 | https://online.stevens.edu/ | online |
| 3 | https://undergradadmissions.stevens.edu/portal/campus-visit | admissions |
| 4 | https://www.stevens.edu/academics/program-finder | www |
| 5 | https://www.stevens.edu/program/computer-science-masters | www |
| 6 | https://online.stevens.edu/explore-programs/ | online |
| 7 | https://online.stevens.edu/online-masters-computer-science-mscs/ | online |
| 8 | https://www.stevens.edu/admission-aid/request-information | www |
| 9 | https://www.stevens.edu/admission-aid/undergraduate-admissions/request-undergraduate-info | www |
| 10 | https://www.stevens.edu/admission-aid/graduate-admissions/request-graduate-info | www |
| 11 | https://online.stevens.edu/request-information/ | online |

Every request was made by `deliverables/agent-readiness/run_checks.py` (SHA-256 `20308d94c9631776ea1a0ee5fb29cca8476313558dc5c467c4f5f3bc10eeebe3`) and logged in `deliverables/agent-readiness/run-log.json` (52 rows, SHA-256 `583d3fc5f2259eb8bc6d1528564576f104eefc3e7740eefa49f528c06302b5f7` when this review was written). Each row records the UTC time, request, HTTP status, saved file and that file's SHA-256. Raw responses are under `deliverables/agent-readiness/raw/`. Data fetched by these runs is cited [FETCH] with its file; anything read from another local file is [RAW] with its locator.

| Key | Evidence | Files | When (UTC) | Rows |
|---|---|---|---|---|
| K | PageSpeed Insights v5, keyed, categories performance, accessibility, best practices and SEO; Lighthouse 13.6.0 | `raw/psi-key/NN-mobile.json`, `raw/psi-key/NN-desktop.json` | Log time 2026-11-08 12:30:29 (URL 1 mobile) and 14:54:23 to 15:03:49 (URL 1 desktop last); Lighthouse `fetchTime` 12:30:07 and 14:54:03 to 15:03:10 | 22, all HTTP 200 |
| Q | Keyless PageSpeed call, URL 1 mobile | `raw/psi/01-mobile.json` | 2026-11-08 03:31:16 | 1, HTTP 429 (keyless quota 0); no data |
| L | Local Lighthouse 13.4.1, Agentic Browsing category only (`--only-categories=agentic-browsing`), HeadlessChrome 156, mobile and desktop presets | `raw/lighthouse/NN-mobile.json`, `raw/lighthouse/NN-desktop.json` | Log time 2026-11-08 15:04:14 to 15:08:40 | 22, all exit code 0 (the log records the exit code; these rows have no HTTP status) |
| R | robots.txt of www, online and admissions | `raw/robots/{www,online,admissions}-robots.txt` | 2026-11-08 15:03:49 | 3, all HTTP 200 |
| M | One `Accept: text/markdown` request each to URLs 5, 7 and 3, each made after that host's robots.txt permitted it | `raw/markdown/NN-accept-markdown.body` and `.headers.json` | 2026-11-08 15:03:49 to 15:03:50 | 3, all HTTP 200 |
| W | WebMCP implementation-status page on GitHub | `raw/webmcp/implementation-status.html` | 2026-11-08 15:03:50 | 1, HTTP 200 |
| T | Earlier llms.txt fetches by session `2026-11-08t020000z-stevens-ai-search` | `deliverables/llms-www-fetch-log.md`, `llms-online-fetch-log.md`, `llms-admissions-fetch-log.md` | 2026-11-08 02:40:46 to 02:40:49 | 3 llms.txt, 3 robots.txt |

**Why local Lighthouse was used.** [FETCH] K: the first keyed PageSpeed result (URL 1 mobile) returned HTTP 200 with a Lighthouse result whose categories are accessibility, best practices, performance and SEO, with no `agentic-browsing` category. That met the approved fallback condition. [RAW] `run_checks.py` (`PSI_CATEGORIES`) asked for those four categories only, so [INFER] the category's absence follows from how the request was built, not from what PageSpeed Insights offers. Contrary evidence is kept: [RAW] the member's email describes a PageSpeed Insights mobile report that did show an Agentic Browsing result (1 of 2) ([[Projects/Active/Stevens online presence audit/sources/2026-11-07 member email to Michael Parente|member email to Michael Parente]]). [INFER] That suggests PageSpeed Insights can return the category when asked. This run did not test that. Performance figures in this review come only from K. Agentic Browsing results come only from L.

**Requests made by the tools themselves.** [INFER] Each Lighthouse run loads the page with all its subresources, as a browser does, and the 13.4.1 `llms-txt` check requests `/llms.txt` on the page's host. Those requests are part of the approved Lighthouse runs, not separate fetches. No form was filled or submitted.

**Lighthouse versions.** K ran 13.6.0 on Google's servers. L ran 13.4.1 locally. The Skill's recorded counting rules were written for 13.5.0 ([RAW] `Workspaces/AI Marketing Hub/Skills/Other/webmcp-readiness/references/verify.md`, section 4). The differences that matter here:

- [RAW] 13.4.1's Agentic Browsing category has six audits, each weight 1: `agent-accessibility-tree`, `webmcp-form-coverage`, `webmcp-registered-tools`, `webmcp-schema-validity`, `cumulative-layout-shift`, `llms-txt` (`/opt/homebrew/lib/node_modules/lighthouse/core/config/default-config.js`, the local install). 13.5.0 adds a seventh, `ard-schema`, so ARD results are `no data` here.
- [RAW] The local 13.4.1 fraction code (`report/renderer/report-utils.js`, `calculateCategoryFraction` and `showAsPassed`) drops manual, not-applicable, informative and hidden-group audits from the denominator, counts an `error` audit as a fail, and passes an audit at score 0.9 or more. That matches the 13.5.0 rules recorded in verify.md.
- [INFER] Without WebMCP support detected, at most three 13.4.1 audits can count: the accessibility tree, CLS and llms.txt. A 3 of 3 is the maximum possible in these runs, not a full Agentic Browsing pass.

## 2. Agentic Browsing results (local Lighthouse 13.4.1)

[FETCH] L. Mobile and desktop gave the same fraction on every page. N/A means scoreDisplayMode `notApplicable`. In the llms-txt column, "N/A (404)" combines the Lighthouse result with the earlier fetch: Lighthouse records only N/A, which it gives for any 4xx response, and [RAW] T recorded HTTP 404 for `/llms.txt` on www and admissions at 02:40Z.

| # | Fraction (mobile, desktop) | agent-accessibility-tree | cumulative-layout-shift (value, score) | llms-txt | WebMCP audits (3) |
|---|---|---|---|---|---|
| 1 | 1/2, 1/2 | fail | pass (mobile 0, 1; desktop 0.002, 1) | N/A (404) | N/A |
| 2 | 3/3, 3/3 | pass | pass | pass | N/A |
| 3 | 0/2, 0/2 | fail | fail (mobile 0.231, 0.54; desktop 0.157, 0.74) | N/A (404) | N/A |
| 4 | 2/2, 2/2 | pass | pass | N/A (404) | N/A |
| 5 | 2/2, 2/2 | pass | pass | N/A (404) | N/A |
| 6 | 3/3, 3/3 | pass | pass | pass | N/A |
| 7 | 3/3, 3/3 | pass | pass | pass | N/A |
| 8 | 2/2, 2/2 | pass | pass | N/A (404) | N/A |
| 9 | 0/2, 0/2 | fail | fail (mobile 0.274, 0.44; desktop 0.125, 0.83) | N/A (404) | N/A |
| 10 | 1/2, 1/2 | pass | fail (mobile 0.346, 0.32; desktop 0.112, 0.86) | N/A (404) | N/A |
| 11 | 3/3, 3/3 | pass | pass | pass | N/A |

Exclusions on every run: `webmcp-form-coverage`, `webmcp-registered-tools` and `webmcp-schema-validity` are N/A. [RAW] verify.md section 4 records that these three are N/A when WebMCP support is not detected (no testing flag and no origin trial). The local run used neither, so these audits say nothing about whether Stevens registers tools. `llms-txt` is N/A on www and admissions; [INFER] that fits the 404 responses [RAW] T recorded for `/llms.txt` on those hosts, since Lighthouse marks any 4xx as not applicable (see item 7).

Failing accessibility-tree checks, with one example element each [FETCH] L:

| # | Failing check (both strategies unless noted) | Example element |
|---|---|---|
| 1 | ARIA hidden element must not be focusable or contain focusable elements | `div.crt-carousel-feed > … > div.crt-carousel-pane` (social media feed carousel) |
| 1 | Certain ARIA roles must contain particular children | `div#social-media-feed > div.crt-widget > …` |
| 1 | ARIA role should be appropriate for the element (desktop only) | `div.ambient-video_inner-wrapper__ACWzI > video` |
| 3 | ARIA attributes must conform to valid values | `div.event > div.details > div.title > a.stretched-link` |
| 3 | Buttons must have discernible text | `div.results > div.event > button.favorite` |
| 3 | Links must have discernible text | `header.anon > div.container > div.logo > a` |
| 3 | Elements should not have tabindex greater than zero | `div.part_rows_container > … > nav > a.show-for…` |
| 9 | ARIA role should be appropriate for the element | `fieldset > div > div.form_responses > textarea#form_ffa0dfd2-…` (in the request form) |

**The member's earlier figures.** The member's email reported a PageSpeed Insights mobile report with Agentic Browsing 1 of 2 and performance 48/100 ([RAW] [[Projects/Active/Stevens online presence audit/sources/2026-11-07 member email to Michael Parente|member email to Michael Parente]]). Its URL, date and Lighthouse version are not recorded, so it is treated only as an undated earlier report. [INFER] Today's URL 1 run also scores 1 of 2, but without the earlier URL the two cannot be called the same measurement. The same email says Be Prepared Solutions, the member's own business, passed 6 of 6; that site was not measured here and no comparison is drawn.

## 3. Performance by page and strategy (PageSpeed Insights)

[FETCH] K, Lighthouse 13.6.0 on PageSpeed Insights. Lab values are one run each. Thresholds: [RAW] `Workspaces/AI Marketing Hub/Skills/seo/references/shared/cwv-thresholds.md` (LCP good at most 2.5 s, poor over 4 s; CLS good at most 0.1, poor over 0.25; INP good at most 200 ms, poor over 500 ms; field values at the 75th percentile). A lab pass cannot establish a field pass, and TBT is not INP.

### Lab results

| # | Strategy | Perf | A11y | Best pr. | SEO | FCP | LCP | TBT | CLS | Speed Index | Transfer bytes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mobile | 39 | 91 | 96 | 100 | 3.2 s | 20.9 s | 950 ms | 0 | 10.4 s | 6,988,463 |
| 1 | desktop | 68 | 88 | 96 | 100 | 0.3 s | 0.7 s | 1,461 ms | 0.018 | 1.6 s | 7,234,019 |
| 2 | mobile | 30 | 100 | 96 | 100 | 5.9 s | 46.1 s | 1,539 ms | 0 | 11.8 s | 10,518,393 |
| 2 | desktop | 38 | 100 | 96 | 100 | 0.5 s | 7.5 s | 2,755 ms | 0.001 | 2.8 s | 11,321,439 |
| 3 | mobile | 62 | 77 | 96 | 92 | 3.5 s | 6.6 s | 223 ms | 0.044 | 5.4 s | 913,370 |
| 3 | desktop | 89 | 77 | 96 | 92 | 0.8 s | 1.2 s | 4 ms | 0.159 | 1.2 s | 917,675 |
| 4 | mobile | 28 | 100 | no score | 100 | 15.9 s | 15.9 s | 1,746 ms | 0 | 15.9 s | 5,067,731 |
| 4 | desktop | 46 | 98 | no score | 100 | 2.1 s | 2.1 s | 3,174 ms | 0 | 2.7 s | 5,396,297 |
| 5 | mobile | 37 | 100 | 96 | 100 | 3.3 s | 18.0 s | 1,223 ms | 0 | 8.4 s | 3,766,455 |
| 5 | desktop | 77 | 100 | 100 | 100 | 0.6 s | 1.1 s | 469 ms | 0 | 1.3 s | 3,708,216 |
| 6 | mobile | 29 | 100 | 96 | 100 | 5.0 s | 17.5 s | 2,242 ms | 0 | 10.1 s | 7,875,813 |
| 6 | desktop | 69 | 100 | 96 | 100 | 0.4 s | 0.9 s | 1,309 ms | 0.001 | 1.4 s | 7,988,973 |
| 7 | mobile | 29 | 97 | 96 | 100 | 6.5 s | 20.5 s | 1,936 ms | 0 | 9.9 s | 5,950,814 |
| 7 | desktop | 60 | 100 | 96 | 100 | 0.8 s | 1.9 s | 1,091 ms | 0.022 | 1.7 s | 5,420,705 |
| 8 | mobile | 41 | 100 | 96 | 100 | 4.1 s | 17.9 s | 942 ms | 0 | 5.9 s | 3,050,689 |
| 8 | desktop | 68 | 100 | 100 | 100 | 0.3 s | 1.2 s | 1,815 ms | 0.003 | 0.5 s | 3,240,481 |
| 9 | mobile | 35 | 100 | 96 | 100 | 4.1 s | 4.1 s | 885 ms | 0.343 | 6.8 s | 5,883,810 |
| 9 | desktop | 57 | 100 | 100 | 100 | 0.8 s | 0.8 s | 1,344 ms | 0.202 | 1.7 s | 6,084,657 |
| 10 | mobile | 12 | 100 | 96 | 100 | 4.1 s | 29.4 s | 1,886 ms | 0.519 | 6.9 s | 5,650,865 |
| 10 | desktop | 65 | 100 | 96 | 100 | 0.3 s | 0.3 s | 2,490 ms | 0.113 | 1.5 s | 5,833,084 |
| 11 | mobile | 28 | 100 | 96 | 100 | 6.3 s | 15.8 s | 2,642 ms | 0 | 9.7 s | 4,349,058 |
| 11 | desktop | 60 | 100 | 96 | 100 | 0.7 s | 1.9 s | 1,046 ms | 0.005 | 1.8 s | 4,854,626 |

Transfer bytes is the `total-byte-weight` audit. URL 3's final URL was `…/portal/campus-visit?tab=home`; every other final URL equals the requested URL. No run reported a runtime error or run warning.

URL 4 has no best-practices score on either strategy because its `charset` audit errored: "Required MainDocumentContent gatherer encountered an error: Protocol error (Network.getResponseBody): … Request content was evicted from inspector cache" [FETCH] K, `raw/psi-key/04-mobile.json` and `04-desktop.json`.

### Field data (Chrome UX Report, as returned by PageSpeed Insights)

[FETCH] K. PageSpeed returned page-level field data only for URLs 1, 3 and 4. For the other eight pages it returned origin data in the page slot (`origin_fallback`), which is reported below as origin data, not as a page grade. The responses carry no collection window, so the window is `no data`.

| # | Strategy | Overall | LCP p75 | INP p75 | CLS p75 | FCP p75 | TTFB p75 |
|---|---|---|---|---|---|---|---|
| 1 | mobile | AVERAGE | 1,902 ms good | 293 ms needs improvement | 0 good | 1,326 ms | 818 ms |
| 1 | desktop | FAST | 1,299 ms good | 183 ms good | 0 good | 977 ms | 497 ms |
| 3 | mobile | SLOW | 1,581 ms good | 122 ms good | 0.42 poor | 1,325 ms | 629 ms |
| 3 | desktop | SLOW | 1,442 ms good | 82 ms good | 0.32 poor | 1,056 ms | 470 ms |
| 4 | mobile | SLOW | 1,396 ms good | 572 ms poor | 0.12 needs improvement | 1,324 ms | 928 ms |
| 4 | desktop | AVERAGE | 1,311 ms good | 405 ms needs improvement | 0.17 needs improvement | 1,314 ms | 818 ms |

Origin field data, read from the URL 1, 2 and 3 files:

| Origin | Strategy | Overall | LCP p75 | INP p75 | CLS p75 |
|---|---|---|---|---|---|
| www.stevens.edu | mobile | AVERAGE | 1,621 ms | 302 ms needs improvement | 0 |
| www.stevens.edu | desktop | FAST | 1,084 ms | 150 ms | 0.02 |
| online.stevens.edu | mobile | AVERAGE | 1,833 ms | 238 ms needs improvement | 0 |
| online.stevens.edu | desktop | AVERAGE | 1,425 ms | 111 ms | 0.14 needs improvement |
| undergradadmissions.stevens.edu | mobile | FAST | 1,328 ms | 95 ms | 0 |
| undergradadmissions.stevens.edu | desktop | AVERAGE | 835 ms | 161 ms | 0.21 needs improvement |

### What this says

- [INFER] Mobile lab performance is low on every page measured (12 to 62), driven mainly by long lab LCP (up to 46.1 s on URL 2) and high TBT. The field data tells a different story for loading: every page-level and origin-level field LCP is under 2.5 s. [FETCH] K's mobile runs emulated a "moto g power (2022)" user agent on HeadlessChrome 157 (`environment` in each file); field data is what real Chrome users experienced. Both are reported; neither replaces the other.
- [INFER] The field problems real users see are responsiveness and layout movement, not loading: INP needs improvement on the www and online origins on mobile and is poor on the program finder (572 ms, URL 4 mobile), and CLS is poor on the campus-visit page (0.42 mobile, 0.32 desktop).
- [INFER] Lab CLS on the graduate request-information form page (URL 10 mobile, 0.519) and the undergraduate one (URL 9 mobile, 0.343) is poor; their field CLS is `no data` (origin fallback only).

### Answer to SEO health audit F12

[RAW] F12 in [[Projects/Active/Stevens online presence audit/deliverables/seo-health-audit|SEO health audit]] reported crawler measurements only (the program finder's HTML at 14,101,893 bytes) and left real-user impact as `no data`, dependent on these runs. Answer:

- [FETCH] K: the program finder transferred 5,067,731 bytes on mobile and scored 28, with FCP, LCP and Speed Index all at 15.9 s. Its page-level field data shows good loading (LCP p75 1,396 ms) but poor mobile responsiveness (INP p75 572 ms) and CLS needing improvement (0.12 mobile, 0.17 desktop).
- [FETCH] K, `network-requests` audit in `raw/psi-key/04-mobile.json` and `04-desktop.json`: the program finder's main document is 14,101,893 bytes uncompressed (`resourceSize`), the same figure F12 took from the crawler, and 2,328,227 bytes transferred on mobile (2,326,726 on desktop). PageSpeed has now measured F12's size finding directly.
- [INFER] The document was large enough that PageSpeed's own `charset` check could not read it ("evicted from inspector cache"). The poor field INP is consistent with a very large page, but this review did not trace INP to a cause; that diagnosis is a separate step.
- [INFER] F12's user-impact confidence can move from low to measured for URL 4: the page is slow to respond for real mobile users. For the other 5,700-odd www pages with render-blocking resources, field data is still origin-level only.

## 4. Checklist rows

The Agent Readiness checklist has sixteen rows. Applicability: Stevens has forms (rows 10 to 12 apply); [FETCH] M shows Cloudflare headers on www and online, so row 6 applies; no evidence was supplied that it sells online or runs a public API or MCP server (rows 13 to 16, see section 5).

Rungs follow the Skill's reporting ladder: 1 is a published standard, 2 is a draft, proposal, vendor policy or practice, 3 is an unsupported effect claim (none are made). Owner files are named by the Skill's routing table. [RAW] Each rung's status and date come from the Agent Readiness Skill's checklist and ladder (`Workspaces/AI Marketing Hub/Skills/Other/agent-readiness/SKILL.md`), not from a check made by this review. That Skill sets re-checks of its Lighthouse facts at or after 2026-11-21, of its rung-2 rows at or after 2026-12-30, and of sources not re-read on 2026-10-24 at or after 2026-12-01; its WebMCP row was due on 2026-11-04 and is overdue (section 6).

| # | Item | Evidence read | Result | Rung, date checked | Owner of the fix | Retest |
|---|---|---|---|---|---|---|
| 1 | Accessible names, native elements first | [FETCH] L `agent-accessibility-tree` details | **fail** on URL 3 (button and logo link without discernible text); pass on the other ten pages for names | 1: WCAG; ARIA in HTML is a W3C Recommendation (Skill record, accessed 2026-09-26) | [[Workspaces/AI Marketing Hub/Skills/seo/seo-technical/references/agent-friendly-pages\|SEO Technical: agent-friendly pages]] | Local Lighthouse Agentic Browsing on URL 3, both strategies; pass = `agent-accessibility-tree` score 1 |
| 2 | Valid roles, tree integrity, nothing interactive hidden | [FETCH] L | **fail** on URLs 1 (focusable content inside `aria-hidden` carousel; role children; video role), 3 (invalid ARIA value; tabindex above 0) and 9 (textarea role in the request form); pass on URLs 2, 4 to 8, 10 and 11 | 1: ARIA in HTML, W3C Recommendation (Skill record, accessed 2026-09-26) | [[Workspaces/AI Marketing Hub/Skills/seo/seo-technical/references/agent-friendly-pages\|SEO Technical: agent-friendly pages]] | Same audit on URLs 1, 3 and 9 |
| 3 | Layout stability, CLS at most 0.1 at p75 | [FETCH] K field and lab CLS; L CLS audit | **fail** in the field on URL 3 (p75 0.42 mobile, 0.32 desktop); **fail** in the lab on URLs 9 and 10 (page field data `no data`); field pass on URL 1 (p75 0 on both strategies); field needs improvement on URL 4 (0.12 mobile, 0.17 desktop); the other pages have origin-level field CLS only (section 3) | 2: Google web.dev guidance (accessed 2026-09-25) and the Lighthouse 13.5.0 threshold (accessed 2026-09-26), not a standard | [[Workspaces/AI Marketing Hub/Skills/seo/seo-technical/references/method\|SEO Technical: method]] and [[Workspaces/AI Marketing Hub/Skills/seo/references/shared/cwv-thresholds\|shared CWV thresholds]] | Field: PageSpeed field CLS p75 at or below 0.1 for URLs 3 and 4 once a full collection period after the fix has passed; lab: CLS audit on URLs 9 and 10 |
| 4 | Primary content in the served HTML, no JavaScript | [FETCH] M bodies, read with scripts and styles removed | **pass** on URLs 5 (H1 "Master's Degree in Computer Science", nine H2s, 18,843 visible characters) and 7 (H1 present, 17,927 characters); **fail** on URL 3: 937 characters, no H1 or H2, a "Loading..." shell and form labels, no campus-visit event content. Other eight pages `no data` (not requested) | 2: practice for non-rendering fetchers, not a Google requirement (Google guide re-read 2026-10-24) | [[Workspaces/AI Marketing Hub/Skills/seo/seo-technical/references/method\|SEO Technical: method]] (JavaScript rendering) | Plain request to URL 3 with no JavaScript; pass = campus-visit event names and dates present in the HTML |
| 5 | robots.txt groups per AI user agent; `Content-Signal` | [FETCH] R | **fail** as a deliberate policy: www and online have one `User-agent: *` group with `Allow: /` and no AI user-agent groups; admissions has groups for `gsa-crawler` and `GPTBot` (both `Disallow: /`) and `*` (empty `Disallow`). No `Content-Signal` line on any host (optional). [INFER] The hosts disagree: GPTBot is refused on admissions only. Whether that is intended is `no data` from Stevens. The three files are byte-identical to T's 02:40Z fetches (same SHA-256) | 1: RFC 9309 for groups (accessed 2026-09-26); 2: `Content-Signal`, a Cloudflare policy (accessed 2026-09-25, re-check due 2026-12-01) | [[Workspaces/AI Marketing Hub/Skills/seo/seo-technical/references/method\|SEO Technical: method]] (AI crawler management) and [[Workspaces/AI Marketing Hub/Skills/seo/seo-technical/references/agent-access-and-bot-verification\|agent access and bot verification]] | Fetch the three robots.txt files after Stevens decides a policy; pass = the same named groups on each host, matching the written decision |
| 6 | WAF, CDN and bot rules let wanted agents through; no challenge on content pages | [FETCH] M headers: `Server: cloudflare`, `CF-RAY` and `x-vercel-cache` on URLs 5 and 7; no CDN header on URL 3 | **no data**. [INFER] www and online are served through Cloudflare in front of Vercel. No challenge was met by these requests, but one user-agent from one network is not a test of agent access, and WAF, CDN and bot-verification settings and logs were not supplied | 2: Web Bot Auth is an IETF working-group draft; user-agent and IP verification is the de facto standard per Google (both re-read 2026-10-24) | [[Workspaces/AI Marketing Hub/Skills/seo/seo-technical/references/agent-access-and-bot-verification\|SEO Technical: agent access and bot verification]] | Stevens supplies its Cloudflare bot and WAF settings and verified-bot logs for the three hosts |
| 7 | llms.txt (optional) | [RAW] T; [FETCH] L `llms-txt` | online: file present (HTTP 200, `text/plain`, 6,060 bytes) and **pass** in Lighthouse on URLs 2, 6, 7 and 11. www and admissions: HTTP 404, so **not applicable** in Lighthouse. Optional, so the 404s are not a failure | 2: llmstxt.org community proposal; Google Search ignores it (both re-read 2026-10-24) | [[Workspaces/AI Marketing Hub/Skills/seo/seo-geo/references/llmstxt-evidence\|SEO GEO: llms.txt evidence]] | Only if Stevens wants one on www: fetch `/llms.txt`; pass = Lighthouse `llms-txt` score 1 |
| 8 | Markdown representations (optional, contested) | [FETCH] M | **not offered**: all three returned `Content-Type: text/html; charset=utf-8`; `Vary` was `accept-encoding` on URLs 5 and 7 and absent on URL 3; no `content-signal` header | 2: ordinary HTTP content negotiation; value for consumer agents unproven (Cloudflare test re-read 2026-10-24) | [[Workspaces/AI Marketing Hub/Skills/seo/seo-geo/references/corey-agent-representations\|SEO GEO: agent-readable representations]] | Only if adopted: same request; pass = `Content-Type: text/markdown` with `Vary: Accept` |
| 9 | Stable visible confirmation after an action; no hover-only menus or focus traps | None: checking needs interaction, and no form may be submitted under this task | **no data** | 2: practice, partly web.dev guidance (accessed 2026-09-25, re-check due 2026-12-01) | [[Workspaces/AI Marketing Hub/Skills/seo/seo-technical/references/agent-friendly-pages\|SEO Technical: agent-friendly pages]] | An authorized interactive test on a staging copy of the request forms |
| 10 | Imperative WebMCP tools, feature-detected | [FETCH] M bodies contain no `modelContext`; L WebMCP audits N/A (no support detected in the test browser) | **not found in the three served HTML bodies; script-registered tools `no data`** | 2: W3C Community Group draft (spec status last read 2026-10-24); `needs_reverification`, see section 6 | [[Workspaces/AI Marketing Hub/Skills/Other/webmcp-readiness/SKILL\|WebMCP Readiness]] and its [[Workspaces/AI Marketing Hub/Skills/Other/webmcp-readiness/references/verify\|verify reference]] | Lighthouse with WebMCP support enabled, or the DevTools WebMCP panel, on URLs 4 and 8 to 11 |
| 11 | Declarative WebMCP on forms | [FETCH] M bodies contain no `toolname` or `tooldescription` attributes; L `webmcp-form-coverage` N/A | **not found in the three served bodies; other pages `no data`** | 2: Chrome only (Skill record re-read 2026-10-24); `needs_reverification`, see section 6 | [[Workspaces/AI Marketing Hub/Skills/Other/webmcp-readiness/SKILL\|WebMCP Readiness]] | As row 10 |
| 12 | Tool safety: annotations, confirmation, `agentInvoked` logging | None: no tools found | **not applicable until tools exist**; design notes in section 6 | 2: draft and vendor guidance (last read 2026-10-24); `needs_reverification`, see section 6 | [[Workspaces/AI Marketing Hub/Skills/Other/webmcp-readiness/SKILL\|WebMCP Readiness]], with [[Workspaces/AI Marketing Hub/Skills/Other/security-audit/SKILL\|Security Audit]] | Review the tool definitions before any deployment |

**Scanner results.** None. No scanner (isitagentready.com, webmcp.com or another) was run or supplied, so there are no vendor scanner results to list.

**ARD draft conformance.** `no data`. Lighthouse 13.4.1 has no `ard-schema` audit, and no ARD file was requested.

## 5. Rows that do not apply

| # | Item | Why |
|---|---|---|
| 13 | UCP or ACP commerce protocols | [INFER] The pages in scope sell nothing through a checkout; tuition and fees are not bought through a cart. No commerce evidence was supplied |
| 14 | API Catalog and OAuth metadata | [INFER] No evidence was supplied that Stevens runs a public API for these sites; no `/.well-known/` paths were requested |
| 15 | MCP Server Card, agent-skills index | No MCP server or published skills were named or supplied |
| 16 | x402 pay-per-request | [INFER] The pages in scope are free to read; no per-request charge was seen or supplied |

If Stevens confirms any of these exist, the row applies and its owner file in the Skill's routing table holds the method.

## 6. WebMCP

### Maturity boundary

**Status: `needs_reverification`.** [RAW] The WebMCP Readiness verification contract (`Workspaces/AI Marketing Hub/Skills/Other/webmcp-readiness/evals/evals.json`, `verification_contract`) gives each source a review date. On this assessment date, 2026-11-08, these have passed and were not re-fetched:

- 2026-11-02 (after TPAC 2026): the W3C report and the spec source (`index.bs`), OpenAI's Site tools page (`learn.chatgpt.com/docs/webmcp`), and the WebKit and Mozilla standards-position issues.
- 2026-11-04 (the day after Chrome 157's scheduled stable date, 2026-11-03): the Chrome WebMCP, DevTools and Lighthouse Agentic Browsing documentation, the Chrome origin trials console and the Chrome Status entry.

The contract's rule for an expired source is `needs_reverification_until_primary_refetch`. So every statement below that rests on those sources is reported with its last check date as stale, and none of them supports a current recommendation. The contract's global deadline is 2026-12-30. The implementation-status page re-fetched by this review is not one of the contract's sources, so re-fetching it clears none of them.

What the stale records said when last checked:

- [RAW] When last fetched on 2026-10-24, WebMCP was a Draft Community Group Report of the W3C Web Machine Learning Community Group. The spec described itself as "not a W3C Standard nor is it on the W3C Standards Track" (`webmcp-readiness/references/claims-and-maturity.md`).
- [RAW] The same file records, from 2026-10-24, a Chrome origin trial approved for M149 to M156 inclusive and an extension stage to M162 whose approval was `no data`. [RAW] The same file gives Chrome 157's stable date as 2026-11-03; the WebMCP Brain's refresh (`Workspaces/AI Marketing Hub/Brains/webmcp/sources/source-refresh-2026-10-24.md`, `after-m157-stable` row) records that as the scheduled `stable_date` read from the Chrome milestone schedule on 2026-10-24. Whether Chrome 157 shipped on that date was not re-checked. [INFER] Chrome 157 is outside the approved range, so whether the trial runs in current stable Chrome is unknown until re-fetched.

What this review fetched:

- [FETCH] W, 2026-11-08 15:03:50Z: the implementation-status page says:
  - "WebMCP is supported in ChatGPT Desktop";
  - "An Origin Trial is live in Chrome 149";
  - "An Origin Trial is live in Edge 150";
  - "Experimental support is added to Leo AI chat" (Brave);
  - Meta Ray-Ban Display "WebMCP for Web Apps is coming soon".

  For Firefox it lists the Mozilla standards-positions issue and a Bugzilla entry; for Safari, the WebKit standards-positions issue.
- [RAW] The Agent Readiness Brain's 2026-10-24 refresh (`Workspaces/AI Marketing Hub/Brains/agent-readiness/sources/refresh-2026-10-24.md`) summarises the same page in four statements, which include the Meta Ray-Ban row. [INFER] Those four statements still appear today. The Brain kept a summary, not the full text or a hash, so this does not show the page is unchanged in every detail.

### Four separate questions

| Question | What this review found | WebMCP's part |
|---|---|---|
| Can agents reach the site? | [FETCH] R: robots.txt allows all agents on www and online and refuses GPTBot on admissions (row 5). WAF and CDN behaviour `no data` (row 6) | None |
| Can agents read it? | [FETCH] M: program pages 5 and 7 serve their content without JavaScript; the campus-visit page does not (row 4). [RAW] T: online has llms.txt. [FETCH] M: no Markdown version is offered (rows 7 and 8) | None |
| Can agents act on it? | [FETCH] M and L: no WebMCP tools found in the three served bodies; script-registered tools `no data` (rows 10 and 11). [INFER] Today an agent acts by operating the page, which the accessibility-tree failures on URLs 1, 3 and 9 make harder | This is WebMCP's whole scope |
| Does any of it affect ranking? | Not assessed and not claimed | None |

### Candidate agent actions (proposals for the AI opportunities proposal)

These are proposals only. No tool was designed in code, registered or tested, and no effect on rankings, traffic, citations, conversions or enrolment is claimed. Each proposal rests on what this run measured on Stevens pages. Anything about browsers, clients or the specification waits on the re-verification above.

**Proposal A: program discovery (read-only).**
- What: a tool on the program finder (URL 4) and the online program list (URL 6) that takes level, delivery mode and subject area and returns matching programs with their page links.
- Why it is a candidate: [INFER] it is a real, bounded action visitors take and it changes nothing. [FETCH] K: an agent operating the program finder today meets a page with poor real-user mobile responsiveness (field INP p75 572 ms) and a 14,101,893-byte document.
- Design notes from the Skill: a read-only tool, so no confirmation step. Precondition: its program data comes from the same source as the visible page, so the two cannot disagree.

**Proposal B: request information (consequential).**
- What: a tool for the request-information forms (URLs 9, 10 and 11) that prepares a submission and asks the visitor to confirm before anything is sent.
- Why it is consequential: [INFER] the form sends a person's contact details to Stevens, which then follows up with that person. Under the Skill's method, a tool that sends personal data needs the prepare-then-confirm pattern, explicit visitor confirmation and logging of agent-invoked calls, and must never submit on the agent's say-so alone.
- Vendor policy, stale: [RAW] OpenAI's Site tools page, as last fetched on 2026-10-24 and quoted in the WebMCP Readiness Skill, says normal confirmation policies apply to consequential actions, and that tools registered inside iframes are not discovered. Its review date has passed, so neither statement is current until re-fetched.
- Form vendor: [INFER] the forms appear to be served by the admissions CRM vendor Technolutions (Slate).
  - [FETCH] K: these pages load from `fw.cdn.technolutions.net` and other `*.cdn.technolutions.net` hosts.
  - [FETCH] L: the URL 9 form markup uses `form_responses` fields.
  - [FETCH] K: the request lists show one document per www form page, so [INFER] those forms render inside the page, not in an iframe.
  - Whether a tool can be added to the CRM vendor's embed is `no data`, and is a question for Stevens and its vendor.
- [FETCH] K: URL 11 also loads a separate document from `chat.learnwise.ai`. [INFER] That is a third-party chat widget already on the online request page. How it relates to any agent tool is outside this review.

**Who could call these tools.** `needs_reverification`. [RAW] The WebMCP Readiness claims file listed client and browser support as of its 2026-09-25 and 2026-10-24 fetches; those sources have passed their review dates. [FETCH] W adds only that, on 2026-11-08, the project's own status page still lists ChatGPT Desktop support and origin trials in Chrome and Edge.

**Discovery.** [RAW] The claims file quotes Chrome's WebMCP documentation, from the page version updated 2026-08-07: "Clients and browsers must visit a site directly to know if it has callable tools." [RAW] The WebMCP Brain's refresh of 2026-10-24 (`Workspaces/AI Marketing Hub/Brains/webmcp/sources/source-refresh-2026-10-24.md`, chrome-overview row) records the page as "Last updated: October 7, 2026", with some sentences removed; whether the quoted sentence was still present on 2026-10-24 is `no data`. [INFER] If that still holds when re-fetched, WebMCP would not help agents find Stevens; it would only let an agent that is already on the page act.

**Fit verdict.** `needs_reverification`. Under the WebMCP Readiness Skill, no build, defer or adopt advice may be given while selected sources are past their review dates. The proposals above go to the AI opportunities proposal as candidates only. [INFER] The fixes in rows 1 to 4 do not depend on WebMCP's status and help every agent and assistive-technology user now.

**What could be measured.** [RAW] `webmcp-readiness/references/verify.md` ("What you still cannot measure") says a site can log its own tool handler calls, including whether a call was agent-invoked, and that no browser telemetry, analytics vendor or standard exposes tool invocation externally. It also advises planning for a quiet log over a long period before reading it as failure.

## 7. Limits

- One lab run per page and strategy. [INFER] Lab scores vary between runs; differences of a few points are not findings.
- The field-data collection window is not in the responses (`no data`).
- The local Lighthouse test browser was HeadlessChrome 156 on the member's network, with no WebMCP flag or trial token.
- Markdown and served-HTML checks cover URLs 3, 5 and 7 only.
- WAF, CDN and bot-verification behaviour is `no data` unless Stevens supplies its settings and logs.
- Freshness: [RAW] the Agent Readiness Skill sets a Lighthouse and scanner facts re-check at or after 2026-11-21, and the rung-2 ladder rows at or after 2026-12-30. The WebMCP rows are already due (section 6).
