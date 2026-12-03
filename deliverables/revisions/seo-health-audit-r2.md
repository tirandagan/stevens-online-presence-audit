# SEO health audit: Stevens Institute of Technology

Assignment: [[AI Team/Sessions/assignments/2026-11-08t005800z-stevens-seo-health-audit-seo-01|2026-11-08t005800z-stevens-seo-health-audit-seo-01]]
Task: [[Projects/Active/Stevens online presence audit/_tasks/seo-health-audit|SEO health audit]]
Method: [[Workspaces/AI Marketing Hub/Skills/seo/seo-audit/SKILL|SEO Audit]]

## 1. Evidence inventory (frozen)

This audit fetched nothing. It reads files that DataForSEO fetched on 2026-11-07 and that were saved in this Project, so its citations are [RAW] under GL-007.

Every count comes from `deliverables/seo-audit-data/metrics.json`, which `deliverables/seo-audit-data/analyze.py` computes from those saved files without network access. Re-run it from the vault root with `python3 -I "Projects/Active/Stevens online presence audit/deliverables/seo-audit-data/analyze.py"`.

A locator such as `M hosts.www.descriptions.missing` names a JSON path in metrics.json. metrics.json also lists each source file the script read, with its SHA-256 (`M hosts.<host>.sources`).

| Key | Evidence | Where | Fetched by DataForSEO | Pages |
| --- | --- | --- | --- | --- |
| M | Computed metrics | `deliverables/seo-audit-data/metrics.json` | computed 2026-11-08 from the files below | not applicable |
| P | Pilot crawl of www.stevens.edu, task `11071334-2176-0216-0000-c44e3235cbb6` | `deliverables/crawl/2026-11-07/pilot-www/` | 2026-11-07 13:34Z | 10 (`M pilot.crawl_status.pages_crawled`) |
| W | Crawl of www.stevens.edu, task `11071345-2176-0216-0000-ea32135ab6c8`: summary, page records, duplicate titles and descriptions, redirect chains, non-indexable pages, broken links, page text | `deliverables/crawl/2026-11-07/www/` | 2026-11-07 13:45Z to 17:51Z | 6,000, at the cap |
| A | Crawl of undergradadmissions.stevens.edu from `/portal/campus-visit`, task `11071751-2176-0216-0000-fddeb64c64d2` | `deliverables/crawl/2026-11-07/admissions/` | 2026-11-07 17:51Z | 2 |
| O | Crawl of online.stevens.edu, task `11071752-2176-0216-0000-4c467c92d231` | `deliverables/crawl/2026-11-07/online/` | 2026-11-07 17:52Z | 122 |
| S | Supplement: Instant Pages records for the www URLs the crawl found but did not reach, and the www crawl's internal anchor links | `deliverables/crawl/2026-11-07/www-supplement/` | 2026-11-07 20:57Z to 2026-11-08 00:23Z | 973 URLs, 966 page records |
| I | Accepted initial capture pack: www home page, robots.txt and sitemap | `deliverables/initial-capture-pack.md` | captured 2026-11-07 | 1 page |
| AP | Accepted admissions capture pack | `deliverables/admissions-capture-pack.md` | captured 2026-11-07 | 0 pages; robots.txt and sitemap only |
| OP | Accepted online capture pack | `deliverables/online-capture-pack.md` | captured 2026-11-07 | 1 page |

The pilot (P) was a 10-page price check. Its pages are a subset of W, so no finding rests on P alone.

Run records: [[Projects/Active/Stevens online presence audit/deliverables/crawl/2026-11-07/run-summary|crawl run summary]] and [[Projects/Active/Stevens online presence audit/deliverables/crawl/2026-11-07/www-supplement/run-summary|supplement run summary]].

### Coverage limits

- **www page cap.** The www crawl stopped at its 6,000-page cap. [RAW] M `hosts.www.summary.crawl_stop_reason` = `limit_exceeded`.
- **What the supplement covered.** It fetched the www URLs that the 6,000 crawled pages link to but the crawl did not reach. [RAW] The www crawl's 600,908 internal anchor links were the source. After removing crawled pages, the list held 973 URLs. M `www_supplement.list_summary.internal_anchor_links` = 600908; M `www_supplement.list` = 973.
- **What the supplement left out.** [RAW] Removed from that list were 8,846 links with a query string, 49 file links such as PDFs, 86 links to other hosts and 2,023 duplicates. M `www_supplement.list_summary.removed`.
  - Pages behind those links are no data.
  - So are pages linked only from the 342 extra pages the supplement found, because the supplement did not follow links.
  - Its records were fetched without loading images and scripts, so they have no resource checks.
- **No JavaScript.** All crawls ran without JavaScript or browser rendering. Content added only by JavaScript is not observed.
- **Crawler timings are not user experience.** They were measured by DataForSEO's crawler, not by visitors' browsers.
- **Admissions coverage is two pages.** The admissions crawl found 2 pages from its one known start page.
- **Orphan and click-depth figures are estimates.** They depend on which pages the crawl reached.

## 2. Findings in priority order

Each finding is one root cause, de-duplicated across hosts. Every finding gives the same fields:
- **Scope:** pages and hosts affected.
- **Harm:** what goes wrong if nothing changes. This is [INFER].
- **Confidence:** how firmly the evidence supports the finding.
- **Effort and dependency:** a judgement for planning, not a measurement.
- **Owner, fix and verification.** Owners are roles at Stevens, because no names are known. Fixes are proposals; none has been made.

### F1. Hundreds of internal links on www lead to pages that do not exist (high)

**Evidence**
- [RAW] Of the 973 uncrawled www link targets, 966 returned a page record: 623 answered 404 and 1 answered 406. M `www_supplement.status_code` = `{"200": 342, "404": 623, "406": 1}`.
- [RAW] Compared without regard to capitals, they are 623 distinct dead addresses. The list held one case variant twice, `/WhiteFire` and `/whitefire`. M `www_supplement.links_to_404_targets.targets_404` = 623; M `www_supplement.list_case_duplicates` = 1.
- [RAW] The 6,000 crawled pages contain 1,480 internal links to those addresses, on 816 pages. 732 of those pages, carrying 1,383 of the links, are news articles under `/news/`. M `www_supplement.links_to_404_targets.internal_anchor_links_to_them` = 1480; M `www_supplement.links_to_404_targets.pages_linking_to_them` = 816; M `www_supplement.links_to_404_targets.linking_pages_under_news` = 732; M `www_supplement.links_to_404_targets.links_from_news_pages` = 1383.
- [RAW] 67 of the dead addresses redirect first and then fail. M `www_supplement.links_to_404_targets.targets_404_after_redirect` = 67.
  - 31 redirects only change the capitals, for example `/Martha-Connolly` to `/martha-connolly`. M `www_supplement.links_to_404_targets.after_redirect_case_only` = 31.
  - 36 send visitors to a different path that is itself dead, for example `/SummerResearchInstitute` to `/page-basic/msc-summer-research-institute`, and `/admissions/tuition-financial-aid` to `/page-landing/tuition-and-financial-aid`. M `www_supplement.links_to_404_targets.after_redirect_other_path` = 36; M `www_supplement.links_to_404_targets.after_redirect_other_path_examples`.
- [RAW] The main crawl found 74 pages answering 404, none of them in the sitemap. M `hosts.www.errors_4xx_5xx.count` = 74; M `hosts.www.errors_4xx_5xx.from_sitemap` = 0.
- [RAW] 25 link targets are email addresses written as paths, such as `https://www.stevens.edu/gradacademics@stevens.edu`. 7 more malformed links returned no page. M `www_supplement.email_like_paths` = 25; M `www_supplement.no_page`.

**Assessment**
- **Scope:** 816 of the crawled www pages, mostly news articles. Links on pages beyond the crawl are no data.
- **Harm:** [INFER] visitors following these links reach error pages, crawlers spend requests on dead addresses, and redirects that end on a dead page waste the redirect. How old the linking articles are is no data.
- **Confidence:** high. Every count was read from saved responses and recomputed by the independent reviewer.
- **Effort:** medium. Most fixes are redirects or link edits.
- **Dependency:** none.

**Action**
- **Owner:** web team with communications.
- **Fix:**
  1. Repair the 36 redirects that end on dead pages, and make capital-letter redirects land on live pages.
  2. Export the 623 dead targets and their linking pages from metrics.json. Add a redirect to each replacement page, or remove the link.
  3. Change the email links to `mailto:`.
- **Verify:** re-crawl the 816 linking pages. Links to 4xx targets should be 0.

### F2. Contact emails are dead links for crawlers that do not run JavaScript (medium)

**Evidence**
- [RAW] On www, 1,749 of the 1,859 broken-link records point to `https://www.stevens.edu/cdn-cgi/l/email-protection`, which answered 404. M `hosts.www.broken_links.top_targets`.
- [RAW] On online.stevens.edu, all 120 broken-link records point to the same kind of address. M `hosts.online.broken_links.top_targets`.
- [RAW] Both hosts are served through Cloudflare. M `hosts.www.summary.server` = `cloudflare`; M `hosts.online.summary.server` = `cloudflare`.

**Assessment**
- **Scope:** pages with contact emails on www and online.
- **Harm:** [INFER] the `/cdn-cgi/` path and the Cloudflare server point to Cloudflare's email obfuscation, which decodes addresses with JavaScript in a browser.
  - Crawlers and AI agents that do not run JavaScript see a dead link and no email address.
  - Google renders JavaScript, so this does not show what Google sees.
- **Confidence:** medium. The mechanism is inferred, not observed in a browser.
- **Effort:** low, as a configuration change.
- **Dependency:** a policy decision on spam versus machine-readable contacts. It also matters to the agent readiness task.

**Action**
- **Owner:** IT and the web team.
- **Fix:** decide per page type whether contact emails should be machine-readable, for example on department contact pages. Where they should be, turn off obfuscation for those pages.
- **Verify:** re-crawl those pages. No email-protection links should remain.

### F3. More than a fifth of www pages have no meta description, and profiles share bare job titles (medium)

**Evidence**
- [RAW] 1,307 of 5,763 www HTML pages answering 200 (22.7%) have no meta description. M `hosts.www.descriptions.missing` = 1307; M `hosts.www.html_200` = 5763.
- [RAW] 464 pages share 83 descriptions. The largest groups are "Assistant Professor" (75 pages), "Associate Professor" (50) and "Professor" (26). M `hosts.www.duplicate_description_groups.largest`.
- [RAW] online.stevens.edu has none missing. M `hosts.online.descriptions.missing` = 0.

**Assessment**
- **Scope:** 1,307 www pages without a description, plus 464 with a shared one.
- **Harm:** [INFER] search engines write their own snippets, so how Stevens is described in results is left to them.
- **Confidence:** high for the counts.
- **Effort:** low for profiles, which can be templated; medium for hand-written pages.
- **Dependency:** which pages matter most needs Search Console data, which is no data here.

**Action**
- **Owner:** web team (the profile template) and communications (key pages).
- **Fix:** generate profile descriptions from name, title, department and research area, then write descriptions for priority pages.
- **Verify:** re-crawl. Missing descriptions and duplicate groups should fall.

### F4. Titles are long, and many are shared (medium)

**Evidence**
- [RAW] The median www title is 80 characters, and 4,317 titles exceed 60 characters. M `hosts.www.titles.length.median` = 80; M `hosts.www.titles.over_60_chars` = 4317.
- [RAW] 146 title groups cover 356 pages. The largest is "School of Business at Stevens Institute of Technology | Stevens Institute of Technology" on 23 pages. M `hosts.www.duplicate_title_groups.groups` = 146; M `hosts.www.duplicate_title_groups.largest`.
- [RAW] The home page title is the institution's name alone. M `hosts.www.titles.bare_brand_name_examples` = `["https://www.stevens.edu/"]`. The capture pack's fetched line agrees. Locator: I `<title data-next-head="">Stevens Institute of Technology</title>`.

**Assessment**
- **Scope:** most www pages for length, and 356 pages for duplicates.
- **Harm:** [INFER] long titles are cut off in results, and the repeated " | Stevens Institute of Technology" suffix uses much of the visible length. Duplicate titles make pages harder to tell apart.
- **Confidence:** high for the counts. The cut-off point varies by search engine.
- **Effort:** low for the suffix and the home page; medium for the duplicates.
- **Dependency:** a communications decision on the title pattern.

**Action**
- **Owner:** web team and communications.
- **Fix:** shorten the suffix, give each School of Business page its own title, and write a descriptive home page title.
- **Verify:** re-crawl and check title lengths and duplicate groups.

### F5. Test pages, placeholder text and CMS template names are public (medium)

**Evidence**
- [RAW] 485 www pages answering 200 sit under template-named paths: `/page-basic/` (249), `/page-right-nav/` (147), `/page-chapter/` (32) and others. 465 sitemap URLs use these paths. M `hosts.www.page_template_paths.prefixes`; M `hosts.www.sitemap_coverage.page_template_prefix_in_sitemap` = 465.
- [RAW] 5 pages contain placeholder text, including `https://www.stevens.edu/alumni-news`, `https://www.stevens.edu/test-page` and `https://www.stevens.edu/page-basic/qa-test-page`. M `hosts.www.lorem_ipsum_pages.examples`.
- [RAW] Form test pages without a canonical are public, such as `https://www.stevens.edu/page-webform/test-1`. M `hosts.www.canonical.missing_examples`.

**Assessment**
- **Scope:** 485 template-path pages, 5 placeholder pages and at least 3 form test pages.
- **Harm:** [INFER] template paths say nothing about the page's subject, and test pages look unfinished.
- **Confidence:** high.
- **Effort:** low for test pages and placeholders; high for moving template paths, which needs redirects.
- **Dependency:** moving template paths depends on F1's redirect process.

**Action**
- **Owner:** web team.
- **Fix:** remove or block test pages, replace the placeholder text on `/alumni-news`, and plan subject paths with redirects.
- **Verify:** re-crawl. Lorem ipsum should be 0 and no test path should answer 200.

### F6. The www sitemap dates every page within two minutes (medium)

**Evidence**
- [RAW] All 5,711 www sitemap `lastmod` values fall between 2026-11-06T22:48:58.718Z and 2026-11-06T22:50:37.288Z, on one date. M `hosts.www.sitemap.lastmod_min`; M `hosts.www.sitemap.lastmod_max`; M `hosts.www.sitemap.lastmod_distinct_dates` = 1.
- [RAW] The online sitemap's 107 dates span 64 different days, from 2021-06-03 to 2026-11-05. M `hosts.online.sitemap.lastmod_distinct_dates` = 64.

**Assessment**
- **Scope:** the whole www sitemap.
- **Harm:** [INFER] the www dates record when the sitemap was generated, not when pages changed, so search engines get no freshness signal. The online site shows the dates can be real.
- **Confidence:** high for the dates. The effect on crawling is inferred.
- **Effort:** low to medium, a CMS setting.
- **Dependency:** none.

**Action**
- **Owner:** web team.
- **Fix:** emit each page's real last-modified date.
- **Verify:** fetch the sitemap again. Its dates should vary.

### F7. Many www pages are not linked from the rest of the site (medium, lower confidence)

**Evidence**
- [RAW] DataForSEO marks 1,884 www pages as orphans: in the sitemap but not linked from any crawled page. M `hosts.www.orphan_pages.count` = 1884.
- [RAW] Some pages sit 10 to 13 clicks deep. M `hosts.www.click_depth`.
- [RAW] online.stevens.edu has 18 orphans, mostly blog posts. M `hosts.online.orphan_pages.examples`.

**Assessment**
- **Scope:** up to 1,884 www pages.
- **Harm:** [INFER] pages reachable only through the sitemap get little internal linking, and visitors cannot browse to them.
- **Confidence:** low to medium. Pages linked only from beyond the 6,000-page cap would be wrongly counted, so 1,884 is an upper bound.
- **Effort:** medium.
- **Dependency:** a full crawl without a cap would settle the count, and that needs a separate decision.

**Action**
- **Owner:** web team with content owners.
- **Fix:** link orphaned pages from section hubs, or retire them.
- **Verify:** recount after a crawl without a cap.

### F8. HTTPS pages link to http addresses, and a few redirects chain (low to medium)

**Evidence**
- [RAW] 891 www pages link from https to http addresses. M `hosts.www.https_to_http_links_pages` = 891.
- [RAW] 163 crawled www addresses redirect, and 8 of them leave the host. M `hosts.www.redirect_pages.count` = 163; M `hosts.www.redirect_pages.to_other_host` = 8.
- [RAW] There are 9 redirect chains and no loops. M `hosts.www.redirect_chains.count` = 9; M `hosts.www.summary.page_metrics.redirect_loop` = 0. The hops are in M `hosts.www.redirect_chains.examples`.
- [RAW] The admissions host's root redirects to a plain-http address, covered in F10. Locator: AP `| https://undergradadmissions.stevens.edu/ | 302 | http://www.stevens.edu/sit/ |`.

**Assessment**
- **Scope:** 891 pages with http links, and 9 chains.
- **Harm:** [INFER] each http link costs an extra redirect.
- **Confidence:** high.
- **Effort:** low, as a find-and-replace in content.
- **Dependency:** none.

**Action**
- **Owner:** web team.
- **Fix:** rewrite internal http links to https, and point chained redirects straight at their final address.
- **Verify:** re-crawl. Pages with https-to-http links should be 0.

### F9. Structured data: the crawler and the capture disagree (low, needs checking)

**Evidence**
- [RAW] DataForSEO's micromarkup check found structured data on no page, on www or online. M `hosts.www.structured_data.has_micromarkup` = 0; M `hosts.online.structured_data.has_micromarkup` = 0.
- [RAW] The accepted capture of the www home page recorded WebPage structured data naming `/index` instead of the root. Locator: I `"@type":"WebPage","url":"https://www.stevens.edu/index"`.
- The capture pack also inferred that the markup carries no `sameAs` links to official profiles. That is its own [INFER]. Locator: I `does not link Stevens to its official profiles elsewhere`.

**Assessment**
- **Scope:** all pages, unknown.
- **Harm:** [INFER] markup that names the wrong address, or no entity links, weakens how search engines and AI systems identify Stevens.
- **Confidence:** low. The two sources disagree, so site-wide coverage is no data.
- **Effort:** low for the home page.
- **Dependency:** a separate schema check.

**Action**
- **Owner:** a structured-data review using the SEO Schema Skill, in a separate task.
- **Fix:** inventory a sample of page types, and correct the home page markup to name the root.
- **Verify:** check the corrected home page markup and the sample.

### F10. The admissions site is thin and hard to reach (medium, high relevance to prospective undergraduates)

**Evidence**
- [RAW] The crawl found 2 pages. The campus-visit page has no meta description, no H1 and no canonical, and it links to a malformed address that answers 404: `https://undergradadmissions.stevens.edu/portal/stevens.edu/undergrad`. M `hosts.admissions.descriptions.missing` = 1; M `hosts.admissions.h1.missing` = 1; M `hosts.admissions.canonical.missing` = 1; M `hosts.admissions.errors_4xx_5xx.examples`.
- [RAW] The root redirects to an http address on www, and no sitemap was found at the standard address. Locator: AP `| https://undergradadmissions.stevens.edu/ | 302 | http://www.stevens.edu/sit/ |` and AP `No sitemap exists at the standard address`.
- [RAW] The host's robots.txt blocks GPTBot and gsa-crawler and allows every other crawler. M `hosts.admissions.robots.groups`.
- [RAW] DataForSEO's own score for the host is 40.55, against 93.21 for www. That is the provider's metric, not this audit's score. M `hosts.admissions.summary.page_metrics.onpage_score`.

**Assessment**
- **Scope:** the visit-booking host.
- **Harm:** [INFER] the visit-booking step for prospective undergraduates offers almost nothing a search engine can read.
- **Confidence:** high for what was crawled. Other pages on the host are no data.
- **Effort:** low.
- **Dependency:** whoever runs the portal software. Its vendor is no data.

**Action**
- **Owner:** admissions operations with the web team.
- **Fix:** fix the malformed link, add a title, description and H1 to the visit page, and redirect the root over https.
- **Verify:** re-fetch the visit page and the root.

### F11. Indexing signals to confirm (low, needs checking)

**Evidence**
- [RAW] DataForSEO lists 101 www pages as non-indexable: 100 with the reason "attribute" and 1 with "meta_tag". M `hosts.www.non_indexable.reasons`. The saved responses do not define "attribute", so its effect is no data.
- [RAW] The "meta_tag" page, `https://www.stevens.edu/school-business/unlock-ai-expertise-for-your-organization-tailored-programs-to-drive`, is also the one sitemap URL on the supplement list. M `hosts.www.non_indexable.examples`; M `www_supplement.list_summary.from_sitemap` = 1.
- [RAW] online.stevens.edu has 1 page excluded by an HTTP header, `/program-recommender/`. M `hosts.online.non_indexable.examples`.

**Assessment**
- **Scope:** 101 www pages and 1 online page.
- **Harm:** [INFER] a page that asks not to be indexed should not be in the sitemap. One of the two signals is wrong.
- **Confidence:** low for the 100 "attribute" cases; high for the one meta-tag case.
- **Effort:** low.
- **Dependency:** Search Console's indexing report, which is no data here.

**Action**
- **Owner:** web team.
- **Fix:** check the 101 pages in Search Console, and resolve the noindex-versus-sitemap conflict.
- **Verify:** check the Search Console indexing report and the sitemap.

### F12. Page weight, crawler measurements only (low, informational)

**Evidence**
- [RAW] Median HTML size is 158,892 bytes on www, 52,124.5 on online and 41,211 on the admissions page. M `hosts.<host>.html_size_bytes`.
- [RAW] The largest www page is `https://www.stevens.edu/academics/program-finder`, at 14,101,893 bytes. M `hosts.www.largest_html_page`; M `hosts.www.html_size_bytes.max`.
- [RAW] Render-blocking resources are on 5,711 www pages and 108 online pages. M `hosts.www.render_blocking_pages`; M `hosts.online.render_blocking_pages`.

**Assessment**
- **Scope:** sitewide.
- **Harm:** [INFER] these are crawler measurements, not what visitors experience. A 14 MB program finder is likely slow on phones, but field Core Web Vitals are no data here.
- **Confidence:** low for user impact.
- **Effort:** unknown until measured.
- **Dependency:** the PageSpeed Insights runs in the agent readiness task.

**Action**
- **Owner:** web team, after those runs.
- **Fix:** decide after the PageSpeed Insights results.
- **Verify:** compare with those results.

### What is working

- [RAW] Every www sitemap URL the crawl reached answered 200: 5,710 of 5,711. Every online sitemap URL answered 200: 107 of 107. M `hosts.www.sitemap.status_of_crawled_sitemap_urls`; M `hosts.online.sitemap.status_of_crawled_sitemap_urls`.
- [RAW] No 5xx errors on any host. M `hosts.<host>.status_code`.
- [RAW] www serves HTTPS with HTTP/2 and redirects http to https. M `hosts.www.summary.domain_info_checks`.
- [RAW] No www page lacks a title, and 5,703 have a self-referencing canonical. M `hosts.www.titles.missing` = 0; M `hosts.www.canonical.self` = 5703.
- [RAW] online.stevens.edu is in good order:
  - every page has a description and an H1;
  - its sitemap dates are real;
  - its 12 non-self canonicals are application-form variants pointing to one form.

  M `hosts.online.descriptions.missing` = 0; M `hosts.online.h1.missing` = 0; M `hosts.online.canonical.other_url_examples`.

## 3. Per-host coverage

All values are [RAW] from M. The path column gives the key under `hosts.<host>.`.

| Topic | www.stevens.edu | undergradadmissions | online.stevens.edu | Path |
| --- | --- | --- | --- | --- |
| Pages crawled | 6,000 (cap) | 2 | 122 | `summary.crawl_status.pages_crawled` |
| HTML answering 200 | 5,763 | 1 | 120 | `html_200` |
| HTTP status | 200: 5,763; 404: 74; 301/307/308: 163 | 200: 1; 404: 1 | 200: 120; 404: 1; 308: 1 | `status_code` |
| Redirect chains / loops | 9 / 0 | 0 / 0 | 0 / 0 | `redirect_chains.count`, `summary.page_metrics.redirect_loop` |
| Broken-link records / broken resources | 1,859 / 27 | 1 / 1 | 120 / 0 | `broken_links.records`, `summary.page_metrics.broken_resources` |
| Canonical missing / other URL | 8 / 52 | 1 / 0 | 0 / 12 | `canonical.missing`, `canonical.other_url` |
| Non-indexable (provider) | 101 | 0 | 1 | `non_indexable.count` |
| robots.txt | one group for all crawlers, allows all | blocks GPTBot and gsa-crawler; allows all others | one group for all crawlers, allows all | `robots.groups` |
| Sitemap URLs / crawled answering 200 | 5,711 / 5,710 | none at the standard address (AP) | 107 / 107 | `sitemap` |
| Sitemap lastmod distinct dates | 1 | not applicable | 64 | `sitemap.lastmod_distinct_dates` |
| Missing title / median title length | 0 / 80 | 0 / 16 | 0 / 59.5 | `titles` |
| Missing description | 1,307 | 1 | 0 | `descriptions.missing` |
| Missing H1 / multiple H1 | 206 / 546 | 1 / 0 | 0 / 0 | `h1` |
| Duplicate title groups (pages) | 146 (356) | 0 | 1 (2) | `duplicate_title_groups` |
| Duplicate description groups (pages) | 83 (464) | 0 | 1 (2) | `duplicate_description_groups` |
| Duplicate content (provider) | 2,213 | 0 | 0 | `duplicate_content_flag` |
| Orphans (provider) | 1,884 | 0 | 18 | `orphan_pages.count` |
| Pages with https-to-http links | 891 | 0 | 1 | `https_to_http_links_pages` |
| Median HTML bytes | 158,892 | 41,211 | 52,124.5 | `html_size_bytes.median` |
| Crawler DOM-complete median, ms | 230 | 599 | 819 | `dom_complete_ms_crawler.median` |
| Provider on-page score | 93.21 | 40.55 | 93.41 | `summary.page_metrics.onpage_score` |

This audit gives no health score of its own, because no published rubric and denominator were selected. The provider on-page score is DataForSEO's metric.

The www pages missing an H1 are all Indicator magazine pages. M `hosts.www.h1.missing_examples`.

## 4. Not covered here: no data and handoffs

- **No data:**
  - field Core Web Vitals;
  - pages rendered with JavaScript;
  - Search Console data;
  - analytics;
  - backlinks;
  - rankings;
  - traffic by page.

  None was supplied, so no finding rests on them.
- **To the brand-and-messaging task:** content quality. [RAW] DataForSEO flags 2,213 www pages as duplicate content and 5,559 as having a low text-to-code ratio. These are provider checks, not quality judgements. M `hosts.www.duplicate_content_flag`; M `hosts.www.low_content_rate_pages`.
- **To the ai-search-visibility and agent-readiness tasks:**
  - the admissions host's GPTBot block (M `hosts.admissions.robots.groups`);
  - the email obfuscation in F2;
  - the `sameAs` question in F9.
- **To a schema task:** the structured-data contradiction in F9.

## 5. For the leadership report

The crawl read 6,000 www.stevens.edu pages, then every further www page those pages link to. It left out links with "?" in them and files such as PDFs. It also read the online-programs site and the undergraduate visit page.

At its core the main site is technically sound:
- every sitemap page the crawl reached loads;
- there are no server errors;
- every page has a title.

The problems are maintenance and editorial ones:

1. **Broken links.** 1,480 internal links on 816 pages lead to 623 addresses that no longer exist. Almost all of these links are in news articles. 36 redirects send visitors to pages that are themselves gone.
2. **How Stevens appears in search results.** More than a fifth of pages have no search description. Faculty profiles share descriptions such as "Assistant Professor". Many titles are too long to show in full, and the home page title is just the name.
3. **Housekeeping.**
   - Test pages and placeholder text are public, including on the alumni news page.
   - 485 pages carry internal template names in their addresses.
   - About 900 pages still link to insecure http addresses.
   - Contact emails are hidden in a way that crawlers and agents which don't run JavaScript cannot read.
4. **The undergraduate visit site.** It is almost invisible to search engines: its one readable page has no description or heading, and it has a broken link.

These findings describe the sites as crawled on 7 November 2026. They do not predict rankings, traffic or enrolment. Each fix can be checked with a repeat crawl.
