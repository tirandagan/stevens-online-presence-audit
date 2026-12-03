# Supplement run summary, 2026-11-07

Plan: [[Projects/Active/Stevens online presence audit/deliverables/www-supplement-plan|www-supplement-plan]] (SHA-256 88d01c0c7906d53a629d06a1fc78243d318461f44050ae76d08eaa035ca8d102)
Approval: [[AI Team/Approvals/queue/2026-11-07-stevens-dataforseo-www-supplement|2026-11-07-stevens-dataforseo-www-supplement]]
Files: `uncrawled-urls.txt` (the list, SHA-256 653f0c347dbed74a4bceb56703f1fc4016c30cf33d3235ee98fe61e7c48f021b) and `list-summary.json` (its derivation counts); `manifest.json`, `run-log.txt` and the `run-summary-*.json` files from each pass. `uncrawled-urls-superseded-1.txt` and `list-summary-superseded-1.json` are the first list, kept for the record.

## Outcome

All 973 URLs on the list were fetched with `/v3/on_page/instant_pages` and `/v3/on_page/content_parsing/live`, ending at 2026-11-08T00:23:06Z.

| Item | Value |
| --- | --- |
| Candidates | 5,711 sitemap URLs and 600,908 internal anchor links from the www crawl task |
| Removed | 594,642 crawled matches, 8,846 link URLs with a query string, 2,023 duplicates, 86 other host or scheme, 49 file extensions |
| List | 973 URLs: 1 from the sitemap, 972 from links |
| Redirects recorded | 359 (the page record returned was the destination) |
| No page returned | 7 (malformed links such as an email address or a LinkedIn address used as a www path) |
| Balance before | $37.794146 (2026-11-07T20:57:07Z) |
| Balance after | $37.501496 (2026-11-08T00:23:17Z) |
| Spend | $0.29265, of which $0.0003 was two calls charged with their responses lost |
| Spending cap | $10.00, not exceeded |

## Sequence, stops and member decisions

1. The free list build stopped once on a network error at links offset 394,000. Member answer: "Resume both (Recommended)". The build resumed, reusing the saved responses.
2. A script defect read the sitemap's `&apos;` literally, so a crawled page looked uncrawled. The list was rebuilt offline from saved responses with XML decoding: 974 became 973 URLs.
3. 20:57:12Z. Stop at URL 2: `/CHI` redirected to `/center-for-healthcare-innovation`. The plan says a redirect is a result, while its pilot check required the record's URL to equal the request. Member answer: "Count as results (Recommended)".
4. 21:08:23Z. Stop at URL 141: DataForSEO answered a malformed link with no page. Member answer: "Record as a result (Recommended)".
5. 22:22:05Z. Stop at URL 313: a Content Parsing Live call got no response but was charged $0.00015. Member answer: "Resume, retry once (Recommended)". After that, a lost response waited 60 seconds and was retried once, with one call's price allowed in reconciliation.
6. Each resumed pass ran its own 10-URL pilot, and each passed at exactly $0.0003 per URL. The Mac slept from 23:34Z to 00:14Z, and the in-flight call was lost and retried once.
7. 00:23:06Z. All URLs were fetched; the final reconciliation differs from the reported cost by the one allowed lost call.
