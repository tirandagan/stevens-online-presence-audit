# Whole-site crawl plan: Stevens Institute of Technology

Assignment: [[AI Team/Sessions/assignments/2026-11-07t113009z-stevens-crawl-plan-seo-01|2026-11-07t113009z-stevens-crawl-plan-seo-01]]
Task: [[Projects/Active/Stevens online presence audit/_tasks/whole-site-crawl-plan|Whole-site crawl plan]] (approval rung 3)
Fetch log: [[Projects/Active/Stevens online presence audit/deliverables/crawl-plan-fetch-log|crawl-plan-fetch-log]]
Procedure: [[Workspaces/AI Marketing Hub/Skills/seo/seo-dataforseo/SKILL|SEO DataForSEO]] (retrieval specification only) and [[Workspaces/AI Marketing Hub/Apps/DataForSEO|DataForSEO access note]]

This plan is a retrieval specification. Writing it spends nothing and calls no DataForSEO API. The crawl runs only after the member accepts this exact reviewed revision and gives the rung 3 approval described at the end.

## Evidence files

Every locator below names one of these files and quotes text that appears in it verbatim, between backticks.

| Key | What it is | File | Label when cited |
| --- | --- | --- | --- |
| P | https://dataforseo.com/pricing/on-page/onpage-api, visible text, retrieved 2026-11-07T12:01:13Z | `Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t113009z-stevens-crawl-plan-seo-01/002-onpage-api.txt` | [FETCH] |
| Q | https://dataforseo.com/pricing, visible text, retrieved 2026-11-07T12:01:14Z | `Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t113009z-stevens-crawl-plan-seo-01/003-pricing.txt` | [FETCH] |
| I | Accepted initial capture pack, www.stevens.edu | `Projects/Active/Stevens online presence audit/deliverables/initial-capture-pack.md` | [RAW] |
| A | Accepted capture pack, undergradadmissions.stevens.edu | `Projects/Active/Stevens online presence audit/deliverables/admissions-capture-pack.md` | [RAW] |
| O | Accepted capture pack, online.stevens.edu | `Projects/Active/Stevens online presence audit/deliverables/online-capture-pack.md` | [RAW] |
| N | The workspace's DataForSEO access note | `Workspaces/AI Marketing Hub/Apps/DataForSEO.md` | [RAW] |

SHA-256 values for P and Q are in the fetch log. The saved robots.txt for dataforseo.com does not disallow either pricing page.

## Decision and scope

| Field | Value |
| --- | --- |
| Workspace | AIMH Home, Stevens online presence audit Project, client Stevens Institute of Technology |
| Decision | Which technical SEO problems the three Stevens sites have, for the SEO health audit task, and the page text the brand, AI search and agent readiness tasks will read |
| Targets | www.stevens.edu, undergradadmissions.stevens.edu, online.stevens.edu, each crawled as its own task with no other subdomain |
| Market | Not applicable: a site crawl records what each server returns, not search results for a place or language |
| Time | The run date, recorded on every saved response. Results describe the sites on that date only |
| Coverage | At most 6,000 pages on www, 100 on admissions and 300 on online, plus a 10-page pilot on www |
| Artifact | Raw DataForSEO responses saved under this Project, a manifest of their SHA-256 values and costs, and a short run summary |
| Authority | Rung 3. No call is made until the member's approval of this exact revision is recorded |

## The crawl tasks

Settings for each DataForSEO On-Page Site Crawl task (`/on_page/task_post`).

| Setting | Pilot | www.stevens.edu | undergradadmissions.stevens.edu | online.stevens.edu |
| --- | --- | --- | --- | --- |
| target | `www.stevens.edu` | `www.stevens.edu` | `undergradadmissions.stevens.edu` | `online.stevens.edu` |
| start_url | `https://www.stevens.edu/` | `https://www.stevens.edu/` | `https://undergradadmissions.stevens.edu/portal/campus-visit` | `https://online.stevens.edu/` |
| max_crawl_pages | 10 | 6,000 | 100 | 300 |
| load_resources | true | true | true | true |
| enable_content_parsing | true | true | true | true |
| enable_javascript and enable_browser_rendering | false | false | false | false |
| respect_sitemap | true | true | false: the host has no sitemap | true |
| allow_subdomains | false | false | false | false |
| robots.txt handling | provider default, no custom rules | same | same | same |
| crawl delay | provider default | same | same | same |
| user agent | provider default | same | same | same |

Why these values:

- [RAW] The www sitemap lists 5,711 URLs. Locator: I `It lists 5,711 URLs.` [INFER] A 6,000-page cap covers the sitemap with about 5% headroom for pages found only through links. If the crawl reaches the cap, the summary will say so and the uncovered remainder is no data.
- [RAW] The admissions root redirects off the host and the host has no sitemap; the one known page is the campus visit page, capped at 100 pages. Locator: A `capped at 100 pages`
- [RAW] The online cap of 300 pages is about 2.8 times its 107-URL sitemap. Locator: O `cap the online.stevens.edu crawl at 300 pages`
- [RAW] The www home page delivers its content without JavaScript. Locator: I `so the main content is present in the HTML without running JavaScript`. [INFER] So JavaScript and browser rendering, which cost far more per page, are left off. Their cost: [FETCH] P `Full browser emulation: styles, fonts, video. Required for Core Web Vitals (LCP, CLS, FID).` Page-speed field data will come instead from the free PageSpeed Insights run in the agent readiness task.
- [RAW] The admissions host blocks two named crawlers. Locator: A `It blocks a crawler named GPTBot from the whole site.` Which robots.txt group DataForSEO's crawler falls under depends on its user agent, which is not on the saved pages: see the unsaved facts below.

## Price and maximum charge

Rates, all from the saved On-Page pricing page:

- [FETCH] Base site crawl rate per crawled page: P `$0.00015$0.15 per 1K pages`
- [FETCH] Billing is per page crawled plus paid parameters: P `Your account will be billed based on the number of pages you need to crawl, as well as other paid parameters you specified in the API request.`
- [FETCH] Parameter costs stack on the base: P `Each parameter adds a fixed amount on top of the $0.00015 base; they stack additively`
- [FETCH] load_resources adds $0.0003 per page (total $0.00045). Locator: P `Load images, stylesheets, scripts; detect broken resources` followed by P `+$0.0003`
- [FETCH] enable_content_parsing adds $0.00015 per page (total $0.0003). Locator: P `Parse page content structure and extract plain text`
- [FETCH] The page cap is the spending cap: P `the max_crawl_pages field is effectively the spending cap for the task: multiply it by the rate for your chosen parameter set to get the maximum you can be charged.`
- [INFER] From the lines above: the per-page rate for these settings is $0.00015 + $0.0003 + $0.00015 = **$0.0006**.

| Task | Page cap | Rate per page | Maximum charge |
| --- | --- | --- | --- |
| Pilot, www | 10 | $0.0006 | $0.006 |
| www.stevens.edu | 6,000 | $0.0006 | $3.60 |
| undergradadmissions.stevens.edu | 100 | $0.0006 | $0.06 |
| online.stevens.edu | 300 | $0.0006 | $0.18 |
| **All crawl tasks** | **6,410** | | **$3.846** |

- Result retrieval: the saved pages do not price the result endpoints, including content retrieval. That cost is no data. The run therefore carries a **total spending cap of $5.00**, about $1.15 above the crawl maximum, enforced as described under Stopping rules.
- [FETCH] Account terms: Q `$50 minimum top-up` and Q `Balance never expires`. If the account balance is below $5.00, a top-up is a separate spending decision for the member; the run stops before any paid call.
- [FETCH] An independent guard the member controls: Q `Set daily spending limits for your entire account or individual APIs and endpoints to help manage your budget.` Setting one is the member's own account change and optional.

## Provider facts not on the saved pages

These come from DataForSEO's documentation, read on 2026-11-07 through web reads that were not saved. They are not evidence for this plan. Each is rechecked against DataForSEO's own API responses during the balance check and the pilot, and any mismatch stops the run.

| Fact as read | Source read | Recheck at run time |
| --- | --- | --- |
| The crawler follows robots.txt by default (`robots_txt_merge_mode` defaults to `merge`) | https://docs.dataforseo.com/v3/on_page/task_post/ | The pilot summary reports pages refused by robots.txt, if any |
| Default crawl delay is 2,000 milliseconds | same | Recorded from the pilot's task settings in the response |
| Default user agent is `Mozilla/5.0 (compatible; RSiteAuditor)`, so it falls under the general robots.txt group on all three hosts | same | Recorded from the response; if it matches a blocked group, the affected crawl is not posted |
| Retrieving pages, duplicate tags, links, redirect chains and non-indexable pages is free; results stay available for 30 days | https://docs.dataforseo.com/v3/on_page/pages/ and sibling endpoint pages | Every response's own cost field is read; any non-zero retrieval cost counts toward the $5.00 cap |
| Every response carries a `cost` field; `/v3/appendix/user_data` returns the account balance | DataForSEO API documentation | If the balance check or the pilot response lacks a cost field, the run stops |
| A running crawl can be force-stopped | DataForSEO API documentation | Not needed unless a stop rule fires; charges for pages already crawled remain |

## Stopping rules and run order

1. **Dry run.** The run script prints every request body it will send, without credentials. The member or reviewer can compare them with the settings table. No request is sent in this step.
2. **Balance check.** One call to the account endpoint. Stop if the balance is below $5.00, if the call reports any cost, or if it fails.
3. **Pilot.** Post the 10-page www task and wait for it to finish. Stop if the reported cost exceeds $0.006, if more than 10 pages were crawled, if any response lacks a cost field, if the reported user agent matches a blocked robots.txt group on any target, or if the summary shows an error.
4. **Main crawls.** Post the three tasks with exactly the settings above. Poll the summary endpoint until each reports finished.
5. **Retrieval.** Save the summary, every page record (paginated), duplicate titles and descriptions, redirect chains, non-indexable pages, broken links, and each page's parsed text.
6. **Running total.** The script adds the cost field of every response. Before each paid call it checks that the total plus that call's maximum stays at or under $5.00, and stops otherwise. It also stops on any error, any unexpected cost and any robots refusal of a start URL.
7. **Record.** Each stop, partial result, zero result and failure is recorded as its own state, never as success.

## Login handling

- The DataForSEO login is read at run time from the DataForSEO entry in the member's Claude configuration (`~/.claude.json`, the `dataforseo` server's `DATAFORSEO_USERNAME` and `DATAFORSEO_PASSWORD` settings). The member asked for the login to be found the way the BePrepared workspace found it, and that workspace's earlier balance script read the same entry.
- The values are never displayed, logged, saved in the vault, or written into any response file. Saved request bodies omit the authorization header.

## Results

- Saved under `Projects/Active/Stevens online presence audit/deliverables/crawl/<run date>/`, one folder per task, as the raw JSON DataForSEO returns.
- A manifest lists every saved file with its SHA-256, the request it answers (without credentials), the time, the HTTP status and the reported cost.
- A short run summary records pages crawled per site, whether a cap was reached, the total reported cost and every stop or partial state.
- Total file size is no data until the run. Nothing is committed to Git without the member's separate decision.
- These results are evidence for the SEO health audit and later tasks. Interpreting them is that task's work, not this plan's.

## What cannot be undone, and effects on Stevens

- The charge cannot be undone once DataForSEO reports it. The plan's maximum is $5.00.
- The crawls send up to 6,410 page requests, plus resource requests, to Stevens' three servers over several hours. They appear in Stevens' server logs under DataForSEO's user agent and could trip bot protection. The robots.txt policies captured earlier allow general crawlers on all three hosts.
- The member is in contact with Stevens' CIO. Whether to give Stevens IT a heads-up before the run is the member's choice; the plan does not contact anyone.
- Stopping early: a force-stop, if the run needs it, keeps the charges for pages already crawled.

## The workspace's DataForSEO access note

- [RAW] The note's default is to block every live call. Locator: N `Every live call is blocked.`
- [RAW] It requires a costed plan with a conservative maximum and a stopping rule, then fresh human approval of that exact costed call. Locator: N `show an immutable costed plan, conservative maximum charge, non-renewing` and N `obtain fresh human approval for that exact costed call;`
- This plan supplies the costed plan, the maximum, the stopping rules and the rollback. Two gates have no workspace mechanism: there is no atomic budget reservation and no controller that enforces the plan. The closest substitutes are DataForSEO's own per-task page cap, the script's running-total stop, and the optional daily spending limit in the member's DataForSEO dashboard.
- The note stays a draft and keeps its default. The member's recorded rung 3 approval covers this one run only. It is not a standing permission.

## Approval the member gives

After the member accepts the reviewed plan, the approval is recorded with `team-record.py approve-external`, naming Claude Code as the party that applies it. The member's words must state the action, the targets, the caps and the total. For example:

> I approve Claude Code running the reviewed DataForSEO crawl plan for Stevens: a 10-page pilot of www.stevens.edu, then www.stevens.edu capped at 6,000 pages, undergradadmissions.stevens.edu from /portal/campus-visit capped at 100 pages, and online.stevens.edu capped at 300 pages, at $0.0006 per page, with a total spending cap of $5.00, using my DataForSEO login from my Claude settings.

- The approval binds this exact plan revision. Any change to targets, caps, settings or the total cap needs a new review and a new approval.
- Proposed expiry: 2026-11-14T23:00:00Z. Prices can change, so an approval not used by then lapses.

## Author and human decisions

Review results live in the review records linked from the Task Result. Write no review status, table or verdict in this package.

- Author: SEO role, carried out by claude-opus-5-5 in Claude Code VS Code session 0ec735d6-6bf7-4377-b92b-98540900c5eb.
- Human decisions on 2026-11-07: DataForSEO as the crawl tool; the resources and content depth under a 6,000-page cap for www; all three Stevens sites; the login found the way the BePrepared workspace found it; fetching the three DataForSEO pages, approved in words quoted verbatim in the fetch log; acceptance of both sizing packs, which proposed the admissions and online caps.
- Unperformed external actions: no DataForSEO API call, no spending, no account change, no contact with Stevens.
