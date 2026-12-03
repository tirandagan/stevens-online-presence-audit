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

Settings for each DataForSEO On-Page Site Crawl task (`/on_page/task_post`). The setting names in the last three rows come from DataForSEO's documentation, which was not saved; the pilot confirms them by echoing each setting, and the run stops if it does not (see Stopping rules).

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
| robots_txt_merge_mode | `merge`, set explicitly, no custom rules | same | same | same |
| crawl_delay | 2000 milliseconds, set explicitly | same | same | same |
| user agent | provider default, read back from the pilot response | same | same | same |

Why these values:

- [RAW] The www sitemap lists 5,711 URLs. Locator: I `It lists 5,711 URLs.` The member chose the 6,000-page cap for www on 2026-11-07. [INFER] It covers the sitemap with about 5% headroom for pages found only through links. If the crawl reaches the cap, the summary will say so and the uncovered remainder is no data.
- [RAW] The admissions host has no sitemap, and the accepted pack proposes starting at the campus visit page, capped at 100 pages. Locator: A `No sitemap exists at the standard address` and A `capped at 100 pages`. [RAW] The pack also records, as its own inference from the 302 redirect, that the root does not serve a page of its own. Locator: A `does not serve a page of its own`. That page was never fetched; if it redirects off the host, the crawl records only that redirect.
- [RAW] The online cap of 300 pages is about 2.8 times its 107-URL sitemap. Locator: O `cap the online.stevens.edu crawl at 300 pages`
- [RAW] The www home page delivers its content without JavaScript. Locator: I `so the main content is present in the HTML without running JavaScript`. [INFER] So JavaScript and browser rendering are left off. [FETCH] Browser rendering would add $0.00495 per page: P `Full browser emulation: styles, fonts, video. Required for Core Web Vitals (LCP, CLS, FID).` followed by P `+$0.00495`. Page-speed field data will come instead from the free PageSpeed Insights run in the agent readiness task.
- [RAW] The admissions host blocks two named crawlers. Locator: A `It blocks a crawler named gsa-crawler from the whole site.` and A `It blocks a crawler named GPTBot from the whole site.` Which robots.txt group DataForSEO's crawler falls under depends on its user agent, which the pilot reads back before any main crawl is posted.

## Price and maximum charge

Rates, all from the saved On-Page pricing page:

- [FETCH] Base site crawl rate per crawled page: P `$0.00015$0.15 per 1K pages`
- [FETCH] Billing is per page crawled plus paid parameters: P `Your account will be billed based on the number of pages you need to crawl, as well as other paid parameters you specified in the API request.`
- [FETCH] Parameter costs stack on the base: P `Each parameter adds a fixed amount on top of the $0.00015 base; they stack additively`
- [FETCH] load_resources adds $0.0003 per page (total $0.00045). Locator: P `Load images, stylesheets, scripts; detect broken resources` followed by P `$0.00045` and P `+$0.0003`
- [FETCH] enable_content_parsing adds $0.00015 per page (total $0.0003). Locator: P `Parse page content structure and extract plain text` followed by P `$0.0003` and P `+$0.00015`
- [FETCH] The page cap is the spending cap: P `the max_crawl_pages field is effectively the spending cap for the task: multiply it by the rate for your chosen parameter set to get the maximum you can be charged.`
- [INFER] From the lines above: the per-page rate for these settings is $0.00015 + $0.0003 + $0.00015 = **$0.0006**.

| Task | Page cap | Rate per page | Maximum charge |
| --- | --- | --- | --- |
| Pilot, www | 10 | $0.0006 | $0.006 |
| www.stevens.edu | 6,000 | $0.0006 | $3.60 |
| undergradadmissions.stevens.edu | 100 | $0.0006 | $0.06 |
| online.stevens.edu | 300 | $0.0006 | $0.18 |
| **All crawl tasks** | **6,410** | | **$3.846** |

- **Total spending cap: $5.00.** It is about $1.15 above the crawl maximum. Result retrieval is not expected to cost anything, and the run stops on the first retrieval call that reports a cost (see Stopping rules).
- [FETCH] The live content-parsing endpoint is priced separately: P `/on_page/content_parsing/live` at P `Per task`, $0.00015. The run does not call it.
- [FETCH] Account terms: Q `$50 minimum top-up` and Q `Balance never expires`. If the account balance is below $5.00, a top-up is a separate spending decision for the member; the run stops before any paid call.
- [FETCH] DataForSEO accounts can top themselves up automatically: Q `You can also configure automatic balance top-ups.` [INFER] With automatic top-up on, a run could charge the member's card outside the $5.00 cap. **Pre-run condition:** the member confirms that automatic top-up is off on the DataForSEO account, and says so in the approval words.
- [FETCH] An optional extra guard the member controls: Q `Set daily spending limits for your entire account or individual APIs and endpoints to help manage your budget.` Setting one is the member's own account change.

## Provider facts not on the saved pages

These come from DataForSEO's documentation, read on 2026-11-07 through web reads that were not saved. They are not evidence for this plan. Each is checked against DataForSEO's own API responses before it matters, and a mismatch or a missing value stops the run.

| Fact as read | Source read | How the run checks it |
| --- | --- | --- |
| Setting names `robots_txt_merge_mode`, `crawl_delay`, `respect_sitemap`, `allow_subdomains`, `load_resources`, `enable_content_parsing` | https://docs.dataforseo.com/v3/on_page/task_post/ | The pilot response must echo each setting with the planned value; otherwise stop |
| `merge` keeps the site's robots.txt rules in force | same | Set explicitly; the pilot response must show `merge`. A pilot on www cannot show refusals, because www's robots.txt allows every path |
| The default user agent is `Mozilla/5.0 (compatible; RSiteAuditor)`, which falls under the general robots.txt group on all three hosts | same | The pilot response must report the user agent; stop if it is missing or matches `gsa-crawler` or `GPTBot` |
| When the charge is taken: at posting, as pages are crawled, or both | not stated on any page read | The account balance is re-read after the pilot and after each crawl; see Stopping rules |
| Every response carries a `cost` field | https://docs.dataforseo.com/v3/on_page/task_post/ | Stop if the balance check or the pilot response lacks it |
| The account balance comes from `https://api.dataforseo.com/v3/appendix/user_data` | URL taken from the BePrepared workspace's earlier balance script; documentation page: no data | Stop if the call fails or reports a cost |
| Retrieving summary, pages, duplicate tags, links, redirect chains, non-indexable pages and task-based content parsing is free; results stay available for 30 days | https://docs.dataforseo.com/v3/on_page/pages/ and sibling endpoint pages | Stop on the first retrieval response that reports a non-zero cost |
| A running crawl can be force-stopped, and pages already crawled stay charged | documentation page: no data | Used only if a stop rule fires during a crawl |

## Stopping rules and run order

0. **Pre-run condition.** The member's approval words confirm that automatic top-up is off on the DataForSEO account.
1. **Dry run.** The run script prints every request body it will send, without credentials, for comparison with the settings table. No request is sent.
2. **Balance check.** One call to the account endpoint. Stop if the balance is below $5.00, if the call reports any cost, or if it fails. Record the starting balance.
3. **Pilot.** Post the 10-page www task and wait for it to finish. Then re-read the balance. Stop unless all of these hold:
   - exactly 10 pages were crawled (www's sitemap lists 5,711, so a shorter pilot means something is wrong);
   - the observed rate is between $0.00054 and $0.0006 per page, where the observed rate is the larger of (reported cost ÷ pages crawled) and (balance drop since the start ÷ pages crawled). A rate above $0.0006 means a higher price; a rate below $0.00054, including no charge at all, means the charges have not shown up as planned. Both are cost mismatches;
   - every response has a cost field;
   - the response echoes every planned setting;
   - the reported user agent is present and not `gsa-crawler` or `GPTBot`;
   - the summary shows no error.
4. **Balance reconciliation.** Whenever the balance is re-read, stop if the drop since the start exceeds the summed reported costs by more than $0.0001, because that would mean charges the cost fields do not show.
5. **Main crawls, one at a time.** Before posting each task, check that the total charged so far, plus that task's page cap times the larger of the pilot's observed rate and $0.0006, stays at or under $5.00. Post it, poll the summary endpoint until it reports finished, then re-read the balance and reconcile as in step 4.
6. **Retrieval.** Call only these task-based endpoints: `/v3/on_page/summary/{id}`, `/v3/on_page/pages`, `/v3/on_page/duplicate_tags` (titles and descriptions), `/v3/on_page/redirect_chains`, `/v3/on_page/non_indexable`, `/v3/on_page/links` filtered to broken links, and `/v3/on_page/content_parsing` for each page's text. Never call `/on_page/content_parsing/live`. Stop on the first retrieval response that reports a non-zero cost. Re-read the balance and reconcile as in step 4 after the first call to each endpoint for each task, and after every 500 retrieval calls.
7. **General stop.** On any error response, any failed or partial crawl task, and any robots refusal of a start URL, post no further crawl task. Results of crawl tasks that already finished may still be retrieved under step 6, including its stop on the first non-zero cost and its balance reconciliation; nothing else runs. Nothing is retried without a new approval.
8. **Final reconciliation and record.** Re-read the balance at the end. Each stop, partial result, zero result and failure is recorded as its own state, never as success.

## Login handling

- The DataForSEO login is read at run time from the DataForSEO entry in the member's Claude configuration (`~/.claude.json`, the `dataforseo` server's `DATAFORSEO_USERNAME` and `DATAFORSEO_PASSWORD` settings). The member asked for the login to be found the way the BePrepared workspace found it, and that workspace's earlier balance script read the same entry.
- The values are never displayed, logged, saved in the vault, or written into any response file. Saved request bodies omit the authorization header.

## Results

- Saved under `Projects/Active/Stevens online presence audit/deliverables/crawl/<run date>/`, one folder per task, as the raw JSON DataForSEO returns, from the endpoints listed in step 6.
- A manifest lists every saved file with its SHA-256, the endpoint and request it answers (without credentials), the time, the HTTP status and the reported cost.
- A short run summary records pages crawled per site, whether a cap was reached, the starting and ending balance, the total reported cost and every stop or partial state.
- Total file size is no data until the run. Nothing is committed to Git without the member's separate decision.
- These results are evidence for the SEO health audit and later tasks. Interpreting them is that task's work, not this plan's.

## What cannot be undone, and effects on Stevens

- There is no rollback. A charge cannot be undone once DataForSEO takes it. The plan's maximum is $5.00.
- The crawls request up to 6,410 pages from Stevens' three hosts. [INFER] Because load_resources is on, they also request each page's images, stylesheets and scripts. Per the accepted packs, these come from other hosts too, including `images.stevens.edu` and `assets.stevens.edu` (I `Two more Stevens hosts appear only as sources of images or video`) and third parties such as learnwise.ai and Google Fonts (O `https://aiden.learnwise.ai/notification_cards.css`).
- The requests appear in those servers' logs under DataForSEO's user agent and could trip bot protection. The robots.txt policies captured earlier allow general crawlers on all three Stevens hosts.
- How long the run takes is no data. With the 2,000-millisecond delay set above, it may take several hours.
- The member is in contact with Stevens' CIO. Whether to give Stevens IT a heads-up before the run is the member's choice; the plan does not contact anyone.

## The workspace's DataForSEO access note

- [RAW] The note's default is to block every live call. Locator: N `Every live call is blocked.`
- [RAW] It requires a costed plan with a conservative maximum and a stopping rule, then fresh human approval of that exact costed call. Locator: N `show an immutable costed plan, conservative maximum charge, non-renewing` and N `obtain fresh human approval for that exact costed call;`
- [RAW] It gives the SEO role no permission, and it returns `blocked` when any gate is missing. Locator: N `| SEO | none |` and N `When any gate is missing, prepare a request specification from supplied`
- This plan meets the note's gates for a costed plan, a conservative maximum and stopping rules. **Three gates stay unmet:**
  - Gate 2 is only partly met. Prices are verified on saved primary pages; setting names, defaults and charge timing are checked at run time instead.
  - Gate 4's atomic budget reservation does not exist. Its non-renewing cap holds only if automatic top-up is off, which is why the plan makes that a pre-run condition.
  - Gate 6 is unmet because no controller enforces the plan. The substitutes are DataForSEO's per-task page cap, the script's checks above, and the optional daily limit in the member's dashboard.
- By the note's own rule, this run would be `blocked`. **Approving it means the member knowingly overrides the note's default deny for this one run.** The note stays a draft and keeps its default; the approval is not a standing permission.

## Approval the member gives

After the member accepts the reviewed plan, the approval is recorded with `team-record.py approve-external`, naming Claude Code as the party that applies it. The exact words are:

> I approve Claude Code running the reviewed DataForSEO crawl plan for Stevens: a 10-page pilot of www.stevens.edu, then www.stevens.edu capped at 6,000 pages, undergradadmissions.stevens.edu from /portal/campus-visit capped at 100 pages, and online.stevens.edu capped at 300 pages, at $0.0006 per page, with a total spending cap of $5.00, using my DataForSEO login from my Claude settings. Automatic top-up is off on my DataForSEO account, and I am overriding the access note's default for this one run.

- The approval binds this exact plan revision. Any change to targets, caps, settings or the total cap needs a new review and a new approval.
- Proposed expiry: 2026-11-14T23:00:00Z. Prices can change, so an approval not used by then lapses.

## Author and human decisions

Review results live in the review records linked from the Task Result. Write no review status, table or verdict in this package.

- Author: SEO role, carried out by claude-opus-5-5 in Claude Code VS Code session 0ec735d6-6bf7-4377-b92b-98540900c5eb.
- Human decisions on 2026-11-07: DataForSEO as the crawl tool; the resources and content depth under a 6,000-page cap for www; all three Stevens sites; the login found the way the BePrepared workspace found it; fetching the three DataForSEO pages, approved in words quoted verbatim in the fetch log; acceptance of both sizing packs, which proposed the admissions and online caps.
- Unperformed external actions: no DataForSEO API call, no spending, no account change, no contact with Stevens.
