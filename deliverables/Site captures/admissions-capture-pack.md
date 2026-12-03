# Capture pack: undergradadmissions.stevens.edu

Assignment: [[AI Team/Sessions/assignments/2026-11-07t113009z-stevens-crawl-plan-website-01|2026-11-07t113009z-stevens-crawl-plan-website-01]]
Task: [[Projects/Active/Stevens online presence audit/_tasks/size-admissions-site|Size admissions site]]
Fetch log: [[Projects/Active/Stevens online presence audit/deliverables/admissions-fetch-log|admissions-fetch-log]]
Shape: [[Workspaces/AI Marketing Hub/Templates/TM-023-website-evidence-package|TM-023 Website Evidence Package]]

## Evidence files

Every locator below names one of these files and quotes text that appears in it verbatim, between backticks. Checks name the command that reproduces a number, run inside the folder that holds the file.

| Key | What it is | File | Label when cited |
| --- | --- | --- | --- |
| L | This Assignment's fetch log | `Projects/Active/Stevens online presence audit/deliverables/admissions-fetch-log.md` | [FETCH] |
| R | https://undergradadmissions.stevens.edu/robots.txt, retrieved 2026-11-07T11:36:57Z | `Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t113009z-stevens-crawl-plan-website-01/002-robots.txt` | [FETCH] |
| E | https://undergradadmissions.stevens.edu/sitemap.xml error page, retrieved 2026-11-07T11:36:58Z | `Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t113009z-stevens-crawl-plan-website-01/003-sitemap.html` | [FETCH] |
| W | The www.stevens.edu home page saved by the earlier, accepted first site capture | `Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/001-index.html` | [RAW] |
| I | The accepted initial capture pack for www.stevens.edu | `Projects/Active/Stevens online presence audit/deliverables/initial-capture-pack.md` | [RAW] |

SHA-256 values for L's saved files are in L. The home page request saved an empty file, `001-index.bin`, because the response was a redirect with no body.

## Assignment and coverage

- Question, intended downstream use and selected modules: How large is undergradadmissions.stevens.edu, and what page cap should its DataForSEO crawl use? Downstream use: the whole-site crawl plan. Selected modules: Assignment and coverage, robots policy, Site views. Page record, media and observed design: not applicable, because no page was captured.
- Site, allowed paths, locale, dates and excluded effects: https://undergradadmissions.stevens.edu only; exactly the three approved URLs; retrieved 2026-11-07. Excluded: any other URL, following the redirect, any crawl, any paid tool, JavaScript rendering.
- Required evidence and output owner: the files above; output owner is the Website role under the Assignment above.
- Fetch-log criterion: "Rows with a response outside 2xx or a redirect, and rows refused by robots.txt are no data. Rows marked robots unavailable or unparsable, errors, responses over 5 MB and HTML under 200 visible characters are no data too. Successful robots.txt rows describe the policy; they are not site-page evidence." Two of the three rows are no data under this rule: the home page (a redirect) and the sitemap (an HTTP error).
- Rights/handling and supplied approved Brand version: public pages of the client's own site, saved for analysis inside this Project only. No approved Brand version exists.

| Page identity | Discovered | Selected | Attempted | Captured | Body read | Visual inspected | Exact evidence/date | Gap or exclusion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| https://undergradadmissions.stevens.edu/ | Named by the member's approved URL list; the www home page does not link to it | Yes | Yes | No: 302 redirect, not followed | No | No | L; 2026-11-07T11:36:57Z | no data: redirect |
| https://undergradadmissions.stevens.edu/robots.txt | Approved by member | Yes | Yes | Yes, 200 | Yes | Not applicable | R; 2026-11-07T11:36:57Z | Policy evidence only |
| https://undergradadmissions.stevens.edu/sitemap.xml | Approved by member | Yes | Yes | No: 404 | Error page only | Not applicable | L, E; 2026-11-07T11:36:58Z | no data: HTTP error |
| https://undergradadmissions.stevens.edu/portal/campus-visit | Linked from the www home page (W) | No | No | No | No | No | W | no data: not fetched |

## Prior work disposition

| Imported source or manifest | What it supports | Evidence label and locator | Disposition: use, needs checking or leave out | Reason or follow-up task |
| --- | --- | --- | --- | --- |
| None | Nothing | no data | Not applicable | No prior work for Stevens was supplied or imported |

## Home page redirect

- [FETCH] The home page answered with a 302 redirect to the main site, at a plain `http` address, path `/sit/`. Locator: L `| https://undergradadmissions.stevens.edu/ | 302 | http://www.stevens.edu/sit/ |`
- [FETCH] The capture tool did not follow the redirect, so the destination page is no data. Locator: L `redirect not followed; no data`
- [INFER] From the two lines above: the root of undergradadmissions.stevens.edu does not serve a page of its own; it forwards visitors to the main site. Where `http://www.stevens.edu/sit/` leads, and whether it redirects again, is no data. To be checked by the crawl.

## robots.txt (policy, not page evidence)

- [FETCH] It blocks a crawler named gsa-crawler from the whole site. Locator: R `User-agent: gsa-crawler`
- [FETCH] It blocks a crawler named GPTBot from the whole site. Locator: R `User-agent: GPTBot`
- [FETCH] Every other crawler is allowed everywhere: the general group has an empty Disallow line. Locator: R `User-agent: *`
- [FETCH] The file names no sitemap and sets no crawl delay. It is 8 lines and 99 bytes. Check: `grep -c '' 002-robots.txt` returns 8, `wc -c < 002-robots.txt` returns 99, and `grep -ci 'sitemap\|crawl-delay' 002-robots.txt` returns 0.
- [RAW] The accepted initial capture pack records that the www robots.txt has a single group for all user agents. Locator: I `The file has one group, for all user agents, and it allows every path.`
- [INFER] From the lines above: Stevens' crawler rules differ between hosts. GPTBot is blocked on this host and not on www.stevens.edu. Relevant to the AI search visibility and agent readiness tasks.
- The user agent the DataForSEO crawler will send, and so which group above applies to it, is no data here. The crawl plan must state it.

## Site views

- [FETCH] No sitemap exists at the standard address: the request returned 404 with a page titled "Not Found". Locator: E `<title>Not Found</title>`
- [RAW] The www home page links to one page on this host, the campus visit page. Locator: W `href="https://undergradadmissions.stevens.edu/portal/campus-visit"`
- [RAW] The www home page has no link to this host's root. Check: `grep -c 'href="https://undergradadmissions.stevens.edu/"' 001-index.html`, run in W's folder, returns 0.
- [INFER] From the lines above: a crawl that starts at this host's root would record only the redirect, because the redirect leaves the host. A crawl that starts at `/portal/campus-visit` would record the pages reachable from that page on this host. How many there are is no data.

## Discovered logo and CSS URLs

None: no page was captured.

## Proposed page cap for the DataForSEO crawl

For the member to decide, inside the whole-site crawl plan.

1. A separate crawl that starts at `https://undergradadmissions.stevens.edu/portal/campus-visit`, capped at 100 pages, to record what this host serves from its one known page. The root redirect is recorded either way.
2. No separate crawl. The www.stevens.edu crawl records how the main site links to this host.

Recommendation: option 1, because it turns the unknown page count into evidence. Its cost is no data until the crawl plan saves DataForSEO's pricing pages.

## Author and human decisions

Review results live in the review records linked from the Task Result. Write no review status, table or verdict in this package.

- Author: Website role, carried out by claude-opus-5-5 in Claude Code VS Code session 0ec735d6-6bf7-4377-b92b-98540900c5eb.
- Human decisions: on 2026-11-07 the member approved fetching exactly nine URLs, three of them on this host; the approval is quoted verbatim in the fetch log. The member chose earlier the same day to include this host in the crawl.
- Unperformed external actions: no crawl, no paid provider call, no further fetch, the redirect was not followed, no publication.
