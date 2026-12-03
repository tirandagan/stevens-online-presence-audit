# On-page SEO checklist batch 02: Stevens

Task: [[Projects/Active/Stevens online presence audit/_tasks/checklist-website-batch-02-on-page-seo|Checklist website batch 02 On-page SEO]]
Assignment: [[AI Team/Sessions/assignments/2026-11-08t145751z-stevens-checklist-on-page-seo-seo-01|2026-11-08t145751z-stevens-checklist-on-page-seo-seo-01]]
Follows: [[Projects/Active/Stevens online presence audit/deliverables/checklists/technical-seo-batch-01|Technical SEO checklist batch 01]], accepted on 2026-11-08. You decided on 2026-11-07 to answer the website checks in both checklist runs from saved evidence, in reviewed batches by topic. This is the second batch: B2B Pages & On-Page SEO in the B2B Lead Gen run (24 items) and Articles & On-Page SEO in the Publisher run (25 items). Performance & CWV waits for the PageSpeed runs, which a separate session is collecting.

## What this batch used

Nothing was fetched. No paid or free call went out. Every answer reads files already saved in this Project:

- the DataForSEO crawl fetched on 2026-11-07, in `deliverables/crawl/2026-11-07/`: page records (titles, descriptions, Open Graph tags, image checks), content parsing (tables) and the www supplement's 600,908 internal link records;
- the www supplement's saved instant-page records, for where capitalised link addresses end up and for three pages the main crawl did not reach;
- the www and online home page source, fetched on 2026-11-07, in `deliverables/fetch/`;
- the accepted [[Projects/Active/Stevens online presence audit/deliverables/seo-health-audit|SEO health audit]] and its `deliverables/seo-audit-data/metrics.json`;
- the accepted [[Projects/Active/Stevens online presence audit/deliverables/checklists/technical-seo-batch-01|Technical SEO batch 01]] and its `technical-seo-batch-01-data/metrics.json`.

So every new citation below is [RAW] under GL-007, and conclusions drawn from it are marked [INFER]. The earlier text kept on Publisher OP-03 keeps its own [FETCH] label.

Locators:

- **P** is `deliverables/checklists/on-page-seo-batch-02-data/metrics.json`. `deliverables/checklists/on-page-seo-batch-02-data/analyze.py` computes it from the saved files with no network access. Rerun it from the vault root with `python3 -I "Projects/Active/Stevens online presence audit/deliverables/checklists/on-page-seo-batch-02-data/analyze.py"`. P lists every file it read, with its SHA-256, under `sources`.
- **T** is `deliverables/checklists/technical-seo-batch-01-data/metrics.json`, from Technical SEO batch 01.
- **M** is `deliverables/seo-audit-data/metrics.json`, from the accepted SEO health audit.

A locator such as `P titles.news.duplicate_titles` is a JSON path in that file.

Limits of the saved evidence:

- The www crawl stopped at its 6,000-page cap. The supplement read the further www pages those pages link to.
- The crawl ran without JavaScript.
- DataForSEO's content parsing keeps each page's main text and tables. It does not keep bylines, visible dates, lists or image markup, and no raw page source is saved except for the two home pages and two not-found pages.
- Search Console, URL Inspection, the Rich Results Test, Meta's Sharing Debugger, browser DevTools, Stevens' CMS and its editorial, author, media and licence records are not available. They are no data.

## Which Stevens pages stood for each page type

The checklists speak of offer pages, use-case pages, case studies, articles and evergreen guides. Stevens' sites do not label pages that way, so this batch mapped them as follows. Each mapping is [INFER]:

- **Offer pages** (B2B Lead Gen run): the 215 www pages under `/program/`, one per degree or certificate, and the 12 online.stevens.edu pages at `/online-masters-<name>/`, `/online-mba/` and `/certificates/<name>/` (P `groups`, `online_offer_urls`).
  - Left out: /programs/masters/ and /programs/ai-upskilling/, which introduce several programs at once, and /high-school/intro-to-applied-ai/, a pre-college course.
  - The www supplement found one more live program page, /program/finance-major (P `supplement_only_pages.program`). It is named where it matters but not counted in the 215.
- **Proof pages** (B2B OP-23): news stories under `/news/` and faculty profiles under `/profile/`, the closest Stevens has.
- **Use-case, comparison and case-study pages**: no Stevens page type matches. For B2B OP-13, whose test covers offer and use-case addresses, the offer pages are therefore the whole set. Where another item needs these page types, that part is no data.
- **Articles** (Publisher run): the 2,441 www pages under `/news/` that answered 200 in the main crawl, the same set as Technical SEO batch 01 (P `groups.news`). The www supplement found 2 more live article pages (P `supplement_only_pages.news`). They are named where it matters but not counted in the 2,441.
- **Evergreen guides** (Publisher OP-12 and OP-25): not identified. The online.stevens.edu blog is the nearest candidate, so both items were left as they were.

## What the saved evidence shows, in plain words

- **Titles.**
  - Every crawled page has a title (M `hosts.www.titles.missing` and `hosts.online.titles.missing` are 0), but titles repeat. The crawler's duplicate-title report finds 146 titles shared by 356 www pages, and the online home page shares its title with /tuition-outcomes/. [RAW] M `hosts.www.duplicate_title_groups`, `hosts.online.duplicate_title_groups`.
  - Among the news articles, 9 titles are shared by 27 pages. 10 articles carry the School of Business section title instead of their own headline. Some stories exist at two or three addresses, such as /news/stevens-summer-code-program-supports-wellbeing-veterans and the same address ending -0 and -0-1. [RAW] P `titles.news.duplicate_titles`.
  - No program title has a year in it. 228 news titles do, and 7 name a calendar day, such as "International Women in Engineering Day is Today, June 23". On online.stevens.edu, one guide is still titled "... in 2024". [RAW] P `titles`.
- **Meta descriptions.**
  - 4 of the 215 program pages have none, and two pairs of program pages share one. All 12 online offer pages have their own. [RAW] P `descriptions.program`, `descriptions.online_offer`.
  - 232 of the 2,441 news articles have none. 10 articles reuse the School of Business section line. 16 are under 40 characters, such as "PFAS" and "XR Lab SEO". None is cut off with an ellipsis. [RAW] P `descriptions.news`.
- **Sharing previews.**
  - None of the 215 program pages has an og:image tag, so a shared program page shows no chosen picture. [RAW] P `open_graph.program`. [INFER]
  - 2,379 of the 2,441 news articles have one, declared 1200 x 630, and all 12 online offer pages have one. [RAW] P `open_graph.news`, `open_graph.online_offer`.
- **Favicon.** The www home page declares its two rel="icon" files at 32 x 32 and 16 x 16 pixels, below the 48 x 48 Google recommends, and an apple-touch-icon at 180 x 180. online.stevens.edu uses an SVG rel="icon". The icon files themselves were not opened. [RAW] P `favicon`.
- **Web addresses.**
  - Program, online offer and news addresses use words, not ID numbers. None of the offer addresses has a date in it. [RAW] P `urls`.
  - 4 www page addresses use underscores, such as /admissions/scotus_ruling.
  - Internal links point to 71 addresses written with capital letters, in 93 link records. 14 of them are capitalised copies of real lowercase pages, such as /program/Financial-Technology-And-Analytics-Masters-Degree. [RAW] P `internal_links.uppercase_target_paths`.
  - Where those addresses lead, from saved files:
    - 11 answered a 308 redirect in the main crawl;
    - in the www supplement, 7 were lowercased to a page that answered 200, and 17 forwarded to another page that answered 200, some of them to a people-search results page, such as /profile/1%20Castle%20Point%20on%20Hudson;
    - 30 were lowercased and then answered 404, and 2 forwarded to a missing page;
    - 4 have no saved record.

    [RAW] P `internal_links.uppercase_target_paths.outcomes_by_url`. [INFER] The server lowercases or forwards capitalised addresses. 24 of the 71 end on a page that answers 200, 32 end on a missing page, and where the 11 main-crawl 308 redirects lead is not saved. Most of the 32 are malformed links rather than simple case mistakes: email addresses written as paths, web addresses missing https://, or leftover Word tooltip code, as the supplement's records for them show.
- **Images.** The crawler flags at least one image with no alt text on 77 program pages, all 12 online offer pages and 315 news articles. Whether those images are meaningful is no data. [RAW] P `images_without_alt`.
- **Tables.** Tables appear on 33 program pages and 7 news articles. On 8 of those program pages and 4 of those articles no cell is marked as a header. [RAW] P `tables`. [INFER] The parser's header flag reflects `th` header-cell markup.
- **Links.**
  - 32 program pages use exactly "Read More" or "Learn More" as link text, 51 links in all, mostly pointing to news stories. Another 50 links read "available here". [RAW] P `internal_links.program_pages`.
  - 2,363 of the 2,441 news articles link to a category view of the news listing. [RAW] P `internal_links.news_articles`.

## How the answers are recorded

Every recorded item was set with `checklist-run.py set`. The checker is the SEO role, `seo`, and the checked date is 2026-11-07, the date of the saved evidence, as in batch 01.

- **Done** means saved evidence covered every part of the item's "How to check".
- **In progress** means part of the check was answered from saved evidence. The rest needs a source that is no data here, and each item's evidence names it.
- **To do / Bad** means the saved evidence already shows the item fails on most of the pages it covers. B2B OP-14 is the one such item: 215 of the 227 offer pages have no og:image.

On Publisher OP-03, answered before this batch, the earlier evidence text is kept word for word. The new evidence follows it, starting "The text above was recorded by the strategy role on 2026-11-07. Added on 2026-11-08 UTC". Its status and evaluation are unchanged. Its checker now reads `seo`, the role that added to it.

No item was marked Not relevant.

Totals: 22 of the 49 items were recorded, 11 in each run. 27 were left as they were, because saved evidence cannot answer any part of them.

## B2B Lead Gen run: all 24 B2B Pages & On-Page SEO items

| Item | Level | Before | After | Evidence locator | Still no data |
|---|---|---|---|---|---|
| OP-01 Map buyer questions to one page each | Essential | To do / Not checked | To do / Not checked | left as it is | sales-call and inquiry questions; Search Console queries |
| OP-02 Keyword research from first-party data | Growth | To do / Not checked | To do / Not checked | left as it is | Search Console queries; Keyword Planner |
| OP-03 Prioritise demand topics | Growth | To do / Not checked | To do / Not checked | left as it is | Search Console impressions and position; Stevens' topic scoring |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/make-titles-unique-for-each-page-and-each-language-version\|OP-04]] Unique titles | Essential | To do / Not checked | In progress / Can be improved | M hosts.www.duplicate_title_groups, hosts.online.duplicate_title_groups; P titles.news.duplicate_titles; T content_language_main_topic_blocks | pages beyond the crawl cap |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/avoid-dates-in-titles-unless-the-content-is-genuinely-time-sensitive-and\|OP-05]] Dates in titles only when current | Growth | To do / Not checked | In progress / Can be improved | P titles.www_html.with_year_by_section, titles.program, titles.online_offer, titles.online_html.with_year_list | reading each dated page |
| OP-06 Test title changes against CTR | Growth | To do / Not checked | To do / Not checked | left as it is | Search Console Performance; Stevens' change log |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/write-benefit-driven-readable-meta-descriptions-for-example-we-repair-st\|OP-07]] Own, readable offer descriptions | Growth | To do / Not checked | In progress / Can be improved | P descriptions.program, descriptions.online_offer | reading each description's opening words |
| OP-08 An evaluation detail in offer descriptions | Growth | To do / Not checked | To do / Not checked | left as it is | reading each offer description against its page |
| OP-09 Dates in descriptions only with real changes | Advanced | To do / Not checked | To do / Not checked | left as it is | Stevens' CMS revision history |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/provide-a-square-favicon-of-at-least-48-x-48-px-in-a-google-supported-fo\|OP-10]] Square favicon larger than 48 px | Advanced | To do / Not checked | In progress / Can be improved | P favicon.www.icon_link_tags, favicon.online.icon_link_tags | the icon files; URL history |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/use-the-service-or-topic-words-in-the-url-path-where-natural-without-exp\|OP-11]] Topic words in URLs, no keyword renames | Advanced | To do / Not checked | In progress / Good | P urls.program.slug_without_a_word, urls.online_offer.slug_without_a_word | Stevens' URL change records |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/separate-words-in-urls-with-hyphens-not-underscores-and-keep-all-letters\|OP-12]] Hyphens and one letter case in URLs | Growth | To do / Not checked | In progress / Can be improved | P urls.www_html, urls.online_html, internal_links.uppercase_target_paths (outcomes_by_url) | pages beyond the crawl cap; 4 capitalised addresses with no saved record |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/avoid-dates-in-urls-for-evergreen-service-and-location-pages\|OP-13]] No dates in evergreen offer URLs | Growth | To do / Not checked | Done / Good | P urls.program.date_in_path, urls.online_offer.date_in_path, supplement_only_pages.program; T crawl.www.sitemap.not_reached, crawl.online.sitemap.urls_reached_by_crawl | nothing |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/add-og-title-og-description-and-an-og-image-of-at-least-1200-x-630-px-1\|OP-14]] Open Graph tags on shared pages | Advanced | To do / Not checked | To do / Bad | P open_graph.program, open_graph.online_offer | Sharing Debugger; online image size |
| OP-15 Mobile and desktop carry the same content | Growth | To do / Not checked | To do / Not checked | left as it is | URL Inspection (smartphone) |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/present-comparable-data-prices-materials-service-tiers-in-real-html-tabl\|OP-16]] Comparison tables as HTML tables | Advanced | To do / Not checked | In progress / Can be improved | P tables.program | page source of program pages |
| OP-17 Steps in ol lists, options in ul lists | Advanced | To do / Not checked | To do / Not checked | left as it is | page source of offer pages |
| OP-18 Offer and buyer question in H1 and opening | Growth | To do / Not checked | To do / Not checked | left as it is | reading each offer page |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/write-short-descriptive-alt-text-for-meaningful-images-job-photos-team-b\|OP-19]] Alt text on meaningful images | Growth | To do / Not checked | In progress / Can be improved | P images_without_alt.program, images_without_alt.online_offer | which images are meaningful; alt text itself |
| OP-20 Visible dates match Article markup | Growth | To do / Not checked | To do / Not checked | left as it is | article source; Rich Results Test |
| OP-21 Named author with a bio link | Growth | To do / Not checked | To do / Not checked | left as it is | visible bylines; article source |
| OP-22 img elements, not CSS backgrounds | Advanced | To do / Not checked | To do / Not checked | left as it is | browser DevTools or page source |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/link-every-service-page-to-its-relevant-location-pages-and-back-with-des\|OP-23]] Offer pages link to proof with descriptive anchors | Growth | To do / Not checked | In progress / Can be improved | P internal_links.program_pages (generic_anchor_texts, anchor_texts_containing_a_generic_phrase) | which pages are use-case or comparison pages |
| OP-24 Redirect map before a migration | Essential | To do / Not checked | To do / Not checked | left as it is | no migration known; Stevens' old-URL list |

## Publisher run: all 25 Articles & On-Page SEO items

| Item | Level | Before | After | Evidence locator | Still no data |
|---|---|---|---|---|---|
| OP-01 Map searches by beat and reader question | Growth | To do / Not checked | To do / Not checked | left as it is | Stevens' beat map; Search Console queries |
| OP-02 Breaking and evergreen queries kept apart | Growth | To do / Not checked | To do / Not checked | left as it is | Stevens' query map |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/make-titles-unique-for-each-page-and-each-language-version\|OP-03]] Unique titles | Essential | In progress / Can be improved | In progress / Can be improved | earlier crawl evidence kept; P titles.news.duplicate_titles; T content_language_main_topic_blocks | pages beyond the crawl cap |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/avoid-dates-in-titles-unless-the-content-is-genuinely-time-sensitive-and\|OP-04]] No dates or times in news titles | Growth | To do / Not checked | In progress / Can be improved | P titles.news.with_year, titles.news.with_month_and_day_or_clock_time, titles.online_html.with_year_list | article dates, to pick the last 30 days |
| OP-05 Test title changes and record results | Growth | To do / Not checked | To do / Not checked | left as it is | Search Console Performance; Stevens' title log |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/write-benefit-driven-readable-meta-descriptions-for-example-we-repair-st\|OP-06]] Story-specific previews | Growth | To do / Not checked | In progress / Can be improved | P descriptions.news.missing, descriptions.news.duplicates | article dates, to pick the 20 most recent |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/put-the-most-important-information-in-the-first-150-or-so-characters-of\|OP-07]] Main detail early, no fixed-length cut | Growth | To do / Not checked | In progress / Can be improved | P descriptions.news.length_chars, ending_in_ellipsis, under_40_chars | reading the 20 most recent descriptions |
| OP-08 Season or year in previews only when needed | Advanced | To do / Not checked | To do / Not checked | left as it is | Stevens' CMS search; reading each match |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/provide-a-square-favicon-of-at-least-48-x-48-px-in-a-google-supported-fo\|OP-09]] One current favicon meeting Google's rules | Advanced | To do / Not checked | In progress / Can be improved | P favicon.www.icon_link_tags, favicon.online.icon_link_tags | URL Inspection; the icon file; URL history |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/use-the-service-or-topic-words-in-the-url-path-where-natural-without-exp\|OP-10]] Topic words in article URLs | Advanced | To do / Not checked | Done / Can be improved | P urls.news.slug_without_a_word, urls.news.slug_without_hyphen, supplement_only_pages.news | nothing |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/separate-words-in-urls-with-hyphens-not-underscores-and-keep-all-letters\|OP-11]] Hyphens and one letter case in article URLs | Growth | To do / Not checked | Done / Can be improved | P urls.news, urls.www_html.urls_differing_only_by_case, internal_links.uppercase_target_paths.case_variants_of_crawled_pages, outcome_examples | nothing |
| OP-12 Stable, undated evergreen guide URLs | Growth | To do / Not checked | To do / Not checked | left as it is | which pages are evergreen guides; their original addresses |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/add-og-title-og-description-and-an-og-image-of-at-least-1200-x-630-px-1\|OP-13]] Open Graph tags and cleared image | Advanced | To do / Not checked | In progress / Can be improved | P open_graph.news | Sharing Debugger; image licences |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/present-comparable-data-prices-materials-service-tiers-in-real-html-tabl\|OP-14]] Data tables with th cells and a source label | Advanced | To do / Not checked | In progress / Can be improved | P tables.news | article source; source labels |
| OP-15 Steps in ol lists, options in ul lists | Advanced | To do / Not checked | To do / Not checked | left as it is | source of how-to articles |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/write-short-descriptive-alt-text-for-meaningful-images-job-photos-team-b\|OP-16]] Alt text on editorial images | Growth | To do / Not checked | In progress / Can be improved | P images_without_alt.news | which images are meaningful; a 10-article spot check |
| OP-17 Visible dates match Article markup | Growth | To do / Not checked | To do / Not checked | left as it is | article source; Rich Results Test |
| OP-18 Original evidence in commissioned explainers | Growth | To do / Not checked | To do / Not checked | left as it is | Stevens' assignment briefs |
| OP-19 Accurate bylines | Growth | To do / Not checked | To do / Not checked | left as it is | visible bylines; Stevens' author register |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/publisher-op-25-link-a-story-to-its-relevant-author-and-beat-pages\|OP-20]] Byline and topic hub links | Growth | To do / Not checked | In progress / Can be improved | P internal_links.news_articles | byline links; whether each hub lists the story |
| OP-21 img elements for editorial images | Advanced | To do / Not checked | To do / Not checked | left as it is | page source or a crawler image report |
| OP-22 Caption, credit, alt and licence tied to the image | Growth | To do / Not checked | To do / Not checked | left as it is | Stevens' media and licence records |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/before-any-redesign-or-migration-map-every-old-url-to-its-closest-new-eq\|OP-23]] Redirect map for retired article URLs | Essential | To do / Not checked | To do / Not checked | left as it is | no migration known; Stevens' old-URL list |
| OP-24 Mobile and desktop carry the same facts | Growth | To do / Not checked | To do / Not checked | left as it is | URL Inspection rendered HTML |
| OP-25 Review evergreen guides when sources change | Growth | To do / Not checked | To do / Not checked | left as it is | Stevens' source watchlist and version logs |

## Left as they were: 27 items

This batch answered no part of these, so they keep To do / Not checked:

- **They need Search Console:**
  - B2B OP-01, OP-02, OP-03 and OP-06;
  - Publisher OP-01 and OP-05.

  B2B OP-01 is Essential.
- **They need URL Inspection of the smartphone version:** B2B OP-15 and Publisher OP-24.
- **They need the page source, a Rich Results Test or a browser:**
  - B2B OP-17, OP-20 and OP-22;
  - Publisher OP-15, OP-17 and OP-21.

  These cover lists, published and updated dates, and image markup. Content parsing keeps none of these.
- **They need someone to read each page:** B2B OP-08 and OP-18. The descriptions and parsed text are saved, but both items ask for a reading judgement this batch did not make: whether an evaluation detail, the offer and the buyer question appear in plain words.
- **They need bylines, which content parsing drops:** B2B OP-21 and Publisher OP-19.
- **They need Stevens' internal records:**
  - B2B OP-09: the CMS revision history;
  - Publisher OP-02: a query map;
  - Publisher OP-08: a CMS search;
  - Publisher OP-18: assignment briefs;
  - Publisher OP-22: the media and licence records;
  - Publisher OP-25: the source watchlist and version logs.
- **No evergreen guide set was identified:** Publisher OP-12.
- **No migration is known:**
  - B2B OP-24 (Essential) and Publisher OP-23 (Essential) ask for a redirect map before a redesign or migration;
  - how Stevens' current redirects behave is already recorded on B2B TS-30 and Publisher TS-30 in batch 01.

## Progress now, from the runs after the last refresh

- **B2B Lead Gen run page:** 3 of 287 items done (1%), 56 open Essentials, 30 open legal-risk items.
- **B2B Lead Gen dashboard:**
  - total: 287 items, 3 done, 26 in progress, 1% done, 56 open Essentials, 30 open legal-risk items, top open priority 185;
  - B2B Pages & On-Page SEO: 24 items, 1 done, 9 in progress, 4% done, 3 open Essentials.
- **Publisher run page:** 4 of 304 items done (1%), 38 open Essentials, 26 open legal-risk items.
- **Publisher dashboard:**
  - total: 304 items, 4 done, 27 in progress, 1% done, 38 open Essentials, 26 open legal-risk items, top open priority 185;
  - Articles & On-Page SEO: 25 items, 2 done, 9 in progress, 8% done, 2 open Essentials.

Before this batch, the totals were 2 done and 17 in progress for B2B Lead Gen, and 2 done and 19 in progress for Publisher, as reported at the close of batch 01.

## What would answer the rest

- **Search Console for stevens.edu, from Stevens.**
  - Its query and page reports would settle the keyword, title-testing and query-mapping items: B2B OP-01, OP-02, OP-03 and OP-06, and Publisher OP-01 and OP-05.
  - Its URL Inspection would settle the mobile-parity items, B2B OP-15 and Publisher OP-24, and the URL Inspection part of Publisher OP-09.
- **Raw source of a few pages**: one program page, one news article with a table, and one how-to style page.
  - This would answer part of B2B OP-16, OP-17, OP-20, OP-21 and OP-22, and Publisher OP-14, OP-15, OP-17, OP-19 and OP-21: the lists, tables, visible dates, bylines and image markup.
  - The dated items also need the Rich Results Test, and Publisher OP-19 also needs Stevens' author register.
  - Fetching the pages would be new public requests, so it needs your approval before it is done. This overlaps the four pages proposed after batch 01.
- **Opening the two favicon files** would answer the size, shape and format part of B2B OP-10 and Publisher OP-09. Whether the icon URL has stayed stable still needs Stevens' records. These would also be public requests that need your approval.
- **A reading pass over saved text**, needing no new evidence, only time. It can be a later batch if you want it. It would cover:
  - B2B OP-05: the 438 www and 4 online titles with a year, checked against their pages;
  - B2B OP-07 and OP-08: the 227 offer descriptions;
  - B2B OP-18: the offer pages' H1, opening paragraph and subheadings.

  Use-case pages stay no data.
- **Stevens' own records**: the CMS history, the media and licence records, an author register, and any redirect map for a planned redesign. These are needed for the rest.
