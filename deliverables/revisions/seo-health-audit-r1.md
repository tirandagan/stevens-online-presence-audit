# SEO health audit: Stevens Institute of Technology

Assignment: [[AI Team/Sessions/assignments/2026-11-08t005800z-stevens-seo-health-audit-seo-01|2026-11-08t005800z-stevens-seo-health-audit-seo-01]]
Task: [[Projects/Active/Stevens online presence audit/_tasks/seo-health-audit|SEO health audit]]
Method: [[Workspaces/AI Marketing Hub/Skills/seo/seo-audit/SKILL|SEO Audit]]

## 1. Evidence inventory (frozen)

Every count below comes from `deliverables/seo-audit-data/metrics.json`, which `deliverables/seo-audit-data/analyze.py` computes from saved files only, without network access. Re-run it from the vault root with `python3 -I "Projects/Active/Stevens online presence audit/deliverables/seo-audit-data/analyze.py"`. A locator `M hosts.www.descriptions.missing` names the JSON path in metrics.json. metrics.json also lists every source file the script read for each host, with its SHA-256 (`M hosts.<host>.sources`).

| Key | Evidence | Where | Date | Label |
| --- | --- | --- | --- | --- |
| M | Computed metrics | `deliverables/seo-audit-data/metrics.json` | computed 2026-11-08 | [FETCH] for values DataForSEO returned; the arithmetic is reproducible |
| W | DataForSEO On-Page crawl of www.stevens.edu, task `11071345-2176-0216-0000-ea32135ab6c8`: summary, 6,000 page records, duplicate titles and descriptions, redirect chains, non-indexable pages, broken links, page text | `deliverables/crawl/2026-11-07/www/` | crawled 2026-11-07 13:45Z to 17:51Z | [FETCH] |
| A | Crawl of undergradadmissions.stevens.edu from `/portal/campus-visit`, task `11071751-2176-0216-0000-fddeb64c64d2` | `deliverables/crawl/2026-11-07/admissions/` | 2026-11-07 | [FETCH] |
| O | Crawl of online.stevens.edu, task `11071752-2176-0216-0000-4c467c92d231` | `deliverables/crawl/2026-11-07/online/` | 2026-11-07 | [FETCH] |
| S | Supplement: Instant Pages and Content Parsing Live records for 973 www URLs the crawl found but did not reach, plus the crawl's 600,908 internal anchor links | `deliverables/crawl/2026-11-07/www-supplement/` | 2026-11-07 20:57Z to 2026-11-08 00:23Z | [FETCH] |
| I | Accepted initial capture pack (www home page, robots.txt, sitemap) | `deliverables/initial-capture-pack.md` | captured 2026-11-07 | [RAW] |
| AP | Accepted admissions capture pack | `deliverables/admissions-capture-pack.md` | captured 2026-11-07 | [RAW] |
| OP | Accepted online capture pack | `deliverables/online-capture-pack.md` | captured 2026-11-07 | [RAW] |

Run records: [[Projects/Active/Stevens online presence audit/deliverables/crawl/2026-11-07/run-summary|crawl run summary]] and [[Projects/Active/Stevens online presence audit/deliverables/crawl/2026-11-07/www-supplement/run-summary|supplement run summary]].

### Coverage limits

- **www page cap.** The www crawl stopped at its 6,000-page cap. [FETCH] M `hosts.www.summary.crawl_stop_reason` = `limit_exceeded`; M `hosts.www.summary.crawl_status.pages_crawled` = 6000.
- **The supplement covers what the cap missed, with two limits.** It fetched the 973 www URLs the crawl had found but not reached, using the crawler's free saved links. [FETCH] M `www_supplement.list` = 973.
  - Its records were fetched without loading images and scripts, so they have no resource checks.
  - Link URLs with a query string (8,846) and file links such as PDFs (49) were left out on purpose. Those pages are no data.
- **No JavaScript.** All three crawls ran without JavaScript or browser rendering. Content added only by JavaScript is not observed.
- **Crawler timings are not user experience.** Page timings in this report were measured by DataForSEO's crawler. They are not what visitors experience.
- **Admissions coverage is two pages.** The admissions crawl started from its one known page and found only 2 pages in total. [FETCH] M `hosts.admissions.summary.crawl_status.pages_crawled` = 2.
- **Orphan and click-depth figures are crawler estimates.** They depend on which pages the crawl reached. Pages linked only from beyond the 6,000-page cap may be reported as orphans.

## 2. Findings in priority order

Each finding is one root cause, de-duplicated across hosts. Priority weighs supported harm, scope, confidence, effort and dependencies. Every owner named below is a role at Stevens; no Stevens owner names are known. No fix has been made. The recommended fixes are proposals.

### F1. Hundreds of internal links on www lead to pages that do not exist (high)

**Evidence**
- [FETCH] Of the 973 uncrawled www link targets, 966 returned a page record. 623 of them answered 404, and 1 answered 406. M `www_supplement.status_code` = `{"200": 342, "404": 623, "406": 1}`.
- [FETCH] Pages the crawl reached contain 1,480 internal links to those 624 dead addresses, spread over 816 pages. M `www_supplement.links_to_404_targets.internal_anchor_links_to_them` = 1480; M `www_supplement.links_to_404_targets.pages_linking_to_them` = 816.
- [FETCH] The pages carrying the most of these links are mostly news articles. M `www_supplement.links_to_404_targets.top_linking_pages`, for example `https://www.stevens.edu/news/8-reasons-newark-and-new-jersey-are-perfect-amazon-hq2` with 17.
- [FETCH] 67 of the dead addresses are reached through a redirect that changes the address's capitals and then fails. One example: `/Martha-Connolly` goes to `/martha-connolly`, which answers 404. M `www_supplement.links_to_404_targets.targets_404_after_redirect` = 67; M `www_supplement.returned_other_url_examples`.
- [FETCH] The crawl itself found 74 pages answering 404. None of them is in the sitemap. M `hosts.www.errors_4xx_5xx.count` = 74; M `hosts.www.errors_4xx_5xx.from_sitemap` = 0.
- [FETCH] 25 link targets are email addresses written as page paths, such as `https://www.stevens.edu/gradacademics@stevens.edu`. Seven more malformed links, such as a LinkedIn address used as a path, returned no page at all. M `www_supplement.email_like_paths` = 25; M `www_supplement.no_page`.

**Assessment**
- [INFER] Visitors following these links reach error pages, and crawlers spend requests on dead addresses. The pattern points to links inside older news and profile content that were never updated when pages moved.

**Action**
- **Owner:** web team with communications.
- **Fix:**
  1. Export the 624 dead targets and their linking pages from metrics.json.
  2. For each, add a redirect to the page that replaced it, or remove the link.
  3. Fix the email links to use `mailto:`.
- **Verify:** re-crawl the linking pages. The count of links to 4xx targets should be 0.

### F2. Faculty and staff email links are dead for crawlers and for visitors without JavaScript (medium)

**Evidence**
- [FETCH] On www, 1,749 of the 1,859 broken-link records point to `https://www.stevens.edu/cdn-cgi/l/email-protection`, which answered 404. M `hosts.www.broken_links.top_targets`.
- [FETCH] On online.stevens.edu, all 120 broken-link records point to the same kind of address. M `hosts.online.broken_links.top_targets` = `[["https://online.stevens.edu/cdn-cgi/l/email-protection", 120]]`.

**Assessment**
- [INFER] This is Cloudflare's email-address obfuscation: it hides addresses from scrapers and decodes them with JavaScript in a browser. A crawler without JavaScript sees a dead link. Search engines and AI agents that read pages without running scripts cannot see contact emails.
- This is a policy trade-off, not a simple error, and it matters for the agent readiness task.

**Action**
- **Owner:** web team and IT.
- **Fix:** decide per page type whether contact emails should be machine-readable, for example on department contact pages. Where they should be, turn off email obfuscation for those pages.
- **Verify:** re-crawl the pages and confirm the email-protection links are gone.

### F3. A quarter of www pages have no meta description, and profile pages share bare job titles (medium)

**Evidence**
- [FETCH] 1,307 of 5,763 www HTML pages answering 200 have no meta description. M `hosts.www.descriptions.missing` = 1307; M `hosts.www.html_200` = 5763.
- [FETCH] 464 pages share 83 descriptions. The largest groups are bare job titles: "Assistant Professor" on 75 pages, "Associate Professor" on 50, "Professor" on 26. M `hosts.www.duplicate_description_groups.largest`.
- [FETCH] online.stevens.edu has no page missing a description. M `hosts.online.descriptions.missing` = 0.

**Assessment**
- [INFER] Search engines then write their own snippet from page text, so how Stevens is described in results is left to the engine.

**Action**
- **Owner:** web team (profile template) and communications (key pages).
- **Fix:** generate profile descriptions from name, title, department and research area. Write descriptions for the highest-traffic pages without one. Which pages get the most traffic is no data: Search Console data was not supplied.
- **Verify:** re-crawl. Missing descriptions and duplicate description groups should fall.

### F4. Titles are long, and many are shared (medium)

**Evidence**
- [FETCH] The median www title is 80 characters, and 4,317 titles are over 60 characters. M `hosts.www.titles.length.median` = 80; M `hosts.www.titles.over_60_chars` = 4317.
- [FETCH] 146 title groups are shared by 356 pages. The largest is "School of Business at Stevens Institute of Technology | Stevens Institute of Technology" on 23 pages. M `hosts.www.duplicate_title_groups.groups` = 146; M `hosts.www.duplicate_title_groups.largest`.
- [FETCH] The home page title is the institution's name alone. M `hosts.www.titles.bare_brand_name_examples` = `["https://www.stevens.edu/"]`. [RAW] The accepted capture pack records the same. Locator: I `The document title is the institution's name only.`

**Assessment**
- [INFER] Long titles are cut off in results, and the repeated " | Stevens Institute of Technology" suffix takes much of the visible length. Duplicate titles make it harder for search engines to tell pages apart.

**Action**
- **Owner:** web team and communications.
- **Fix:**
  1. Shorten the suffix, for example to "| Stevens".
  2. Give each School of Business page its own title.
  3. Write a home page title that says what Stevens is.
- **Verify:** re-crawl and check title lengths and duplicate groups.

### F5. Test pages, placeholder text and CMS template names are public (medium)

**Evidence**
- [FETCH] 485 crawled www pages answering 200 live under template-named paths: `/page-basic/` (249), `/page-right-nav/` (147), `/page-chapter/` (32) and others. 465 of these paths are in the sitemap. M `hosts.www.page_template_paths.prefixes`; M `hosts.www.sitemap_coverage.page_template_prefix_in_sitemap` = 465.
- [FETCH] 5 pages contain placeholder ("lorem ipsum") text, including `https://www.stevens.edu/alumni-news`, `https://www.stevens.edu/test-page` and `https://www.stevens.edu/page-basic/qa-test-page`. M `hosts.www.lorem_ipsum_pages.examples`.
- [FETCH] Form test pages without a canonical are also public, such as `https://www.stevens.edu/page-webform/test-1` and `https://www.stevens.edu/page-webform/grad-marketing-test-form`. M `hosts.www.canonical.missing_examples`.

**Assessment**
- [INFER] Template paths say nothing about the page's subject, and test pages look unfinished to visitors and search engines.

**Action**
- **Owner:** web team.
- **Fix:**
  1. Remove or block the test pages.
  2. Replace the placeholder text on `/alumni-news`.
  3. Plan moving template-path pages to subject paths, each with a redirect.
- **Verify:** re-crawl. The lorem ipsum count should be 0, no test path should answer 200, and the template-path count should fall.

### F6. The sitemap lists every page as changed in the same two minutes (medium)

**Evidence**
- [RAW] All 5,711 sitemap `lastmod` values fall in a two-minute window on 2026-11-06. Locator: I `value falls between 2026-11-06T22:48:58.718Z and 2026-11-06T22:50:37.288Z`
- [FETCH] Every sitemap URL the crawl reached answered 200: 5,710 of 5,711. M `hosts.www.sitemap_coverage.status_of_crawled_sitemap_urls` = `{"200": 5710}`.

**Assessment**
- [INFER] The sitemap is clean on status, but its dates record when it was generated, not when pages changed. Search engines get no signal about which pages are new.

**Action**
- **Owner:** web team.
- **Fix:** emit each page's real last-modified date.
- **Verify:** fetch the sitemap again. The lastmod dates should vary.

### F7. Many pages are not linked from the rest of the site (medium, lower confidence)

**Evidence**
- [FETCH] DataForSEO marks 1,884 www pages as orphans: listed in the sitemap but not linked from any crawled page. M `hosts.www.orphan_pages.count` = 1884.
- [FETCH] Some pages sit 10 to 13 clicks deep. M `hosts.www.click_depth`.
- [FETCH] On online.stevens.edu, 18 orphans are mostly blog posts. M `hosts.online.orphan_pages.examples`.

**Assessment**
- [INFER] The cap means some of these may be linked from pages the crawl did not reach, so 1,884 is an upper bound.
- Pages reachable only through the sitemap get little internal authority, and visitors browsing the site cannot find them.

**Action**
- **Owner:** web team with content owners.
- **Fix:** link orphaned pages from their section hubs, or retire them.
- **Verify:** a full crawl without a cap would settle the true count. That needs a new decision.

### F8. Secure pages link to insecure addresses (low to medium)

**Evidence**
- [FETCH] 891 www pages contain links from https to http addresses. M `hosts.www.https_to_http_links_pages` = 891.
- [FETCH] 163 crawled addresses redirect; 8 of them leave the host. M `hosts.www.redirect_pages.count` = 163; M `hosts.www.redirect_pages.to_other_host` = 8.
- [FETCH] There are 9 redirect chains and no loops. M `hosts.www.redirect_chains.count` = 9; M `hosts.www.summary.page_metrics.redirect_loop` = 0.

**Assessment**
- [INFER] Each http link costs a redirect hop. Links to `web.stevens.edu` addresses also move visitors to an older host.

**Action**
- **Owner:** web team.
- **Fix:** rewrite internal http links to https.
- **Verify:** re-crawl. The count of pages with https-to-http links should be 0.

### F9. Structured data: the crawler and the capture disagree (low, needs checking)

**Evidence**
- [FETCH] DataForSEO's micromarkup check found structured data on no page, on www or online. M `hosts.www.structured_data.has_micromarkup` = 0; M `hosts.online.structured_data.has_micromarkup` = 0.
- [RAW] The accepted capture of the www home page found WebPage structured data naming `https://www.stevens.edu/index` instead of the canonical root. Locator: I `"@type":"WebPage","url":"https://www.stevens.edu/index"`.

**Assessment**
- This is a contradiction. [INFER] The provider's check may not detect this markup, so site-wide structured-data coverage is no data.

**Action**
- **Owner:** schema review (SEO Schema Skill) in a separate task.
- **Fix:** in that task, run a structured-data inventory of a sample of page types, and correct the home page markup to name the root address.
- **Verify:** re-check the inventory sample and the home page markup.

### F10. The admissions site is thin and hard to reach (medium for the admissions audience)

**Evidence**
- [FETCH] The crawl found 2 pages. The campus-visit page has no meta description, no H1 and no canonical. It links to a malformed address that answers 404: `https://undergradadmissions.stevens.edu/portal/stevens.edu/undergrad`. M `hosts.admissions.descriptions.missing` = 1; M `hosts.admissions.h1.missing` = 1; M `hosts.admissions.canonical.missing` = 1; M `hosts.admissions.errors_4xx_5xx.examples`.
- [RAW] The host's root redirects to a plain-http address on www, and it has no sitemap. Locator: AP `| https://undergradadmissions.stevens.edu/ | 302 | http://www.stevens.edu/sit/ |` and AP `No sitemap exists at the standard address`.
- [FETCH] DataForSEO's own score for the host is 40.55, against 93.21 for www. This is the provider's metric, not this audit's score. M `hosts.admissions.summary.page_metrics.onpage_score`.

**Assessment**
- [INFER] This host serves the visit-booking step for prospective undergraduates, a priority audience, but has almost nothing a search engine can read.

**Action**
- **Owner:** admissions operations and the web team.
- **Fix:**
  1. Fix the malformed link.
  2. Add a title, description and H1 to the campus-visit page.
  3. Redirect the root over https.
- **Verify:** re-fetch the campus-visit page and the root.

### F11. Indexing signals to confirm (low, needs checking)

**Evidence**
- [FETCH] DataForSEO lists 101 www pages as non-indexable. For 100 the reason is "attribute"; for 1 it is "meta_tag". M `hosts.www.non_indexable.reasons`. What "attribute" means is not stated in the saved responses, so its effect is no data.
- [FETCH] The one meta-tag case is `https://www.stevens.edu/school-business/unlock-ai-expertise-for-your-organization-tailored-programs-to-drive`. That page is also listed in the sitemap. M `hosts.www.non_indexable.examples`, read with `www_supplement.list`.
- [FETCH] online.stevens.edu has 1 page excluded by an HTTP header: `/program-recommender/`. M `hosts.online.non_indexable.examples`.

**Assessment**
- [INFER] A page that asks not to be indexed should not be in the sitemap. One of the two signals is wrong for that page.

**Action**
- **Owner:** web team.
- **Fix:** check the 101 pages in Search Console's indexing report (no data here), and remove the noindex page from the sitemap or drop its noindex.
- **Verify:** check the Search Console indexing report again and fetch the sitemap.

### F12. Page weight: crawler measurements only (low, informational)

**Evidence**
- [FETCH] The median www HTML size is 158,892 bytes, and the largest is 14,101,893 bytes. M `hosts.www.html_size_bytes`.
- [FETCH] 5,711 pages have render-blocking resources. M `hosts.www.render_blocking_pages` = 5711.
- [FETCH] The crawler's median DOM-complete time was 230 ms. M `hosts.www.dom_complete_ms_crawler.median` = 230.

**Assessment**
- [INFER] These do not show what visitors experience. Field Core Web Vitals are no data here. The agent readiness task's PageSpeed Insights runs will measure that.
- The 14 MB page is worth identifying. M `hosts.www.html_size_bytes.max` gives the size; the URL is in W.

**Action**
- **Owner:** web team after the PageSpeed Insights results.
- **Fix:** decide after those results.
- **Verify:** compare against the PageSpeed Insights runs.

### What is working

- [FETCH] Every www sitemap URL that was crawled answered 200. M `hosts.www.sitemap_coverage.status_of_crawled_sitemap_urls`.
- [FETCH] There are no 5xx errors. M `hosts.www.status_code`.
- [FETCH] HTTPS and HTTP/2 are on, and http redirects to https. M `hosts.www.summary.domain_info_checks`.
- [FETCH] No page lacks a title. M `hosts.www.titles.missing` = 0.
- [FETCH] 5,703 pages have a self-referencing canonical. M `hosts.www.canonical.self` = 5703.
- [FETCH] Every page has social sharing tags. M `hosts.www.social_tags_present` = 5763.
- [FETCH] online.stevens.edu is in good order: every page has a description and an H1, and 108 of 120 have self canonicals. The other 12 are application-form variants pointing to one canonical form, as intended. M `hosts.online.descriptions.missing` = 0; M `hosts.online.h1.missing` = 0; M `hosts.online.canonical.other_url_examples`.

## 3. Per-host figures

| Measure | www.stevens.edu | undergradadmissions | online.stevens.edu | Metric path under M `hosts.<host>.` |
| --- | --- | --- | --- | --- |
| Pages crawled | 6,000 (cap) | 2 | 122 | `summary.crawl_status.pages_crawled` |
| HTML answering 200 | 5,763 | 1 | 120 | `html_200` |
| 4xx | 74 | 1 | 1 | `errors_4xx_5xx.count` |
| Redirecting addresses | 163 | 0 | 1 | `redirect_pages.count` |
| Broken-link records | 1,859 | 1 | 120 | `broken_links.records` |
| Missing description | 1,307 | 1 | 0 | `descriptions.missing` |
| Missing H1 / multiple H1 | 206 / 546 | 1 / 0 | 0 / 0 | `h1.missing`, `h1.multiple` |
| Duplicate title groups (pages) | 146 (356) | 0 | 1 (2) | `duplicate_title_groups` |
| Canonical missing / other URL | 8 / 52 | 1 / 0 | 0 / 12 | `canonical.missing`, `canonical.other_url` |
| Non-indexable (provider) | 101 | 0 | 1 | `non_indexable.count` |
| Orphans (provider) | 1,884 | 0 | 18 | `orphan_pages.count` |
| Pages with https-to-http links | 891 | 0 | 1 | `https_to_http_links_pages` |
| Median words per page | 944 | 82 | 1,162.5 | `word_count.median` |
| Provider on-page score | 93.21 | 40.55 | 93.41 | `summary.page_metrics.onpage_score` |

The provider on-page score is DataForSEO's metric. This audit gives no health score of its own, because no published rubric and denominator were selected.

The missing-H1 pages are mostly Indicator magazine pages, for example `/indicator/fall-2022/...`. M `hosts.www.h1.missing_examples`.

## 4. Not covered here: no data and handoffs

- **No data:**
  - field Core Web Vitals;
  - pages rendered with JavaScript;
  - Search Console (indexing, queries, clicks);
  - analytics;
  - backlinks;
  - rankings;
  - traffic by page.

  No such evidence was supplied, so no finding rests on them.
- **To the brand-and-messaging task:** content quality and messaging.
  - [FETCH] DataForSEO flags 2,213 www pages as duplicate content and 5,559 as having a low text-to-code ratio. These are provider similarity and ratio checks, not a judgement of quality. M `hosts.www.duplicate_content_flag`; M `hosts.www.low_content_rate_pages`.
- **To the ai-search-visibility and agent-readiness tasks:**
  - [RAW] the admissions host's robots.txt blocks GPTBot. Locator: AP `It blocks a crawler named GPTBot from the whole site.`
  - the email obfuscation in F2;
  - the missing `sameAs` entity links in the home page markup. Locator: I `does not link Stevens to its official profiles elsewhere`.
- **To a schema task:** the structured-data contradiction in F9.

## 5. For the leadership report

The crawl and its follow-up read every www.stevens.edu page the site links to, except PDFs and other files, links with "?" in them, and 7 malformed links. It also read the online-programs site and the undergraduate visit page. The main site is technically sound at its core: every page in its sitemap loads, it is fully on HTTPS, and every page has a title. The problems are maintenance and editorial ones:

1. **Broken links.** Hundreds of internal links lead to missing pages: 1,480 links on 816 pages point to 624 dead addresses. Most are in older news articles.
2. **How Stevens appears in search results.** A quarter of pages have no search description, and faculty profiles share descriptions such as "Assistant Professor". Titles are often too long to show in full.
3. **Unfinished pages and machine-unreadable contacts.**
   - Test pages and placeholder text are public, including the alumni news page.
   - 485 pages carry internal template names in their addresses.
   - Contact emails are hidden in a way that search engines and AI agents cannot read.
4. **The undergraduate visit site.** It is almost invisible to search engines: one readable page with no description or heading, and a broken link.

These findings describe the site on 7 November 2026. They do not predict rankings, traffic or enrolment. Each fix above can be checked with a repeat crawl.
