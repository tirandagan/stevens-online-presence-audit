# Supplemental fetch plan: uncrawled www.stevens.edu pages

Assignment: [[AI Team/Sessions/assignments/2026-11-07t164536z-stevens-www-supplement-seo-01|2026-11-07t164536z-stevens-www-supplement-seo-01]]
Task: [[Projects/Active/Stevens online presence audit/_tasks/www-supplemental-crawl-plan|www supplemental crawl plan]] (approval rung 3)
Follows: [[Projects/Active/Stevens online presence audit/deliverables/crawl-plan|crawl-plan]], the accepted plan whose www crawl this supplements
Procedure: [[Workspaces/AI Marketing Hub/Skills/seo/seo-dataforseo/SKILL|SEO DataForSEO]] (retrieval specification only) and [[Workspaces/AI Marketing Hub/Apps/DataForSEO|DataForSEO access note]]

This plan is a retrieval specification. Writing it spends nothing and calls no DataForSEO API. It runs only after the member accepts this exact reviewed revision and gives the rung 3 approval described at the end.

## Evidence files

Every locator below names one of these files and quotes text that appears in it verbatim, between backticks.

| Key | What it is | File | Label when cited |
| --- | --- | --- | --- |
| P | https://dataforseo.com/pricing/on-page/onpage-api, visible text, retrieved 2026-11-07T12:01:13Z under the accepted crawl plan | `Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t113009z-stevens-crawl-plan-seo-01/002-onpage-api.txt` | [FETCH] |
| Q | https://dataforseo.com/pricing, visible text, retrieved 2026-11-07T12:01:14Z | `Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t113009z-stevens-crawl-plan-seo-01/003-pricing.txt` | [FETCH] |
| S | https://www.stevens.edu/sitemap.xml, retrieved 2026-11-07T10:52:02Z by the accepted first site capture | `Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/003-sitemap.xml` | [FETCH] |
| I | Accepted initial capture pack, www.stevens.edu | `Projects/Active/Stevens online presence audit/deliverables/initial-capture-pack.md` | [RAW] |
| C | Accepted crawl plan | `Projects/Active/Stevens online presence audit/deliverables/crawl-plan.md` | [RAW] |
| L | Log of the current, approved crawl run | `Projects/Active/Stevens online presence audit/deliverables/crawl/2026-11-07/run-log.txt` | [RAW] |
| N | The workspace's DataForSEO access note | `Workspaces/AI Marketing Hub/Apps/DataForSEO.md` | [RAW] |

## Why a supplement is needed

- [RAW] The accepted plan capped the www crawl at 6,000 pages. Locator: C `| max_crawl_pages | 10 | 6,000 | 100 | 300 |`
- [RAW] With 4,177 pages crawled, 2,653 more were queued. Locator: L `www: in_progress, crawled 4177, queue 2653`
- [INFER] From those two lines: at least 4,177 + 2,653 − 6,000 = 830 pages that the crawl found will not be crawled, and the queue can grow as more pages are read. The final number is no data until the www crawl ends.
- [FETCH] The sitemap lists 5,711 URLs. Locator: I `It lists 5,711 URLs.` and S `<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"`. Some sitemap URLs may also be among the uncrawled pages.

## Which URLs count as uncrawled

The list is built once, after the www crawl task (`11071345-2176-0216-0000-ea32135ab6c8`) has finished, from saved evidence only. No page is fetched to build it.

1. **Candidates.**
   - (a) Every `<loc>` URL in S.
   - (b) Every link target found by the www crawl task's own free `/v3/on_page/links` results, filtered to internal links (`direction` = `internal`) of type `anchor`. Retrieving these links is free and task-based; its cost check is in Stopping rules.
2. **Crawled.** Every `url` in the www crawl task's free `/v3/on_page/pages` results, whatever its status code.
3. **Normalisation**, applied to both sets:
   - the scheme and host are lowercased;
   - the `#fragment` is dropped;
   - an empty path becomes `/`, so `https://www.stevens.edu` becomes `https://www.stevens.edu/`;
   - the path is otherwise kept exactly, including its case.
4. **Matching key.** Each normalised URL has a matching key: the URL with one trailing slash removed from any path longer than `/`. A candidate counts as crawled when its key equals the key of any crawled URL. So `/x` and `/x/` are the same page for this rule.
5. **Query strings.**
   - A link-discovered candidate with a query string (`?`) is dropped. Such URLs are usually filtered, paged or tracking variants of a page.
   - [FETCH] No sitemap URL has a query string. Check: in S's folder, `grep -oE '<loc>[^<]*\?' 003-sitemap.xml | wc -l` returns 0.
6. **Exclusions.** A candidate is also dropped when any of these hold:
   - its host is not exactly `www.stevens.edu`;
   - its scheme is not `https`;
   - its path ends in `.pdf`, `.jpg`, `.jpeg`, `.png`, `.gif`, `.svg`, `.webp`, `.ico`, `.zip`, `.doc`, `.docx`, `.xls`, `.xlsx`, `.ppt`, `.pptx`, `.mp3`, `.mp4`, `.mov` or `.ics`, because these are files, not pages;
   - it is a `mailto:`, `tel:` or `javascript:` link.
7. **De-duplication.** The list is a set of matching keys: each page appears once. A link-discovered URL whose key is already on the list from the sitemap is not added again. The URL sent is the normalised URL first seen for that key, with sitemap URLs taking precedence.
8. **Order.** Uncrawled sitemap URLs come first, then the remaining link-discovered URLs. Each group is sorted alphabetically.
9. **Count cap.** At most **30,000** URLs, the first 30,000 in that order. Any URL beyond the cap is no data, and the run summary says how many. If the list holds more than 3,000 URLs, the run stops after the dry run until the member confirms the count in chat; that confirmation is recorded in the run log.
10. **Saving.** The list is saved as `uncrawled-urls.txt` with its SHA-256 before any paid call. The dry run prints:
    - the list's count, with its first and last URLs;
    - how many candidates each rule removed: crawled match, query string, other host or scheme, file extension, link scheme;
    - how many duplicates de-duplication removed.

[RAW] The accepted initial capture pack records, from the saved www robots.txt, that it does not block any path. Locator: I `The file has one group, for all user agents, and it allows every path.` (the pack labels it [FETCH] from the robots file). So no candidate is excluded for robots reasons. The robots check still runs per response (see Stopping rules).

## The calls

For each URL on the list, in order, two live calls are made. Each call carries one URL.

| Endpoint | What it returns | Request body | Settings |
| --- | --- | --- | --- |
| `/v3/on_page/instant_pages` | The page's on-page record: status code, title, meta, headings, checks, links count | `[{"url": "<the URL>"}]` | Everything else left at the provider default. No JavaScript, no browser rendering, no resource loading, no custom user agent is requested |
| `/v3/on_page/content_parsing/live` | The page's text structure | `[{"url": "<the URL>"}]` | Provider default |

**Why only the uncrawled pages are reached.** Both endpoints fetch exactly the one URL in the request and do not follow links. That fact comes from DataForSEO's documentation and is checked at run time; see Provider facts. The list contains only uncrawled URLs.

**Never called:** `/on_page/task_post`, which would start another crawl, and `/on_page/page_screenshot`.

**Not like for like with the main crawl.** [RAW] The accepted crawl loaded each page's resources. Locator: C `| load_resources | true | true | true | true |`. The supplement requests no resource loading, so its page records lack the resource checks the crawled pages have. The SEO health audit must not compare the two sets on resource findings.

**Pacing.** One request at a time, with at least 2 seconds between requests. That matches the crawl delay of the accepted crawl. [RAW] Locator: C `| crawl_delay | 2000 milliseconds, set explicitly | same | same | same |`. [INFER] At 2 requests per URL, each URL takes at least 4 seconds, so 1,000 URLs take at least about 67 minutes.

## Price and maximum charge

- [FETCH] Instant Pages is billed per task at $0.00015: P `/on_page/instant_pages` followed by P `Per task` and P `$0.00015`.
- [FETCH] Content Parsing Live is billed per task at $0.00015: P `/on_page/content_parsing/live` followed by P `Per task` and P `$0.00015`.
- [FETCH] The same page restates both prices per page: P `The instant endpoints are priced per page as well: Instant Pages and Content Parsing Live cost $0.00015 per page, while Page Screenshot costs $0.0048 per page.`
- [FETCH] Parameters can change prices, and support differs by endpoint: P `Parameter support differs by endpoint. Check the endpoint documentation before applying parameters.` That is why the plan sends no optional parameter. A price for any parameter on these two endpoints is no data.
- [INFER] From the lines above: each URL costs $0.00015 + $0.00015 = **$0.0003**.

| Part | URLs | Rate per URL | Maximum charge |
| --- | --- | --- | --- |
| Pilot (first 10 URLs on the list) | 10 | $0.0003 | $0.003 |
| Remainder | up to 29,990 | $0.0003 | $8.997 |
| **Total** | **up to 30,000** | | **$9.00** |

- **Total spending cap: $10.00**, the amount the member set. It is $1.00 above the maximum charge.
- [FETCH] Account terms: Q `$50 minimum top-up` and Q `You can also configure automatic balance top-ups.` [INFER] With automatic top-up on, a run could charge the member's card outside the cap. **Pre-run condition:** the member confirms that automatic top-up is off, and says so in the approval words.
- The free retrievals (links and pages of the www crawl task) are expected to cost nothing. The run stops on the first one that reports a cost.
- [FETCH] An optional backstop the member controls: Q `Set daily spending limits for your entire account or individual APIs and endpoints to help manage your budget.` A daily limit of $10 would hold the cap on DataForSEO's side even if the script failed. Setting it is the member's own account change, recommended but not required.

## Provider facts not on the saved pages

These were **not read or saved** for this plan. They are working assumptions from DataForSEO's documentation pages named below, last consulted before this session (read date: no data). They are not evidence. Each is checked against DataForSEO's own responses before it matters, and a mismatch or a missing value stops the run.

| Assumption | Documentation page (not saved) | How the run checks it |
| --- | --- | --- |
| Instant Pages takes a `url` field, fetches only that URL, and returns one page record | https://docs.dataforseo.com/v3/on_page/instant_pages/ | Pilot: each response holds exactly one page item whose `url` equals the requested URL; otherwise stop |
| Content Parsing Live takes a `url` field and returns that page's content | https://docs.dataforseo.com/v3/on_page/content_parsing/live/ | Pilot: each response holds a result for the requested URL; otherwise stop |
| Every response carries a top-level `cost` field | same pages | Stop on any response without it |
| Links results carry `direction`, `type` and the target URL; pages results carry `url` | https://docs.dataforseo.com/v3/on_page/links/ and https://docs.dataforseo.com/v3/on_page/pages/ | Dry run: the list is not built, and the run stops, if any of these fields is missing |
| Task-based results stay available for 30 days and are free to retrieve | https://docs.dataforseo.com/v3/on_page/pages/ | Stop on the first non-zero retrieval cost; a missing task is a stop |
| How the instant endpoints treat robots.txt, and which user agent they send | no data | The user agent is recorded if a response reports it. Any response saying robots.txt blocked the URL stops the run |

## Stopping rules and run order

0. **Pre-run conditions.**
   - The current approved crawl run has ended and written its run summary.
   - The member has paused all other use of the DataForSEO account until this run ends.
   - The approval words confirm that automatic top-up is off.
1. **Free retrieval and list.** Retrieve the www crawl task's pages and internal links. Stop on the first response that reports a non-zero cost. Re-read the balance after the first call to each endpoint and every 500 calls. Stop if the balance drop exceeds the summed reported costs by more than $0.0001. Build and save the list as above.
2. **Dry run.** Print the list's count, its first and last URLs and the two request bodies for the first URL, without credentials. No paid request is sent.
3. **Balance check.** Stop if the balance is below $10.00, if the call reports a cost, or if it fails. Record the starting balance.
4. **Pilot.** Run the first 10 URLs, both calls each. Then re-read the balance. Stop unless all of these hold:
   - all 20 responses succeeded and each has a cost field;
   - each response is for its requested URL;
   - the observed rate is between $0.00027 and $0.0003 per URL. The observed rate is the larger of (summed reported cost ÷ 10) and (balance drop since the start ÷ 10). A rate above $0.0003 means a higher price. A rate below $0.00027, including no charge at all, means the charges have not shown up as planned;
   - no response reports a robots.txt refusal.
5. **Remainder, in batches of 500 URLs.**
   - "Charged so far" means the larger of the summed reported cost and the balance drop since the start.
   - Before each batch, check that the amount charged so far, plus the batch size times the larger of the pilot's observed rate and $0.0003, stays at or under $10.00. A shorter final batch uses its own size.
   - Within a batch, re-read the free balance after every 50 URLs. After each batch, re-read it again. Each time, stop if the drop exceeds the summed reported costs by more than $0.0001.
6. **General stop.** Each of these stops the run at once:
   - any API error response;
   - any response without a cost field;
   - any paid call reporting a cost other than exactly $0.00015, whether higher, lower or zero;
   - any robots.txt refusal. A Stevens page answering 404, 500 or a redirect is a result, not an error: it is saved as returned. Nothing is retried without a new approval.
7. **Final reconciliation and record.** Re-read the balance at the end. Each stop, partial result and failure is recorded as its own state, never as success.

## Login handling

- The DataForSEO login is read at run time from the DataForSEO entry in the member's Claude configuration (`~/.claude.json`, the `dataforseo` server's `DATAFORSEO_USERNAME` and `DATAFORSEO_PASSWORD` settings), as in the accepted crawl plan.
- The values are never displayed, logged, saved in the vault or written into any response file. Saved request bodies omit the authorization header.

## Results

- Saved under `Projects/Active/Stevens online presence audit/deliverables/crawl/<run date>/www-supplement/`:
  - `uncrawled-urls.txt`;
  - the raw JSON of every response;
  - a `manifest.json` listing every saved file with its SHA-256, the endpoint and request it answers (without credentials), the time, the HTTP status and the reported cost;
  - a run summary with URLs fetched, URLs beyond the cap, the starting and ending balance, the total reported cost and every stop or partial state.
- Nothing is committed to Git without the member's separate decision. Interpreting the results is the SEO health audit's work.

## What cannot be undone, and effects on Stevens

- There is no rollback. A charge cannot be undone once DataForSEO takes it. The plan's cap is $10.00.
- [INFER] Each URL on the list is requested twice from www.stevens.edu, once per endpoint: up to 60,000 requests. They are spaced at least 2 seconds apart, so no more than one request goes out every 2 seconds. They appear in Stevens' server logs under DataForSEO's user agent and could trip bot protection.
- How long the run takes is no data until the list is built. At the pacing above, 5,000 URLs would take at least about 5.5 hours.
- Whether to give Stevens IT a heads-up is the member's choice. The plan contacts no one.

## The workspace's DataForSEO access note

- [RAW] Its default is to block every live call. Locator: N `Every live call is blocked.`
- [RAW] It gives the SEO role no permission. Locator: N `| SEO | none |`
- The same three gates the accepted crawl plan named stay unmet here:
  - gate 2 is only partly met (prices are on saved pages, request shapes are checked at run time);
  - gate 4 has no atomic budget reservation (the cap holds only with automatic top-up off);
  - gate 6 has no controller enforcing the plan (the script's checks and the URL-count cap stand in).
- **Approving this run means the member knowingly overrides the note's default deny for this one run.** The note keeps its default; the approval is not standing permission.

## Approval the member gives

After the member accepts the reviewed plan, the approval is recorded with `team-record.py approve-external`, naming Claude Code as the party that applies it. The exact words are:

> I approve Claude Code running the reviewed DataForSEO supplemental plan for Stevens: Instant Pages and Content Parsing Live calls for up to 30,000 uncrawled www.stevens.edu URLs derived as the plan states, starting with a 10-URL pilot, at $0.0003 per URL, with a total spending cap of $10.00, using my DataForSEO login from my Claude settings. Automatic top-up is off on my DataForSEO account, I have paused all other use of that account until this run ends, and I am overriding the access note's default for this one run.

- The approval binds this exact plan revision. Any change to the derivation rule, endpoints, caps or total cap needs a new review and a new approval.
- Proposed expiry: 2026-11-14T23:00:00Z.

## Author and human decisions

Review results live in the review records linked from the Task Result. Write no review status, table or verdict in this package.

- Author: SEO role, carried out by claude-opus-5-5 in Claude Code VS Code session 0ec735d6-6bf7-4377-b92b-98540900c5eb.
- Human decisions on 2026-11-07, quoted in the task note: the member asked for a revised plan for just the uncrawled www.stevens.edu pages, and set up to $10 more as the budget.
- Unperformed external actions: no DataForSEO call, no spending, no account change, no contact with Stevens.
