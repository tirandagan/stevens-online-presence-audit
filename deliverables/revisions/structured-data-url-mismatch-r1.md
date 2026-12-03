# Structured data address mismatch: Stevens

Task: [[Projects/Active/Stevens online presence audit/_tasks/structured-data-url-mismatch|Structured data URL mismatch]]
Assignment: [[AI Team/Sessions/assignments/2026-11-09t051235z-stevens-structured-data-seo-01|2026-11-09t051235z-stevens-structured-data-seo-01]]
Follows: [[Projects/Active/Stevens online presence audit/deliverables/chosen-pages-capture-pack|the capture of chosen pages]], which found this. It adds to finding F9 of the [[Projects/Active/Stevens online presence audit/deliverables/seo-health-audit|SEO health audit]], which is not reopened. You asked on 2026-11-09 for this review from saved evidence only, with no external calls.

## The short version

Stevens' pages carry hidden labels, called structured data, that describe the page to search engines and other software. One of those labels, the WebPage block, states the page's address. On most of the www pages that could be checked, it states the wrong one.

- **What it is.** On 15 of the 19 www pages with saved source, the WebPage address differs from the page's canonical, the address Stevens declares as the real one. 14 of them name an internal template address such as `/page-minisite-landing/visit-stevens`, and the home page names `/index`. [RAW] S `source_summary`.
- **How far it reaches.** It is confirmed on 15 pages. [INFER] It is predicted on at least 74 more, and a wide upper estimate is 1,665 pages. Several large groups of pages are no data. [RAW] S `reach`.
- **Likely cause.** [INFER] The block is filled from the CMS's internal page path, while the canonical comes from the public address. Stevens' CMS and template code are no data, so this is not confirmed.
- **Does it need a fix?** Yes, at low severity, and it is not urgent. The wrong value sits in one property, and the canonical is right on all 19 pages. Whether it changes how Stevens appears in search results is no data.

## Evidence used

Nothing was fetched and no paid or free call went out. All of this is work you have accepted, and the crawl was accepted on 2026-11-09 ([[Projects/Active/Stevens online presence audit/sources/2026-11-09 crawl output acceptance|crawl output acceptance]]). Every citation is [RAW] under GL-007, because it is read from a saved file. Conclusions drawn from it are marked [INFER].

| Evidence | Where | Date | Coverage | Limit |
| --- | --- | --- | --- | --- |
| Saved page source, Capture chosen pages | `deliverables/fetch/2026-11-08t235917z-stevens-capture-chosen-pages-website-01/` | 2026-11-09T00:02:40Z to 2026-11-09T00:03:03Z | www, 18 pages | Chosen for other purposes, not a random sample. Served HTML, so nothing added by JavaScript |
| Saved home page source, First site capture | `deliverables/fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/001-index.html` | 2026-11-07 | www, 1 page | The home page only |
| Crawl page records | `deliverables/crawl/2026-11-07/www/` | 2026-11-07 | www, 5,763 HTML pages answering 200 | Records hold the canonical, not the structured data |
| www supplement records | `deliverables/crawl/2026-11-07/www-supplement/` | 2026-11-07 | www, 968 records | Same limit |
| Internal link records | `deliverables/crawl/2026-11-07/www-supplement/retrieval/` | 2026-11-07 | www, 600,908 links | Links only |
| Sitemap | `deliverables/fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/003-sitemap.xml` | 2026-11-07 | 5,711 addresses | One saved copy |
| Earlier findings | SEO health audit, findings F5 and F9 | 2026-11-08 | Whole site | Not reopened |
| Guidance | This vault's SEO Schema and SEO Technical notes | Named below | General | No vault note covers this exact property |

Locator: **S** is `deliverables/structured-data-url-mismatch-data/metrics.json`. `analyze.py` in the same folder computes it from the saved files with no network access. Rerun it from the vault root with `python3 -I "Projects/Active/Stevens online presence audit/deliverables/structured-data-url-mismatch-data/analyze.py"`. S lists the SHA-256 of what it read under `sources`.

## Every www page with saved source

The canonical is the address in the page's `rel=canonical` tag. The WebPage address is the `url` of the WebPage object in its JSON-LD. Where they differ, the expected value is the canonical. [RAW] S `source_pages`.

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

On all 19 pages the sharing address (`og:url`) equals the canonical, so only the WebPage block disagrees. [RAW] S `source_summary.og_url_matches_canonical_on`. The www computer science master's page was also saved by the agent readiness work; it is counted once.

## Earlier records, checked

- The task note's "14 of the 18 pages captured" is **confirmed**. [RAW] S `source_summary.capture_mismatched`, `capture_matched`.
- The home page's `/index` in finding F9 is **confirmed**: the canonical is `/` and the WebPage address is `/index`. [RAW] S `source_pages`. That address was in no crawl record, supplement record, sitemap entry or saved link. [RAW] S `home_page_index_address`.
- The task note says none of the 14 template addresses is in the sitemap or in the main crawl, and that all 14 canonicals answered 200. All **confirmed**. [RAW] S `known_template_summary`.
- Two of the 14 were requested by the www supplement, answered 200 and name the public address as their canonical. **Confirmed**, and each has one saved link pointing to it. [RAW] S `known_template_addresses`.
- The 485 live pages under template-named paths in finding F5 are **confirmed**. Of those, 461 are their own canonical, 20 name another address and 4 have none. [RAW] S `crawl.template_addresses`.

## How far it reaches

The three groups below are kept apart on purpose. Only the first is measured.

**1. Confirmed from saved source: 15 pages.** They are the rows marked No above. They include the admissions, undergraduate admissions, graduate admissions, tuition and financial aid, and visit pages. [RAW] S `reach.confirmed`.

**2. Predicted: [INFER], not measured.**

- *At least 74 more pages, by the observed-twin rule.* The saved records show 76 public addresses that have a template address answering 200 and naming them as canonical; 2 of those are confirmed pages. The rule says such a page has the mismatch. It was tested on those 2 pages only, and on both the WebPage address is that template address. Most confirmed pages have no observed twin, so this rule undercounts. [RAW] S `observed_twins`, `reach.observed_twin_rule_on_pages_with_source`.
- *An upper estimate of 1,665 pages, by the address-type rule.* This counts crawled pages at a public address outside the template addresses and outside the program, news, profile, events and indicator paths. It covers 74 of the 74 pages above. The rule agrees with all 19 pages with saved source, but it was drawn from those same pages, so that is not an independent test. A path alone does not show which template a page uses, so the true figure may be well below this. [RAW] S `reach.predicted_address_type_upper_estimate`, `reach.address_type_rule_on_pages_with_source`.

**3. No data.**

- Events (345 pages) and Indicator magazine (231 pages): no source is saved for either. [RAW] S `reach.no_data_path_groups`.
- The 461 template addresses that are their own canonical: no source is saved for any. [RAW] S `reach.no_data_template_addresses_that_are_their_own_canonical`.
- Program (215), news (2,441) and profile (352) pages: the 4 saved examples match, 2 program pages, 1 news story and 1 profile. No mismatch was seen, but four pages cannot speak for 3,008. [RAW] S `reach.no_mismatch_seen_on_samples`.
- online.stevens.edu and the admissions site are outside this review.

## Why the crawl's structured data check shows nothing

DataForSEO's check flagged structured data on 0 of 5,763 main crawl pages and 0 of 968 supplement records, yet all 19 pages with saved source carry JSON-LD. [RAW] S `micromarkup_check`. The two disagree, as finding F9 recorded. [INFER] The crawler's check does not detect this site's JSON-LD, so it cannot size this problem and should not be read as showing there is none. No crawl record can confirm a mismatch, because the records do not keep the structured data.

## Likely cause

What the saved files show:

- Each of the 14 template addresses starts with a template name: `/page-branding-landing/`, `/page-landing/`, `/page-minisite-landing/`, `/page-right-nav/`. [RAW] S `source_pages`.
- The ending of the template address is not always the ending of the public address, for example `/page-minisite-landing/graduate-admissions-new` for `/admission-aid/graduate-admissions`. [RAW] S `source_pages`.
- The pages that match are program, news and profile pages. [RAW] S `source_summary.matched_pages`.

[INFER] The WebPage block appears to be filled from each page's internal path in the CMS, while the canonical and `og:url` come from its public address. Program, news and profile pages would match because their internal and public paths are the same. The home page's `/index` would be the same fault. The repeated shape suggests one piece of template code rather than page-by-page errors.

Stevens' CMS and template code are no data. Seeing that code, or asking the developer who maintains it, would confirm or rule this out.

## Does it need a fix?

**Yes, at low severity. It is not urgent.**

Reasons to fix it:

- The page states two different addresses for itself. This vault's SEO Technical method treats conflicting signals as findings: "Conflicting directives are findings with exact locators." [RAW] `Workspaces/AI Marketing Hub/Skills/seo/seo-technical/references/method.md`, JavaScript SEO evidence comparison. [INFER] That line is written about raw and rendered pages; it is applied here by analogy.
- This vault's schema guidance says to assign "stable absolute `@id` values under the approved canonical identity". [RAW] `Workspaces/AI Marketing Hub/Skills/seo/seo-schema/references/corey-schema.md`, step 4. [INFER] These pages use `url` and not `@id`, so this too applies by analogy.
- The confirmed pages include the main admissions, tuition and visit pages. [RAW] S `source_pages`.
- Finding F9 recorded the likely harm, at low confidence: markup naming the wrong address weakens how search engines and AI systems identify Stevens. [RAW] SEO health audit, F9.

Reasons it is low severity:

- The canonical and `og:url` are right on all 19 pages. [RAW] S `source_summary`.
- None of the observed template addresses is in the sitemap. [RAW] S `sitemap.observed_twins_in_sitemap`.
- No saved or vault source shows that this property changes ranking, rich results or how any AI system answers. That is **no data**, and no such outcome is promised from fixing it.

Effort is no data. [INFER] If the cause above is right, it may be one template change.

## Proposed fix

Fill the WebPage `url` from the same value as the page's canonical, on every template, including the home page. The expected value for each confirmed page is in the last column of the table above.

Owner: no data. No input names who maintains the site's templates.

**How to check it is fixed.** Save the source of the 15 confirmed pages and at least one events, Indicator and template-address page, then compare the WebPage `url` with the `rel=canonical` on each. They should be identical. A schema validator alone will not show this, because a wrong address can still be valid markup. [RAW] `Workspaces/AI Marketing Hub/Skills/seo/seo-schema/SKILL.md`, Boundaries, on what valid syntax does not guarantee. Any change in how search engines treat these pages would need later crawl and index evidence. [RAW] `Workspaces/AI Marketing Hub/Skills/seo/seo-technical/references/method.md`, Indexability, which records Google's canonicalization guidance as read on 2026-10-21.

## A related exposure

This is separate from the structured data, and belongs with finding F5 on public template names. Template addresses with a different canonical can still be reached: 140 saved links point to 65 of them, 8 public pages link to their own template address, and 17 of the 293 old links that redirected landed on one. [RAW] S `links`, `redirects`. [INFER] Each of those sends people and crawlers to an internal address instead of the public one.

## For the leadership report

This adds to the SEO health audit's finding on structured data, and does not reopen it.

> On most Stevens web pages we could check, a hidden label that describes the page gives an internal address instead of the page's public one. We confirmed this on 15 of 19 pages, including the main admissions, tuition and visit pages, and it probably affects many more. The page's main address signal is correct on all of them, so this is a low-severity fix, and we cannot say that it affects search results. It is likely to be a single change to the site's templates, which Stevens' web team would need to confirm.

## What would settle the rest

- **Stevens' template code or its developer** would confirm the cause and the effort.
- **Saved source of a sample of events, Indicator, template-address and general pages** would turn the predicted reach into a measured one. Fetching those would be new public requests, so it needs your approval first.
