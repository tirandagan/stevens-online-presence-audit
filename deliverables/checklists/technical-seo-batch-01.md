# Technical SEO checklist batch 01: Stevens

Task: [[Projects/Active/Stevens online presence audit/_tasks/checklist-website-batch-01-technical-seo|Checklist website batch 01 Technical SEO]]
Assignment: [[AI Team/Sessions/assignments/2026-11-08t031039z-stevens-checklist-technical-seo-seo-01|2026-11-08t031039z-stevens-checklist-technical-seo-seo-01]]
Follows: [[Projects/Active/Stevens online presence audit/deliverables/checklists/public-lookups-2026-11-07|Checklist public lookups]], which you accepted on 2026-11-07 (local time). That task was closed on 2026-11-08 UTC. You decided then to answer the website checks in both checklist runs from saved evidence, in reviewed batches by topic. This is the first batch: the Technical SEO category, 31 items in the B2B Lead Gen run and 32 in the Publisher run.

## What this batch used

Nothing was fetched. No paid or free call went out. Every answer reads files already saved in this Project:

- the DataForSEO crawl fetched on 2026-11-07, in `deliverables/crawl/2026-11-07/` (www, the www supplement, admissions and online);
- the pages, robots.txt files and sitemaps fetched earlier, in `deliverables/fetch/`, with their fetch logs;
- the accepted [[Projects/Active/Stevens online presence audit/deliverables/seo-health-audit|SEO health audit]] and its `deliverables/seo-audit-data/metrics.json`;
- the accepted [[Projects/Active/Stevens online presence audit/deliverables/checklists/public-lookups-2026-11-07|public lookups]].

So citations below are labelled [RAW] under GL-007, with their locator, and conclusions drawn from them are labelled [INFER].

Locators:

- **T** is `deliverables/checklists/technical-seo-batch-01-data/metrics.json`. `deliverables/checklists/technical-seo-batch-01-data/analyze.py` computes it from the saved files with no network access. Rerun it from the vault root with `python3 -I "Projects/Active/Stevens online presence audit/deliverables/checklists/technical-seo-batch-01-data/analyze.py"`. T lists every file it read, with its SHA-256, under `sources`.
- **M** is `deliverables/seo-audit-data/metrics.json`, from the accepted SEO health audit.

A locator such as `T robots.www.sitemap_lines` is a JSON path in that file. `{host}` stands for www, online or admissions.

Limits of the saved evidence:

- The www crawl stopped at its 6,000-page cap. The supplement then read the further www pages those pages link to.
- The crawl ran without JavaScript.
- Raw page source is saved only for the www home page, the online home page and two not-found pages: www and admissions.
- Search Console, Bing Webmaster Tools, server logs, Stevens' change log and tests from a browser, another country or another language are not available. They are no data.

## What the saved evidence shows, in plain words

- **Main web address.** [RAW] Every crawled www page is on https://www. The home page and all 2,441 crawled pages under /news/ name their own address as canonical. Copies with tracking tags (`?utm_...`) point back to the clean address. T `home_html.www.canonical`, `crawl.www.news_articles`, `crawl.www.utm_pages`. [RAW] The open point from the lookups stands: stevens.edu without www forwards with a temporary 302 (`deliverables/fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/002-bare-http.txt` and `003-bare-https.txt`).
- **robots.txt.** [RAW] On www and online it:
  - lets every crawler read everything, blocking no CSS or JavaScript;
  - names the sitemap;
  - has no Crawl-delay line.

  It does not keep crawlers out of internal search results. The www file also has a non-standard Host line that online's lacks. T `robots.www`, `robots.online`, `robots.www.host_lines`. [RAW] The admissions host blocks GPTBot and gsa-crawler and has no sitemap, and its home address forwards to a plain-http address. T `robots.admissions`, `admissions_root_and_sitemap_rows`.
- **The www sitemap.**
  - [RAW] The good part: all 5,711 of its pages answer 200. 5,710 were in the crawl, and the last one was read by the www supplement. T `crawl.www.sitemap.status_of_reached`, `www_sitemap_urls_not_in_page_records`.
  - [RAW] Every date in it falls in one two-minute window on 6 November 2026, and every entry carries the old priority and changefreq tags, which Google ignores. T `crawl.www.sitemap`. [INFER] The dates show when the sitemap was generated, not when pages changed. That is why the lastmod item is rated Bad in both runs.
  - [RAW] It also lists:
    - one page that asks not to be indexed, the last one above;
    - 8 forms with no canonical, among them test forms such as `/page-webform/test-1`;
    - /indicator, whose canonical points elsewhere.

    T `www_sitemap_urls_not_in_page_records`, `crawl.www.sitemap.reached_canonical_not_self`.
  - [RAW] DataForSEO marks 56 more of its pages as not indexable for a reason it calls "attribute". T `crawl.www.sitemap.reached_non_indexable_count`. The saved files do not explain that reason, so its effect is no data.
- **The online sitemap is clean.** [RAW] All 107 pages answer 200, none is marked not indexable, and all name themselves as canonical. Its 107 dates fall on 64 different days between 2021-06-03 and 2026-11-05. Like www, it still uses priority and changefreq. T `crawl.online.sitemap`. [INFER] The variety suggests the dates follow real page changes.
- **Redirects.** [RAW]
  - 47 of the 163 www redirects are temporary (307) instead of permanent (301 or 308).
  - 9 take two or three steps.
  - None loops.
  - 67 linked addresses redirect and then land on a missing page.

  T `crawl.www.redirects`, `crawl.www.redirect_chains`; M `www_supplement.links_to_404_targets`.
- **Missing pages.**
  - [RAW] A missing www address answers with a real 404 and the plain message "The page you requested was not found on this site. To find what you're looking for, try using the search feature in the menu." T `www_404_page`.
  - [RAW] The page keeps the full menu: programs, admissions, news and the directory. 95 of its 96 internal links answered 200, and the last one was not crawled. Its contact routes are the Request Info form, financial aid's contact page, the directory and the phone number 201.216.5000. T `www_404_page.internal_link_status`, `www_404_page.facts.contact_like_links`, `www_404_page.facts.phone_numbers`.
  - [INFER] It has no link to a general contact page, and the message itself suggests no pages.
- **Missing pages on online.** [RAW] DataForSEO's own not-found test failed on online.stevens.edu. M `hosts.online.summary.domain_info_checks`. The saved response does not say what it tested, so what online answers for a missing page is no data.
- **Structured data.** [RAW] T `home_html.www.jsonld`, `home_html.www.canonical`, and the footer in `deliverables/crawl/2026-11-07/www/01094-content-0.json`.
  - The www home page source holds 6 JSON-LD blocks, in the recommended format.
  - Its Organization block gives only the name and web address. Its CollegeOrUniversity block uses a favicon tile as the logo.
  - Neither block gives the address and phone number shown in the footer, or links to Stevens' official profiles.
  - The WebPage block names `/index` instead of the home address.

  [RAW] DataForSEO's structured-data check reported none on any page, which the home page source contradicts. M `hosts.www.structured_data.has_micromarkup`; SEO health audit F9. So structured data on other templates, such as programs, news and profiles, is no data.
- **Server-rendered pages.** [RAW] Read without JavaScript:
  - every page still had its title;
  - 5,755 of 5,763 www pages and all 120 online pages had their canonical;
  - DataForSEO parsed main text on 5,522 of the 5,763 www pages and all 120 online pages;
  - it followed 600,908 plain links.

  T `crawl.{host}.titles_missing`, `crawl.{host}.canonical.counts`, `main_text_coverage`, `www_internal_links.records`. [INFER] Search engines and AI crawlers that do not run JavaScript can read titles, canonicals and links. For the 241 www pages without parsed main text, whether their text is in the HTML is no data.
- **News archive pages.**
  - [RAW] No saved internal link points to a "page 2" of the news archive, and none of the archive page's 98 saved outgoing links goes to an article or a further archive page. T `www_internal_links.pagination_parameter_links` = 0, `www_internal_links.news_archive_outgoing_links`.
  - [RAW] 2,365 of the 2,367 links with a category filter point to `/page-news/news`, which the crawl did not record, so its status is no data. T `www_internal_links.category_link_paths`.
  - [INFER] Older stories are reachable through the sitemap and article links, not through archive pages a crawler can follow. A browser check would confirm this.
- **One language.** [RAW] There is no hreflang on either home page or in either sitemap, and every text block DataForSEO parsed is English. T `home_html.{host}.hreflang_links`, `crawl.{host}.sitemap.hreflang_alternates`, `content_language_main_topic_blocks`.

## Your decisions in this session

1. **hreflang items.** You chose "Mark Not relevant" for the 10 hreflang items: B2B Lead Gen TS-22 to TS-26 and Publisher TS-18 to TS-22. The reason recorded on each is [INFER] Stevens publishes one English version of each site, with the evidence above. The two items about automatic redirects by country or language (B2B TS-27, Publisher TS-23) stay open, because they apply to any site.
2. **Validator.** You chose "Yes, allow this client" for running `check-checklists.py --allow-project 'Stevens online presence audit'` on these runs.

## How the answers are recorded

Every recorded item was set with `checklist-run.py set`. The checker is the SEO role, `seo`. The checked date is 2026-11-07, the local date when the answers were recorded on the evening of 2026-11-07 (2026-11-08 UTC). The Not relevant items marked on your instruction carry 2026-11-08.

- **Done** means saved evidence covered every part of the item's "How to check".
- **In progress** means part of the check was answered from saved evidence. The rest needs a source that is no data here, and each item's evidence names it.
- **To do / Bad** means the saved evidence already shows the item fails.

On the 5 items answered before this batch (B2B TS-01 and TS-12; Publisher TS-01, TS-05 and TS-30), the earlier evidence text is kept word for word. The new evidence follows it. It starts by saying the text above was recorded by the strategy role on 2026-11-07, then gives what the seo role added. Their checker now reads `seo`, the role that added to them.

Totals: 45 of the 63 items were recorded, 22 in B2B Lead Gen and 23 in Publisher. That is 35 answered from evidence and 10 marked Not relevant. 18 were left as they were, because saved evidence cannot answer any part of them.

## B2B Lead Gen run: all 31 Technical SEO items

| Item | Level | Before | After | Evidence locator | Still no data |
|---|---|---|---|---|---|
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/consolidate-to-one-canonical-host-https-www-or-non-www-with-301-redirect\|TS-01]] One main web address | Essential | In progress / Can be improved | In progress / Can be improved | earlier crawl and lookup evidence kept; T home_html.www.canonical, crawl.www.news_articles; M hosts.{host}.summary.domain_info_checks | URL Inspection |
| TS-02 IndexNow | Advanced | To do / Not checked | To do / Not checked | left as it is | Bing Webmaster Tools |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/add-noindex-to-thin-utility-pages-thank-you-form-confirmation-internal-s\|TS-03]] noindex on utility pages | Advanced | To do / Not checked | In progress / Can be improved | T crawl.www.thank_you_pages, robots.www.groups, www_internal_links.query_parameters | URL Inspection; whether search results carry noindex |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/use-robots-txt-only-to-manage-crawling-of-low-value-urls-internal-search\|TS-04]] robots.txt only for crawl control | Advanced | To do / Not checked | In progress / Good | T robots.www.groups, robots.online.groups, robots.www_unchanged_since_2026_11_07 | Search Console robots.txt report and URL Inspection |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/drop-crawl-delay-for-google-it-is-ignored-if-a-server-is-overloaded-temp\|TS-05]] No Crawl-delay for Google | Advanced | To do / Not checked | In progress / Good | T robots.{host}.crawl_delay_lines; M hosts.{host}.status_code | server logs |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/reference-the-xml-sitemap-with-a-sitemap-line-in-robots-txt\|TS-06]] Sitemap line in robots.txt | Growth | To do / Not checked | Done / Can be improved | T robots.{host}.sitemap_lines, admissions_root_and_sitemap_rows; initial-fetch-log.md, online-fetch-log.md | nothing; admissions host has no sitemap |
| TS-07 Private areas behind a login | Growth | To do / Not checked | To do / Not checked | left as it is | a logged-out visit to Stevens' client and staging areas, which are not known; see the public test pages in SEO health audit F5 |
| TS-08 Recheck robots.txt after changes | Growth | To do / Not checked | To do / Not checked | left as it is | Search Console and Bing Webmaster Tools; Stevens' change process |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/never-manipulate-browser-history-back-button-hijacking-or-use-sneaky-red\|TS-09]] No back-button hijacking or sneaky redirects | Growth | To do / Not checked | In progress / Good | T crawl.{host}.meta_refresh_redirect_pages | pressing Back from a Google result |
| TS-10 Search Status Dashboard in diagnosis | Growth | To do / Not checked | To do / Not checked | left as it is | Stevens' search reporting and change log |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/serve-primary-content-titles-canonicals-and-structured-data-in-the-initi\|TS-11]] Server-rendered content and a href links | Growth | To do / Not checked | In progress / Good | T crawl.{host}.titles_missing, crawl.{host}.canonical.counts, main_text_coverage, www_internal_links.records, home_html.www | raw source of an offer page and a case study; main text on 241 www pages |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/serve-every-page-over-https-with-a-valid-certificate-redirect-http-to-ht\|TS-12]] HTTPS everywhere | Essential | In progress / Can be improved | In progress / Can be improved | earlier crawl evidence kept; M hosts.{host}.summary.domain_info_checks; T home_html.{host}.http_resource_refs, admissions_root_and_sitemap_rows | browser console mixed-content check |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/add-json-ld-for-the-most-specific-localbusiness-subtype-for-example-roof\|TS-13]] Organization markup on the home page | Growth | To do / Not checked | In progress / Can be improved | T home_html.www.jsonld, home_html.www.jsonld_types; crawl/2026-11-07/www/01094-content-0.json page_content.footer | Schema Markup Validator run |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/use-json-ld-format-for-structured-data\|TS-14]] JSON-LD format | Growth | To do / Not checked | In progress / Good | T home_html.{host}.jsonld_block_count, microdata_itemscope, rdfa_typeof | an offer page's source; validator run |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/validate-every-template-with-the-rich-results-test-and-schema-markup-val\|TS-15]] Validate structured-data templates | Growth | To do / Not checked | In progress / Can be improved | T home_html.www.jsonld, home_html.www.canonical; M hosts.www.structured_data.has_micromarkup | Rich Results Test per template; Manual Actions report |
| TS-16 Breadcrumbs follow a buyer's path | Growth | To do / Not checked | To do / Not checked | left as it is | visible breadcrumbs on an offer page, a resource and a case study |
| TS-17 Breadcrumbs in a labelled nav | Advanced | To do / Not checked | To do / Not checked | left as it is | source of an offer page |
| TS-18 BreadcrumbList markup | Growth | To do / Not checked | To do / Not checked | left as it is | Rich Results Test on an offer page and a case study |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/list-only-canonical-indexable-urls-that-return-200-in-the-xml-sitemap-no\|TS-19]] Sitemap lists only canonical, indexable 200 URLs | Growth | To do / Not checked | In progress / Can be improved | T crawl.www.sitemap, www_sitemap_urls_not_in_page_records, crawl.online.sitemap | what DataForSEO's 'attribute' reason means for 56 URLs |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/submit-the-xml-sitemap-in-google-search-console-and-bing-webmaster-tools\|TS-20]] Sitemap submitted to Google and Bing | Essential | To do / Not checked | To do / Not checked | left as it is | Search Console and Bing Webmaster Tools |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/set-sitemap-lastmod-to-the-date-of-the-last-significant-content-change-g\|TS-21]] Honest lastmod, no priority or changefreq | Advanced | To do / Not checked | To do / Bad | T crawl.www.sitemap, crawl.online.sitemap | nothing needed to fail the item |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/if-you-run-more-than-one-language-or-country-version-list-each-one-with\|TS-22]] Valid hreflang codes | Advanced | To do / Not checked | To do / Not relevant | T home_html.{host}.hreflang_links, crawl.{host}.sitemap.hreflang_alternates, content_language_main_topic_blocks | not relevant |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/implement-hreflang-with-one-method-html-head-http-headers-or-the-sitemap\|TS-23]] One hreflang method | Advanced | To do / Not checked | To do / Not relevant | as TS-22 | not relevant |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/include-a-self-referencing-hreflang-on-every-version-and-make-sure-every\|TS-24]] Self and return hreflang links | Advanced | To do / Not checked | To do / Not relevant | as TS-22 | not relevant |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/use-fully-qualified-absolute-urls-including-https-in-all-hreflang-tags\|TS-25]] Absolute hreflang URLs | Advanced | To do / Not checked | To do / Not relevant | as TS-22 | not relevant |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/add-an-x-default-hreflang-pointing-to-the-page-for-users-whose-language\|TS-26]] x-default hreflang | Advanced | To do / Not checked | To do / Not relevant | as TS-22 | not relevant |
| TS-27 No automatic redirect by IP or language | Advanced | To do / Not checked | To do / Not checked | left as it is | visits from two countries and another browser language |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/make-missing-pages-return-a-real-404-or-410-status-with-a-clear-friendly\|TS-28]] Real 404 for missing pages | Growth | To do / Not checked | In progress / Can be improved | T www_404_page.http_status, www_404_page.facts.main_text, crawl.www.pages_404, admissions_404; M hosts.{host}.summary.domain_info_checks | Soft 404 report in Search Console; what online.stevens.edu answers |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/add-links-on-the-404-page-to-top-services-locations-contact-and-a-click\|TS-29]] Useful links on the 404 page | Growth | To do / Not checked | In progress / Can be improved | T www_404_page.internal_link_targets, internal_link_status, links_matching, facts.contact_like_links, facts.phone_numbers | status of 1 uncrawled link |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/test-every-redirect-for-a-single-hop-to-a-200-page-with-no-chains-loops\|TS-30]] Retired URLs redirect in one hop | Essential | To do / Not checked | In progress / Can be improved | T crawl.www.redirects.by_code, crawl.www.redirect_chains, crawl.www.redirects.to_home_page, crawl.online.redirects.targets; M www_supplement.links_to_404_targets | Stevens' list of retired URLs |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/avoid-hyphens-and-numbers-in-the-domain-name\|TS-31]] Domain without hyphens or numbers | Growth | To do / Not checked | In progress / Good | T domain | the type-it-first-time test |

## Publisher run: all 32 Technical SEO items

| Item | Level | Before | After | Evidence locator | Still no data |
|---|---|---|---|---|---|
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/consolidate-to-one-canonical-host-https-www-or-non-www-with-301-redirect\|TS-01]] One main publication host | Essential | In progress / Can be improved | In progress / Can be improved | earlier crawl and lookup evidence kept; T home_html.www.canonical, crawl.www.news_articles; M hosts.{host}.summary.domain_info_checks | URL Inspection |
| TS-02 IndexNow | Advanced | To do / Not checked | To do / Not checked | left as it is | Bing Webmaster Tools |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/add-noindex-to-thin-utility-pages-thank-you-form-confirmation-internal-s\|TS-03]] noindex on utility pages | Advanced | To do / Not checked | In progress / Can be improved | T crawl.www.thank_you_pages, robots.www.groups, www_internal_links.query_parameters | URL Inspection; newsletter confirmation page; whether search results carry noindex |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/serve-primary-content-titles-canonicals-and-structured-data-in-the-initi\|TS-04]] Server-rendered content, a href menu and pagination | Growth | To do / Not checked | In progress / Can be improved | T crawl.{host}.titles_missing, crawl.{host}.canonical.counts, main_text_coverage, home_html.www, www_internal_links.pagination_parameter_links, category_link_paths, news_archive_outgoing_links, crawl.www.news_archive_pages | raw source of an article and a topic archive; main text on 241 www pages |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/serve-every-page-over-https-with-a-valid-certificate-redirect-http-to-ht\|TS-05]] HTTPS version is canonical, no insecure dependencies | Essential | In progress / Can be improved | In progress / Can be improved | earlier crawl evidence kept; M hosts.{host}.summary.domain_info_checks; T home_html.{host}.http_resource_refs, admissions_root_and_sitemap_rows | URL Inspection; Chrome console check |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/use-robots-txt-only-to-manage-crawling-of-low-value-urls-internal-search\|TS-06]] robots.txt for internal search, not access control | Advanced | To do / Not checked | In progress / Can be improved | T robots.www.groups, robots.www.disallows_search, home_html.www.jsonld | Search Console robots.txt report |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/drop-crawl-delay-for-google-it-is-ignored-if-a-server-is-overloaded-temp\|TS-07]] No Crawl-delay for Google | Advanced | To do / Not checked | In progress / Good | T robots.{host}.crawl_delay_lines; M hosts.{host}.status_code | server logs |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/reference-the-xml-sitemap-with-a-sitemap-line-in-robots-txt\|TS-08]] Sitemap line in robots.txt | Growth | To do / Not checked | Done / Can be improved | T robots.{host}.sitemap_lines, crawl.www.sitemap.news_entries, crawl.www.sitemap.is_index, admissions_root_and_sitemap_rows | nothing; admissions host has no sitemap |
| TS-09 Recheck robots.txt after changes | Growth | To do / Not checked | To do / Not checked | left as it is | Search Console and Bing Webmaster Tools; Stevens' change process |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/never-manipulate-browser-history-back-button-hijacking-or-use-sneaky-red\|TS-10]] No deceptive redirects or history changes | Growth | To do / Not checked | In progress / Good | T crawl.{host}.meta_refresh_redirect_pages | pressing Back from a Google result |
| TS-11 Annotate search reports with platform updates | Growth | To do / Not checked | To do / Not checked | left as it is | Stevens' search reporting and change log |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/use-json-ld-format-for-structured-data\|TS-12]] JSON-LD format | Growth | To do / Not checked | In progress / Good | T home_html.{host}.jsonld_block_count, microdata_itemscope, rdfa_typeof | an article's source; Rich Results Test |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/validate-every-template-with-the-rich-results-test-and-schema-markup-val\|TS-13]] Test every structured-data template | Growth | To do / Not checked | In progress / Can be improved | T home_html.www.jsonld, home_html.www.canonical; M hosts.www.structured_data.has_micromarkup | Rich Results Test per template; Manual Actions report |
| TS-14 Article markup matches the page | Growth | To do / Not checked | To do / Not checked | left as it is | article source and Rich Results Test on three articles |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/list-only-canonical-indexable-urls-that-return-200-in-the-xml-sitemap-no\|TS-15]] Sitemap lists canonical, indexable 200 URLs | Growth | To do / Not checked | In progress / Can be improved | T crawl.www.sitemap, www_sitemap_urls_not_in_page_records, crawl.online.sitemap | what DataForSEO's 'attribute' reason means for 56 URLs |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/submit-the-xml-sitemap-in-google-search-console-and-bing-webmaster-tools\|TS-16]] Sitemap submitted to Google and Bing | Essential | To do / Not checked | To do / Not checked | left as it is | Search Console and Bing Webmaster Tools |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/set-sitemap-lastmod-to-the-date-of-the-last-significant-content-change-g\|TS-17]] lastmod only after real changes | Advanced | To do / Not checked | To do / Bad | T crawl.www.sitemap, crawl.online.sitemap | nothing needed to fail the item |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/if-you-run-more-than-one-language-or-country-version-list-each-one-with\|TS-18]] Valid hreflang codes | Advanced | To do / Not checked | To do / Not relevant | T home_html.{host}.hreflang_links, crawl.{host}.sitemap.hreflang_alternates, content_language_main_topic_blocks | not relevant |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/implement-hreflang-with-one-method-html-head-http-headers-or-the-sitemap\|TS-19]] One hreflang method | Advanced | To do / Not checked | To do / Not relevant | as TS-18 | not relevant |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/include-a-self-referencing-hreflang-on-every-version-and-make-sure-every\|TS-20]] Self and return hreflang links | Advanced | To do / Not checked | To do / Not relevant | as TS-18 | not relevant |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/use-fully-qualified-absolute-urls-including-https-in-all-hreflang-tags\|TS-21]] Absolute hreflang URLs | Advanced | To do / Not checked | To do / Not relevant | as TS-18 | not relevant |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/add-an-x-default-hreflang-pointing-to-the-page-for-users-whose-language\|TS-22]] x-default hreflang | Advanced | To do / Not checked | To do / Not relevant | as TS-18 | not relevant |
| TS-23 No automatic redirect by IP or language | Advanced | To do / Not checked | To do / Not checked | left as it is | visits from two countries and another browser language |
| TS-24 Breadcrumbs follow a reader's path | Growth | To do / Not checked | To do / Not checked | left as it is | visible breadcrumbs on three articles |
| TS-25 Breadcrumbs in a labelled nav | Advanced | To do / Not checked | To do / Not checked | left as it is | source of an article |
| TS-26 BreadcrumbList markup | Growth | To do / Not checked | To do / Not checked | left as it is | Rich Results Test on two articles |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/make-missing-pages-return-a-real-404-or-410-status-with-a-clear-friendly\|TS-27]] Real 404 for missing pages | Growth | To do / Not checked | In progress / Can be improved | T www_404_page.http_status, www_404_page.facts.main_text, crawl.www.pages_404, admissions_404; M hosts.{host}.summary.domain_info_checks | Soft 404 report in Search Console; what online.stevens.edu answers |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/add-links-on-the-404-page-to-top-services-locations-contact-and-a-click\|TS-28]] Useful links from a missing article | Growth | To do / Not checked | In progress / Can be improved | T www_404_page.internal_link_targets, internal_link_status, links_matching, facts.contact_like_links, facts.phone_numbers | status of 1 uncrawled link |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/publisher-ts-31-keep-pagination-links-usable-on-long-topic-archives\|TS-29]] Usable pagination on long archives | Growth | To do / Not checked | In progress / Can be improved | T www_internal_links.pagination_parameter_links, path_pagination_links, category_link_paths, news_archive_outgoing_links, crawl.www.news_archive_pages | following the archive's next links in a browser |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/test-every-redirect-for-a-single-hop-to-a-200-page-with-no-chains-loops\|TS-30]] Redirects in one hop to a 200 page | Essential | In progress / Can be improved | In progress / Can be improved | earlier crawl evidence kept; T crawl.www.redirects.by_code, crawl.www.redirects.to_home_page; M www_supplement.links_to_404_targets | Stevens' list of retired article URLs |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/avoid-hyphens-and-numbers-in-the-domain-name\|TS-31]] Memorable publication domain | Growth | To do / Not checked | In progress / Good | T domain | the type-it-first-time test |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/publisher-ts-32-choose-a-canonical-url-for-each-original-article-ver\|TS-32]] One canonical for tracking-parameter copies | Growth | To do / Not checked | In progress / Good | T crawl.www.utm_pages, crawl.www.news_articles | URL Inspection |

## Left as they were: 18 items

No saved file answers any part of these, so they keep To do / Not checked:

- **They need Search Console or Bing Webmaster Tools:**
  - B2B TS-02, TS-08 and TS-20;
  - Publisher TS-02, TS-09 and TS-16.

  TS-20 and Publisher TS-16, submitting the sitemap, are Essential.
- **They need Stevens' own reporting process and change log:** B2B TS-10 and Publisher TS-11.
- **They need raw source, visible breadcrumbs or a Rich Results Test on an offer page, case study or article:** B2B TS-16, TS-17 and TS-18; Publisher TS-14, TS-24, TS-25 and TS-26. Only the two home pages and two not-found pages have saved source.
- **They need visits from two countries and another browser language:** B2B TS-27 and Publisher TS-23.
- **It needs a logged-out visit to Stevens' client and staging areas, which are not known:** B2B TS-07. The public test pages in SEO health audit F5 are related, but they are not proof about private areas.

## Progress now, from the runs after the last refresh

- **B2B Lead Gen run page:** 2 of 287 items done (1%), 56 open Essentials, 30 open legal-risk items.
- **B2B Lead Gen dashboard:**
  - total: 287 items, 2 done, 17 in progress, 1% done, 56 open Essentials, 30 open legal-risk items, top open priority 185;
  - Technical SEO: 31 items, 1 done, 15 in progress, 3% done, 4 open Essentials.
- **Publisher run page:** 2 of 304 items done (1%), 38 open Essentials, 26 open legal-risk items.
- **Publisher dashboard:**
  - total: 304 items, 2 done, 19 in progress, 1% done, 38 open Essentials, 26 open legal-risk items, top open priority 185;
  - Technical SEO: 32 items, 1 done, 16 in progress, 3% done, 4 open Essentials.

Before this batch, the dashboard totals were 1 done and 4 in progress for B2B Lead Gen, and 1 done and 6 in progress for Publisher. In Technical SEO they were 0 done with 2 in progress (B2B Lead Gen) and 0 done with 3 in progress (Publisher).

## What would answer the rest

- **Search Console and Bing Webmaster Tools** for stevens.edu, from Stevens. They would settle URL Inspection, the robots.txt reports, sitemap submission, Soft 404s, Manual Actions and IndexNow, in part or in full, for 18 items: B2B TS-01, TS-02, TS-03, TS-04, TS-08, TS-15, TS-20 and TS-28; Publisher TS-01, TS-02, TS-03, TS-05, TS-06, TS-09, TS-13, TS-16, TS-27 and TS-32.
- **Server logs** from Stevens, for Googlebot status codes. These cover B2B TS-05 and Publisher TS-07.
- **Raw source of a few more pages** would settle structured data and breadcrumbs on templates beyond the home page: one program page, one news article, one profile and the news archive. Fetching them would be new public requests, so it needs your approval before it is done.
- **A short browser session** would cover the Back-button test, the console check for mixed content, the news archive's further pages, and the not-found answer on online.stevens.edu.
