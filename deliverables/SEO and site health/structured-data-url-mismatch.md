# Structured data address mismatch: Stevens

Task: [[Projects/Active/Stevens online presence audit/_tasks/structured-data-url-mismatch|Structured data URL mismatch]]
Assignment: [[AI Team/Sessions/assignments/2026-11-09t051235z-stevens-structured-data-seo-01|2026-11-09t051235z-stevens-structured-data-seo-01]]
Follows: [[Projects/Active/Stevens online presence audit/deliverables/chosen-pages-capture-pack|the capture of chosen pages]], which found this. It adds to finding F9 of the [[Projects/Active/Stevens online presence audit/deliverables/seo-health-audit|SEO health audit]], which is not reopened. You asked on 2026-11-09 for this review from saved evidence only, with no external calls.

## Evidence used

Nothing was fetched and no paid or free call went out. All of this is work you have accepted, and the crawl was accepted on 2026-11-09 ([[Projects/Active/Stevens online presence audit/sources/2026-11-09 crawl output acceptance|crawl output acceptance]]). Every citation is [RAW] under GL-007, because it is read from a saved file. Conclusions drawn from it are marked [INFER].

| Evidence | Where | Date | Coverage | Limit |
| --- | --- | --- | --- | --- |
| Saved page source, Capture chosen pages | `deliverables/fetch/2026-11-08t235917z-stevens-capture-chosen-pages-website-01/` | 2026-11-09T00:02:40Z to 2026-11-09T00:03:03Z | www, 18 pages | Chosen for other purposes, not a random sample. Served HTML, so nothing added by JavaScript |
| Saved home page source, First site capture | `deliverables/fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/001-index.html` | 2026-11-07 | www, 1 page | The home page only |
| Saved error page source | `deliverables/fetch/2026-11-08t020000z-stevens-ai-search-website-01/001-llms.html`, and five copies in `deliverables/mcp-readiness/raw/discovery/` | 2026-11-08 | www, 1 page saved six times | An error response, with no canonical |
| www crawl page records | `deliverables/crawl/2026-11-07/www/` | 2026-11-07 | 5,763 HTML pages answering 200 | **The crawl stopped at its 6,000-page cap, so pages beyond it were not reached.** Records hold the canonical, not the structured data |
| www supplement records | `deliverables/crawl/2026-11-07/www-supplement/` | 2026-11-07 to 2026-11-08T00:23:06Z | 968 records: 343 answering 200 (277 distinct addresses, 267 of them on www), 624 not found, 1 refused | Same limit on structured data |
| Internal link records | `deliverables/crawl/2026-11-07/www-supplement/retrieval/` | 2026-11-07 | 600,908 links | Links only |
| online crawl records and one saved online page | `deliverables/crawl/2026-11-07/online/`; `deliverables/agent-readiness/raw/markdown/07-accept-markdown.body` | 2026-11-07 and 2026-11-08 | 120 HTML pages | Used only for the crawler's structured data check |
| Sitemap | `deliverables/fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/003-sitemap.xml` | 2026-11-07 | 5,711 addresses | One saved copy |
| Earlier findings | SEO health audit, findings F5 and F9 | 2026-11-08 | Whole site | Not reopened |
| Guidance | This vault's SEO Schema and SEO Technical notes | Last changed in this vault's Git history between 2026-09-18 and 2026-10-29. The notes carry no review date of their own | General | No vault note covers this exact property |

Locator: **S** is `deliverables/structured-data-url-mismatch-data/metrics.json`. `analyze.py` in the same folder computes it from the saved files with no network access. Rerun it from the vault root with `python3 -I "Projects/Active/Stevens online presence audit/deliverables/structured-data-url-mismatch-data/analyze.py"`. S lists the SHA-256 of what it read under `sources`.

## The short version

Stevens' pages carry hidden labels, called structured data, that describe the page to search engines and other software. One of those labels, the WebPage block, states the page's address. On most of the www pages that could be checked, it states the wrong one.

- **What it is.** On 15 of the 19 www pages with a canonical to compare, the WebPage address differs from the canonical, the address Stevens declares as the real one. 14 of them name an internal template address such as `/page-minisite-landing/visit-stevens`, and the home page names `/index`. [RAW] S `source_summary`.
- **How far it reaches.** It is confirmed on 15 pages. [INFER] It is predicted on 74 more, and the widest prediction is 1,665 pages, which includes those. Large groups of pages are no data, and they sit outside that figure. [RAW] S `reach`.
- **Likely cause.** [INFER] The web application appears to build the block from its internal route, while the canonical comes from the public address. Stevens' CMS and template code are no data, so this is not confirmed.
- **Does it need a fix?** Yes. Low severity is my judgment, and it is not urgent. How search engines weigh this against the canonical is no data, so nothing here says it does or does not affect search results.

## Every www page with saved source

The canonical is the address in the page's `rel=canonical` tag. The WebPage address is the `url` of the WebPage object in its JSON-LD. All paths are on `https://www.stevens.edu`. Where the two differ, the expected value is the canonical. [RAW] S `source_pages`, `error_page`.

| Page (canonical address) | WebPage structured data address | Match | Expected WebPage address |
| --- | --- | --- | --- |
| `/` | `/index` | No | `/` |
| `/academics/academics-at-stevens` | `/page-landing/academics-at-stevens` | No | `/academics/academics-at-stevens` |
| `/admission-aid/graduate-admissions` | `/page-minisite-landing/graduate-admissions-new` | No | `/admission-aid/graduate-admissions` |
| `/admission-aid/tuition-financial-aid` | `/page-minisite-landing/tuition-financial-aid` | No | `/admission-aid/tuition-financial-aid` |
| `/admission-aid/undergraduate-admissions` | `/page-minisite-landing/undergraduate-admissions` | No | `/admission-aid/undergraduate-admissions` |
| `/admission-aid/visit-stevens` | `/page-minisite-landing/visit-stevens` | No | `/admission-aid/visit-stevens` |
| `/admissions` | `/page-branding-landing/admissions` | No | `/admissions` |
| `/corporate-relations` | `/page-minisite-landing/corporate-relations` | No | `/corporate-relations` |
| `/discover-stevens/stevens-by-the-numbers` | `/page-landing/stevens-by-the-numbers` | No | `/discover-stevens/stevens-by-the-numbers` |
| `/info-for/why-stevens` | `/page-branding-landing/why-stevens` | No | `/info-for/why-stevens` |
| `/information-for-parents-and-families` | `/page-right-nav/information-for-parents-and-families` | No | `/information-for-parents-and-families` |
| `/research/partner-with-us` | `/page-branding-landing/partner-with-us` | No | `/research/partner-with-us` |
| `/research/research-centers-and-labs` | `/page-branding-landing/research-centers-and-labs` | No | `/research/research-centers-and-labs` |
| `/research/research-pillars` | `/page-right-nav/research-pillars` | No | `/research/research-pillars` |
| `/school-computing` | `/page-minisite-landing/school-of-computing` | No | `/school-computing` |
| `/news/stevens-research-enterprise-sets-new-records` | `/news/stevens-research-enterprise-sets-new-records` | Yes | no change |
| `/profile/hwang2` | `/profile/hwang2` | Yes | no change |
| `/program/computer-science-bachelor-degree` | `/program/computer-science-bachelor-degree` | Yes | no change |
| `/program/computer-science-masters` | `/program/computer-science-masters` | Yes | no change |
| None (the site's error page) | `/404` | Not applicable | Not applicable: an error page has no canonical to compare |

On all 19 pages with a canonical, the sharing address (`og:url`) equals the canonical, so only the WebPage block disagrees. [RAW] S `source_summary.og_url_matches_canonical_on`. The www computer science master's page was also saved by the agent readiness work and is counted once. [RAW] `deliverables/agent-readiness/raw/markdown/05-accept-markdown.body`.

## Earlier records, checked

- The task note's "14 of the 18 pages captured" is **confirmed**. [RAW] S `source_summary.capture_mismatched`, `capture_matched`.
- The home page's `/index` in finding F9 is **confirmed**: the canonical is `/` and the WebPage address is `/index`. [RAW] S `source_pages`. That address was in no crawl record, supplement record, sitemap entry or saved link. [RAW] S `home_page_index_address`.
- The task note says none of the 14 template addresses is in the sitemap or in the main crawl, and that all 14 canonicals answered 200. All **confirmed**. [RAW] S `known_template_summary`.
- Two of the 14 were requested by the www supplement, answered 200 and name the public address as their canonical. **Confirmed**, and each has one saved link pointing to it. [RAW] S `known_template_addresses`.
- The 485 live pages under template-named paths in finding F5 are **confirmed**. Of those, 461 are their own canonical, 20 name another address and 4 have none. [RAW] S `crawl.template_addresses`.

## How far it reaches

Every page in the www crawl is in exactly one row below. [RAW] S `group_reconciliation`.

| Path group | Pages | What is known |
| --- | --- | --- |
| Public addresses outside the groups below | 1,665 | Contains the 15 confirmed pages and the 74 predicted by an observed twin. The rest are predicted by address type only |
| News | 2,441 | 1 saved example matches. The rest are no data |
| Profile | 352 | 1 saved example matches. The rest are no data |
| Program | 215 | 2 saved examples match. The rest are no data |
| Events | 345 | No data: no source is saved |
| Indicator magazine | 231 | No data: no source is saved |
| Template addresses | 485 | No data: no source is saved. 461 are their own canonical, 20 name another address and 4 have none |
| Addresses with a query string | 29 | No data |
| **All crawled HTML pages answering 200** | **5,763** | |

Pages beyond the crawl's 6,000-page cap are no data. [RAW] S `group_reconciliation.crawl_cap_row`. online.stevens.edu and the admissions site are outside this review.

The three kinds of answer are kept apart on purpose. Only the first is measured.

**1. Confirmed from saved source: 15 pages.** They are the rows marked No above. They include the admissions, undergraduate admissions, graduate admissions, tuition and financial aid, and visit pages. [RAW] S `reach.confirmed`.

**2. Predicted: [INFER], not measured.**

- *74 more pages, by the observed-twin rule.* The saved records show 76 public addresses that have a template address answering 200 and naming them as canonical; 2 of those are confirmed pages. The rule says such a page has the mismatch. It could be tested on only those 2 pages. On both, the WebPage address is that template address, but no matching page has a twin to test the opposite case. Most confirmed pages have no observed twin, so this rule misses pages. [RAW] S `observed_twins`, `reach.observed_twin_rule_on_pages_with_source`.
- *1,665 pages in all, by the address-type rule.* This counts every page in the first row of the table, including the confirmed and observed-twin pages, so the figures must not be added together. The rule agrees with all 19 pages with a canonical to compare, but it was drawn from those same pages, so that is not an independent test. A path alone does not show which route a page uses, so the true figure may be well below this. It is also not a ceiling, because the no-data groups sit outside it. [RAW] S `reach.predicted_address_type_widest`, `reach.address_type_rule_on_pages_with_source`.

**3. No data.** Every row marked no data in the table, and the pages the crawl did not reach. Four matching pages cannot speak for the program, news and profile groups. [RAW] S `reach`.

## Why the crawl's structured data check shows nothing

DataForSEO's check flagged structured data on 0 of 5,763 main crawl pages, 0 of 968 supplement records and 0 of 120 online pages. Yet all 19 www pages with a canonical carry JSON-LD, and the saved online MSCS page has 4 JSON-LD blocks. [RAW] S `micromarkup_check`. The two disagree, as finding F9 recorded.

That JSON-LD is in the served HTML, so the crawl's not running JavaScript does not explain the gap. [RAW] S `source_pages`, which reads served HTML. [INFER] The check does not detect this site's JSON-LD, on either host, so it cannot size this problem and should not be read as showing there is none. How the provider's check works is no data. No crawl record can confirm a mismatch, because the records do not keep the structured data.

## Likely cause

What the saved files show:

- Each saved page embeds a block of site data, `__NEXT_DATA__`, naming the web application's internal route and a slug. Joining the two reproduces the WebPage address exactly on all 18 captured pages, both the 14 mismatches and the 4 matches. [RAW] S `route_data`, and `route_join` on each row of `source_pages`.
- The 14 mismatched captured pages use four routes: `/page-minisite-landing/[slug]`, `/page-branding-landing/[slug]`, `/page-landing/[slug]` and `/page-right-nav/[slug]`. The matching pages use `/program/[slug]`, `/news/[slug]` and `/profile/[slug]`. [RAW] S `route_data`.
- The slug is not always the end of the public address, for example `graduate-admissions-new` for `/admission-aid/graduate-admissions`. [RAW] S `route_data.capture_pages_where_slug_is_not_the_end_of_the_canonical`.
- On the home page the route is `/`, the page data's own slug is `home`, the page loads a code file named `index`, and the WebPage address is `/index`. On the error page the route is `/404` and the WebPage address is `/404`. [RAW] S `route_data.home_page`, `route_data.error_page`.

[INFER] The web application appears to build the WebPage address from its internal route, while the canonical and `og:url` come from the public address. Program, news and profile pages would match because their route has the same shape as their public address. The home page points the same way: a value taken from that slug would read `home`, not `/index`. So the likely place for a fix is the web application, not the content the pages are built from.

Stevens' CMS and template code are no data. Seeing that code, or asking the developer who maintains it, would confirm or rule this out.

## Does it need a fix?

**Yes. Low severity is my judgment, not a measurement, and it is not urgent.**

Reasons to fix it:

- The page states two different addresses for itself. This vault's SEO Technical method treats conflicting signals as findings: "Conflicting directives are findings with exact locators." [RAW] `Workspaces/AI Marketing Hub/Skills/seo/seo-technical/references/method.md`, JavaScript SEO evidence comparison, last changed 2026-10-29. [INFER] That line is written about raw and rendered pages; it is applied here by analogy.
- This vault's schema guidance says to assign "stable absolute `@id` values under the approved canonical identity". [RAW] `Workspaces/AI Marketing Hub/Skills/seo/seo-schema/references/corey-schema.md`, step 4, last changed 2026-09-18. [INFER] These pages use `url` and not `@id`, so this too applies by analogy.
- The confirmed pages include the main admissions, tuition and visit pages. [RAW] S `source_pages`.
- Finding F9 recorded the likely harm, at low confidence: markup naming the wrong address weakens how search engines and AI systems identify Stevens. [RAW] SEO health audit, F9.

Why I rate it low:

- The fault sits in one property. The canonical and `og:url` are right on all 19 pages. [RAW] S `source_summary`. That shows the fault is confined. It does not show the harm is small: how a search engine weighs the WebPage address against the canonical is **no data**, because no saved or vault source covers it.
- None of the 76 observed template twins is in the sitemap, though the sitemap does list 465 other template-named addresses, as finding F5 records. [RAW] S `sitemap`.
- No saved or vault source shows that this property changes ranking, rich results or how any AI system answers. That is **no data**, and no such outcome is promised from fixing it.

Effort is no data. [INFER] If the cause above is right, it may be one change to the web application.

## Proposed fix

Fill the WebPage `url` from the same value as the page's canonical, where the web application builds this block. The expected value for each confirmed page is in the last column of the table above.

Owner: the web team, the role the SEO health audit names as owner of its finding on public template names (F5). [RAW] SEO health audit, F5. The responsible person is no data.

**How to check it is fixed.** Save the source of the 15 confirmed pages and at least one events, Indicator and template-address page, then compare the WebPage `url` with the `rel=canonical` on each. They should be identical. How any particular validator treats this is no data. [INFER] A validator alone may not show it, because a wrong address can still be valid markup: this vault's SEO Schema Skill warns that "Valid syntax does not guarantee eligibility, display, indexing, ranking, or a rich result." [RAW] `Workspaces/AI Marketing Hub/Skills/seo/seo-schema/SKILL.md`, Boundaries, last changed 2026-10-11. Any change in how search engines treat these pages would need later crawl and index evidence. [RAW] `Workspaces/AI Marketing Hub/Skills/seo/seo-technical/references/method.md`, Indexability, which records Google's canonicalization guidance as read on 2026-10-21.

## A related exposure

This is separate from the structured data, and belongs with finding F5 on public template names. Template addresses with a different canonical can still be reached: 140 saved links point to 65 of them, 8 public pages link to their own template address, and 17 of the 293 links found on the site that redirected to a page answering 200 landed on one. [RAW] S `links`, `redirects`. [INFER] Each of those sends people and crawlers to an internal address instead of the public one.

## What would settle the rest

- **Stevens' CMS and template code, or the developer who maintains them,** would confirm the cause and the effort.
- **Saved source of a sample of events, Indicator, template-address and general pages** would turn the predicted reach into a measured one. Fetching those would be new public requests, so it needs your approval first.

## For the leadership report

This adds to the SEO health audit's finding on structured data, and does not reopen it. Basis for the passage: 15 of 19 pages and the pages named, [RAW] S `source_summary`, `source_pages`. "Probably affects more pages", [INFER] S `reach`. Correct main address tag, [RAW] S `source_summary.og_url_matches_canonical_on` and the table above. Effect on search results, no data. Low severity, [INFER] my judgment, above. Owner, [RAW] SEO health audit, F5.

> On 15 of the 19 Stevens web pages we could check, a hidden label that describes the page gives an internal address instead of the page's public one. Those 19 pages were chosen for other reasons, so they are not a random sample. The affected pages include the main admissions, tuition and visit pages, and the problem probably affects more pages. On those 19 pages the main address tag is correct, and we cannot say whether the wrong label affects search results. We rate this as a low-severity fix, as a matter of judgment. Stevens' web team would need to confirm the cause and the effort.
