# Capture pack: undergradadmissions.stevens.edu

Assignment: [[AI Team/Sessions/assignments/2026-11-07t113009z-stevens-crawl-plan-website-01|2026-11-07t113009z-stevens-crawl-plan-website-01]]
Task: [[Projects/Active/Stevens online presence audit/_tasks/size-admissions-site|Size admissions site]]
Fetch log: [[Projects/Active/Stevens online presence audit/deliverables/admissions-fetch-log|admissions-fetch-log]]
Shape: [[Workspaces/AI Marketing Hub/Templates/TM-023-website-evidence-package|TM-023 Website Evidence Package]]

## Evidence files

Every locator below names one of these files and quotes text that appears in it verbatim, between backticks. All were retrieved on 2026-11-07 by `capture-pages.py` under the member's approval recorded in the fetch log. Saved files are under `Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t113009z-stevens-crawl-plan-website-01/`.

| Key | Source URL | File | SHA-256 (from fetch log) | Retrieved (UTC) |
| --- | --- | --- | --- | --- |
| L | the three rows of this Assignment | `Projects/Active/Stevens online presence audit/deliverables/admissions-fetch-log.md` | not applicable; the log is an output | 2026-11-07 |
| R | https://undergradadmissions.stevens.edu/robots.txt | `002-robots.txt` | see L | 2026-11-07T11:36:57Z |
| E | https://undergradadmissions.stevens.edu/sitemap.xml (error page) | `003-sitemap.html` | see L | 2026-11-07T11:36:58Z |

The home page request saved an empty file, `001-index.bin`, because the response was a redirect with no body.

## Assignment and coverage

- Question, intended downstream use and selected modules: How large is undergradadmissions.stevens.edu, and what page cap should its DataForSEO crawl use? Downstream use: the whole-site crawl plan. Selected modules: Assignment and coverage, robots policy, Site views. Page record, media and observed design: not applicable, because no page was captured.
- Site, allowed paths, locale, dates and excluded effects: https://undergradadmissions.stevens.edu only; exactly the three approved URLs; retrieved 2026-11-07. Excluded: any other URL, following the redirect, any crawl, any paid tool, JavaScript rendering.
- Required evidence and output owner: the files above; output owner is the Website role under the Assignment above.
- Fetch-log criterion: "Rows with a response outside 2xx or a redirect, and rows refused by robots.txt are no data. Rows marked robots unavailable or unparsable, errors, responses over 5 MB and HTML under 200 visible characters are no data too. Successful robots.txt rows describe the policy; they are not site-page evidence." Two of the three rows are no data under this rule: the home page (a redirect) and the sitemap (an HTTP error).
- Rights/handling and supplied approved Brand version: public pages of the client's own site, saved for analysis inside this Project only. No approved Brand version exists.

| Page identity | Discovered | Selected | Attempted | Captured | Body read | Visual inspected | Exact evidence/date | Gap or exclusion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| https://undergradadmissions.stevens.edu/ | Linked from the www home page (accepted initial capture pack) | Yes | Yes | No: 302 redirect, not followed | No | No | L; 2026-11-07T11:36:57Z | no data: redirect |
| https://undergradadmissions.stevens.edu/robots.txt | Approved by member | Yes | Yes | Yes, 200 | Yes | Not applicable | R; 2026-11-07T11:36:57Z | Policy evidence only |
| https://undergradadmissions.stevens.edu/sitemap.xml | Approved by member | Yes | Yes | No: 404 | Error page only | Not applicable | L, E; 2026-11-07T11:36:58Z | no data: HTTP error |

## Prior work disposition

| Imported source or manifest | What it supports | Evidence label and locator | Disposition: use, needs checking or leave out | Reason or follow-up task |
| --- | --- | --- | --- | --- |
| None | Nothing | no data | Not applicable | No prior work for Stevens was supplied or imported |

## Home page redirect

- [FETCH] The home page answered with a 302 redirect to the main site, at a plain `http` address, path `/sit/`. Locator: L `| https://undergradadmissions.stevens.edu/ | 302 | http://www.stevens.edu/sit/ |`
- [FETCH] The capture tool did not follow the redirect, so the destination page is no data. Locator: L `redirect not followed; no data`
- [INFER] From the two lines above: the root of undergradadmissions.stevens.edu does not serve a page of its own; it forwards visitors to the main site. The redirect target uses `http` rather than `https`, so a visitor probably passes through a second redirect before reaching a secure page. Whether `/sit/` exists on www.stevens.edu, and where it leads, is no data. To be checked by the crawl.

## robots.txt (policy, not page evidence)

- [FETCH] It blocks a crawler called gsa-crawler from the whole site. Locator: R `User-agent: gsa-crawler`
- [FETCH] It blocks OpenAI's GPTBot from the whole site. Locator: R `User-agent: GPTBot`
- [FETCH] Every other crawler is allowed everywhere: the general group has an empty Disallow line. Locator: R `User-agent: *`
- [FETCH] The file names no sitemap and sets no crawl delay. It is 8 lines and 99 bytes. Check: `wc -c 002-robots.txt` returns 99, and `grep -ci 'sitemap\|crawl-delay' 002-robots.txt` returns 0.
- [INFER] From the lines above and the accepted initial capture pack, which records that www.stevens.edu blocks no crawler: Stevens' rules for AI crawlers differ between hosts. GPTBot is blocked here and allowed on the main site. Relevant to the AI search visibility task.
- [INFER] The DataForSEO crawler identifies itself as a general crawler, not as gsa-crawler or GPTBot, so this policy would let it crawl the host.

## Site views

- [FETCH] No sitemap exists at the standard address: the request returned 404 with a page titled "Not Found". Locator: E `<title>Not Found</title>`
- [INFER] With no sitemap and a root that redirects to another host, a crawler that stays on undergradadmissions.stevens.edu has no starting points on this host. The number of pages the host serves is no data. Deep links to pages on this host from elsewhere, such as application or event pages, may exist; none was observed in this capture.

## Discovered logo and CSS URLs

None: no page was captured.

## Proposed page cap for the DataForSEO crawl

For the member to decide, inside the whole-site crawl plan.

- [INFER] A separate crawl starting at the root would most likely stop after the first redirect, because the redirect leaves the host. Two options:
  1. A small separate crawl capped at 100 pages. At the rate the crawl plan will verify, this bounds the cost to a few cents, and it records exactly what the host serves.
  2. No separate crawl. Instead, the www.stevens.edu crawl records how the main site links to and redirects from this host.
- Recommendation: option 1, because it costs little and turns the unknown page count into evidence.

## Author and human decisions

Review results live in the review records linked from the Task Result. Write no review status, table or verdict in this package.

- Author: Website role, carried out by claude-opus-5-5 in Claude Code VS Code session 0ec735d6-6bf7-4377-b92b-98540900c5eb.
- Human decisions: on 2026-11-07 the member approved fetching exactly nine URLs, three of them on this host; the approval is quoted verbatim in the fetch log. The member chose earlier the same day to include this host in the crawl.
- Unperformed external actions: no crawl, no paid provider call, no further fetch, the redirect was not followed, no publication.
