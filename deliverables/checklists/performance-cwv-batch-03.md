# Performance & CWV checklist batch 03: Stevens

Task: [[Projects/Active/Stevens online presence audit/_tasks/checklist-website-batch-03-performance-cwv|Checklist website batch 03 Performance CWV]]
Assignment: [[AI Team/Sessions/assignments/2026-11-08t153111z-stevens-checklist-performance-cwv-seo-01|2026-11-08t153111z-stevens-checklist-performance-cwv-seo-01]]
Follows: [[Projects/Active/Stevens online presence audit/deliverables/checklists/on-page-seo-batch-02|On-page SEO checklist batch 02]], accepted on 2026-11-08. You asked on 2026-11-08 to start this batch from the saved PageSpeed and Lighthouse files as soon as batch 02 closed. It covers Performance & CWV in the B2B Lead Gen run (18 items) and the Publisher run (19 items).

## What this batch used

Nothing was fetched. No paid or free call went out. Every answer reads files already saved in this Project:

- the 22 PageSpeed Insights responses fetched with your key on 2026-11-08, in `deliverables/agent-readiness/raw/psi-key/`, logged in `deliverables/agent-readiness/run-log.json`. They cover 11 approved URLs, each run on mobile and desktop with Lighthouse 13.6.0. A separate session, still open, collected them. This batch only reads the files and does not cite that session's review, which you have not yet accepted;
- the 2026-11-07 crawl's page records, for the server name;
- the saved www and online home page source, fetched 2026-11-07, for platform markers and image preload links.

So every citation below is [RAW] under GL-007, and conclusions drawn from it are marked [INFER]. The earlier text kept on B2B PF-05 keeps its own [FETCH] label.

Locator: **Q** is `deliverables/checklists/performance-cwv-batch-03-data/metrics.json`. `deliverables/checklists/performance-cwv-batch-03-data/analyze.py` computes it from the saved files with no network access. Rerun it from the vault root with `python3 -I -B "Projects/Active/Stevens online presence audit/deliverables/checklists/performance-cwv-batch-03-data/analyze.py"`. Q lists every file it read, with its SHA-256, under `sources`. Each run's entry records whether its file still matches the hash in the run log (`matches_log_sha256`; all 22 do). A run is named by its URL number and strategy, for example `runs.01-mobile`.

Three kinds of figure are kept apart:

- **Lab**: one Lighthouse load, run by PageSpeed with Google's throttling. It shows what blocks a page, not what visitors feel. The mobile lab figures are much slower than the field figures.
- **URL field data**: real Chrome visitors to that exact URL over the previous 28 days, at the 75th percentile. Only three of the 11 URLs have it: the www home page, the program finder and the admissions campus-visit page.
- **Origin field data**: the same measure for every page on a host. PageSpeed shows it when a URL has too few visitors of its own. Origin data covers all pages of the host, news articles included.

Limits of the saved evidence:

- No news article, archive, paywall, subscription or case-study page was among the 11 URLs. So most Publisher items, which test an article, are no data.
- Search Console, Chrome DevTools tests (back/forward cache, network headers, viewport), WebPageTest, and Stevens' CMS and tag manager lists are not available. They are no data.

## Which tested URLs stood for each template

Each mapping is [INFER]:

- **Home**: https://www.stevens.edu/ (run 01) and https://online.stevens.edu/ (02).
- **Offer**: https://www.stevens.edu/program/computer-science-masters (05) and https://online.stevens.edu/online-masters-computer-science-mscs/ (07).
- **Inquiry**:
  - the four request-information pages: www /admission-aid/request-information (08), /request-undergraduate-info (09), /request-graduate-info (10) and online /request-information/ (11);
  - the admissions campus-visit sign-up page (03).
- **Listings**: the www program finder (04) and online explore-programs (06). The checklists have no listing template; these two inform the site-wide items only.
- **Case study, article, archive, paywall, subscription**: none tested.

## What the saved evidence shows, in plain words

- **Real visitors on phones wait too long after tapping.**
  - Interaction to Next Paint (INP) should be 200 ms or less at the 75th percentile. On mobile it is 302 ms across www.stevens.edu and 238 ms across online.stevens.edu. [RAW] Q `origin_field`.
  - The program finder is worst, at 572 ms on mobile and 405 ms on desktop. The www home page is at 293 ms on mobile. [RAW] Q `runs.04-mobile.url_field`, `runs.01-mobile.url_field`.
  - Loading speed (LCP) passes for real visitors on every host. Mobile layout shift (CLS) passes on every origin. [RAW] Q `origin_field`.
- **Some pages jump while loading.**
  - Real visitors see a layout shift of 0.42 on mobile and 0.32 on desktop on the campus-visit page. On desktop, the online and admissions origins show 0.14 and 0.21. The target is 0.1. [RAW] Q `runs.03-mobile.url_field`, `origin_field`.
  - In the lab, the undergraduate and graduate request-information forms shift by 0.343 and 0.519 on mobile. [RAW] Q `rollup.lab_cls_over_0_1`.
  - Several pages have images without width and height. [RAW] Q `rollup.unsized_images_listed`.
- **The www home page's main image is set to load late on phones.**
  - On mobile, the largest image, a student success story, has loading="lazy", no high-priority hint, and no preload link in the saved home page source.
  - On desktop the home page's largest image is preloaded.
  - The www offer page and /admission-aid/request-information load their main image without the hint. Whether they preload it is no data. The other two www request forms have text as their main element.
  - The online pages whose main element is an image (explore-programs, the MSCS offer page and request-information) have the hint.

  [RAW] Q `rollup.lcp_img_lazy`, `rollup.lcp_img_without_fetchpriority`, `home_lcp_preloaded`.
- **Images are heavier than needed.**
  - Lighthouse estimates 3.3 MB of savings on the www home page and 4.4 MB on the online home page, on mobile.
  - Many images are larger than their displayed size, and some are JPEG or PNG rather than WebP.

  [RAW] Q `runs.<run>.image_delivery`, `rollup.image_mime_types`.
- **Third-party tags are the heaviest code.**
  - Google Tag Manager takes 0.8 to 1.8 s of main-thread time on each tested page that loads it, which is every page except the campus-visit page. Facebook and TikTok load on www. learnwise.ai loads about 2 MB on online.
  - The Slate (technolutions.net) form scripts block rendering on the online MSCS and request-information pages.

  [RAW] Q `runs.<run>.third_parties`, `runs.<run>.render_blocking.script_urls`. [INFER] This fits the slow INP.
- **Some things are already right.**
  - CSS and JavaScript are minified on every tested page. [RAW] Q `rollup.minify_savings`.
  - No tested page took a redirect hop. [RAW] Q `rollup.redirect_hops`.
  - No video player loaded during any of the 22 test loads; the home page shows only a YouTube thumbnail. [RAW] Q `rollup.video_player_requests`. [INFER] The player loads only after a click.
  - Fonts are WOFF2 except one WOFF file. [RAW] Q `rollup.font_mime_types`.
  - The www pages request 27 to 75 versioned code files each under /_next/static/, and Lighthouse lists none of them as cached too briefly. [RAW] Q `rollup.first_party_next_static_requests`, `rollup.cache_fingerprinted_listed`. [INFER] www caches them long enough.
- **What still needs fixing on online.stevens.edu caching.** Its versioned images (`?v=20261105`) are cached for only one day. [RAW] Q `runs.02-mobile.cache.listed_first_party_query_versioned`.
- **Server response.** Real-visitor time to first byte is 840 ms on mobile for www, just over web.dev's 0.8 s guide. It is 511 ms for online. Both sites are served through Cloudflare. [RAW] Q `origin_field`; crawl page records' `server` field.

## Your decision in this session

1. **WordPress items.** You chose "Mark Not relevant" for B2B PF-14 and Publisher PF-14, the WordPress page-caching items. The reason recorded on each is [INFER]: neither Stevens site runs on WordPress. The saved www home page source is a Next.js site, and neither home page source has any wp-content, wp-includes or wp-json reference (Q `platform_markers`).

## How the answers are recorded

Every recorded item was set with `checklist-run.py set`. The checker is the SEO role, `seo`, and the checked date is 2026-11-08, the date of the PageSpeed runs.

- **Done** means saved evidence covered every part of the item's "How to check".
- **In progress** means part of the check was answered from saved evidence. The rest is no data, and each item's evidence names it.
- **Evaluation Bad** is given in two cases:
  - where field data misses a Core Web Vitals threshold: B2B PF-02 and PF-18, and Publisher PF-02 and PF-19. The two Publisher items rest on the www origin as a whole, the only field data that covers articles, which is an inference;
  - on the two items about when the main image loads, B2B PF-01 and PF-15, because the home page's mobile main image is lazy-loaded and has no priority hint or preload.

  B2B PF-03 is To do / Bad on lab layout shift and unsized images, and also on the campus-visit page's field layout shift (see below).
- **Can be improved** is given where part of the item breaks the rule but neither Bad case applies.
  - On the image weight items, B2B PF-05, PF-06 and PF-07, images are larger or in an older format than needed, the home page's main images included. [INFER] That is a download cost, not a loading-order or field Core Web Vitals failure.
  - On PF-10, the www origin's mobile time to first byte (840 ms) is just over the 0.8 s guide. Time to first byte is not a Core Web Vital.
  - On the remaining items, only some pages or secondary files break the rule.
- **Good** is given where the saved evidence shows no break of the rule:
  - B2B PF-08, on the home page only, the one tested page known to show a video;
  - B2B PF-12, with no minify savings on any of the 22 runs.

  The two Not relevant items, B2B and Publisher PF-14, are explained under "Your decision in this session".
- **To do / Bad** means the saved evidence shows the item fails on most of the pages it covers. B2B PF-03 is the one such item. It fails on 7 of the 9 home, offer and inquiry URLs tested, through lab layout shift above 0.1 or images without width and height. Field layout shift on the campus-visit page, 0.42 on mobile, also misses the threshold.

On B2B PF-05, answered before this batch, the earlier evidence text is kept word for word. The new evidence follows it, starting "The text above was recorded by the strategy role on 2026-11-07. Added on 2026-11-08 UTC". Its status and evaluation are unchanged. Its checker now reads `seo`. Publisher PF-05 was left as it was, because no article was tested.

Totals: 19 of the 37 items were recorded, 16 in B2B Lead Gen and 3 in Publisher. That is 17 answered from evidence and 2 marked Not relevant. 18 were left as they were.

## Lab results per URL

Lab figures from one Lighthouse load each. Score is the performance score out of 100. [RAW] Q `runs.<run>.lab`, `runs.<run>.url_field_data_present`.

| Run | URL | Template | Mobile: score, LCP, CLS, TBT | Desktop: score, LCP, CLS, TBT | Field data shown |
|---|---|---|---|---|---|
| 01 | https://www.stevens.edu/ | home | 39, 20.9 s, 0, 950 ms | 68, 0.7 s, 0.018, 1461 ms | URL |
| 02 | https://online.stevens.edu/ | home | 30, 46.1 s, 0, 1539 ms | 38, 7.5 s, 0.001, 2755 ms | origin |
| 03 | https://undergradadmissions.stevens.edu/portal/campus-visit | inquiry | 62, 6.6 s, 0.044, 223 ms | 89, 1.2 s, 0.159, 4 ms | URL |
| 04 | https://www.stevens.edu/academics/program-finder | listing | 28, 15.9 s, 0, 1746 ms | 46, 2.1 s, 0, 3174 ms | URL |
| 05 | https://www.stevens.edu/program/computer-science-masters | offer | 37, 18.0 s, 0, 1223 ms | 77, 1.1 s, 0, 469 ms | origin |
| 06 | https://online.stevens.edu/explore-programs/ | listing | 29, 17.5 s, 0, 2242 ms | 69, 0.9 s, 0.001, 1309 ms | origin |
| 07 | https://online.stevens.edu/online-masters-computer-science-mscs/ | offer | 29, 20.5 s, 0, 1936 ms | 60, 1.9 s, 0.022, 1091 ms | origin |
| 08 | https://www.stevens.edu/admission-aid/request-information | inquiry | 41, 17.9 s, 0, 942 ms | 68, 1.2 s, 0.003, 1815 ms | origin |
| 09 | https://www.stevens.edu/admission-aid/undergraduate-admissions/request-undergraduate-info | inquiry | 35, 4.1 s, 0.343, 885 ms | 57, 0.8 s, 0.202, 1344 ms | origin |
| 10 | https://www.stevens.edu/admission-aid/graduate-admissions/request-graduate-info | inquiry | 12, 29.4 s, 0.519, 1886 ms | 65, 0.3 s, 0.113, 2490 ms | origin |
| 11 | https://online.stevens.edu/request-information/ | inquiry | 28, 15.8 s, 0, 2642 ms | 60, 1.9 s, 0.005, 1046 ms | origin |

## B2B Lead Gen run: all 18 Performance & CWV items

| Item | Level | Before | After | Evidence locator | Still no data |
|---|---|---|---|---|---|
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/identify-the-lcp-element-on-the-home-service-and-location-templates-and\|PF-01]] LCP element loads early | Growth | To do / Not checked | In progress / Bad | Q rollup.lcp_img_without_fetchpriority, lcp_img_lazy, lcp_not_img; home_lcp_preloaded; runs.<run>.lcp | preload on www offer and inquiry pages; a case-study template |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/keep-inp-under-200-ms-by-breaking-up-long-javascript-tasks-yielding-to-t\|PF-02]] INP 200 ms or less | Growth | To do / Not checked | In progress / Bad | Q origin_field, runs.01/03/04-<strategy>.url_field, rollup.url_field_data_present | Search Console report by page group |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/prevent-layout-shift-by-setting-width-and-height-on-images-and-iframes-a\|PF-03]] No layout shift | Growth | To do / Not checked | To do / Bad | Q rollup.lab_cls_over_0_1, unsized_images_listed; runs.03-mobile.url_field | reserved space for iframes and late banners |
| PF-04 No unload handlers, bfcache works | Advanced | To do / Not checked | To do / Not checked | left as it is | Chrome DevTools back/forward cache test |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/compress-images-and-videos-to-the-smallest-size-without-visible-quality\|PF-05]] Compressed images | Essential | To do / Can be improved | To do / Can be improved | earlier crawl evidence kept; Q runs.<run>.image_delivery, rollup.image_savings_listed | a case-study page |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/serve-photos-as-avif-or-webp-via-picture-element-or-an-image-cdn-with-a\|PF-06]] AVIF or WebP with JPEG fallback | Growth | To do / Not checked | In progress / Can be improved | Q rollup.image_mime_types, runs.<run>.images.jpeg_png_hosts, image_delivery.reasons | picture element or CDN fallback |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/serve-responsive-images-with-srcset-and-sizes-always-with-a-fallback-src\|PF-07]] Responsive images | Growth | To do / Not checked | In progress / Can be improved | Q runs.<run>.image_delivery.reasons, runs.01-mobile.lcp.element_snippet | every img's attributes in page source |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/host-videos-on-youtube-vimeo-or-a-video-cdn-and-embed-them-with-a-click\|PF-08]] Click-to-load video | Growth | To do / Not checked | In progress / Good | Q rollup.video_player_requests, runs.01-mobile.images | whether offer pages carry video; video box size |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/remove-render-blocking-css-and-synchronous-head-scripts-avoid-redirect-h\|PF-09]] No render-blocking scripts or redirect hops | Growth | To do / Not checked | In progress / Can be improved | Q rollup.redirect_hops, render_blocking_scripts; runs.<run>.render_blocking, lcp.discovery_checklist | a case-study template |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/serve-the-site-and-assets-from-a-cdn-or-host-close-to-your-customers\|PF-10]] CDN or nearby host | Growth | To do / Not checked | In progress / Can be improved | Q origin_field.<host>.<strategy>.metrics.EXPERIMENTAL_TIME_TO_FIRST_BYTE, runs.01-mobile.url_field; crawl page records' server field | WebPageTest from buyer markets |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/set-long-lived-cache-control-on-fingerprinted-static-assets-and-keep-pag\|PF-11]] Long cache on versioned files | Growth | To do / Not checked | In progress / Can be improved | Q rollup.first_party_next_static_requests, cache_fingerprinted_listed; runs.<run>.cache | full response headers |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/minify-html-css-and-javascript\|PF-12]] Minified CSS and JavaScript | Advanced | To do / Not checked | Done / Good | Q rollup.minify_savings, runs.<run>.minify | nothing |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/audit-and-remove-unused-scripts-styles-plugins-and-third-party-tags-chat\|PF-13]] Unused and third-party tags removed or deferred | Growth | To do / Not checked | In progress / Can be improved | Q runs.<run>.third_parties, render_blocking.script_urls | CMS and tag manager list with owners |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/on-wordpress-install-and-configure-one-reputable-caching-plugin-page-cac\|PF-14]] WordPress page caching plugin | Growth | To do / Not checked | To do / Not relevant | Q platform_markers | not relevant |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/lazy-load-only-below-the-fold-images-and-iframes-never-the-hero-or-lcp-i\|PF-15]] Lazy-load only below the fold | Growth | To do / Not checked | In progress / Bad | Q rollup.lcp_img_lazy, runs.<run>.lcp | below-the-fold markup in page source |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/serve-web-fonts-as-woff2-only-subset-them-and-set-an-appropriate-font-di\|PF-16]] WOFF2 fonts with font-display | Advanced | To do / Not checked | In progress / Can be improved | Q rollup.font_mime_types, font_display_items; runs.09-mobile.fonts.urls | the @font-face rules |
| PF-17 Only used font weights | Growth | To do / Not checked | To do / Not checked | left as it is | which downloaded fonts the page uses |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/monitor-field-core-web-vitals-monthly-in-the-search-console-core-web-vit\|PF-18]] Monthly field Core Web Vitals check | Essential | To do / Not checked | In progress / Bad | Q origin_field, runs.<run>.url_field | Search Console report; monthly log |

## Publisher run: all 19 Performance & CWV items

| Item | Level | Before | After | Evidence locator | Still no data |
|---|---|---|---|---|---|
| PF-01 LCP element loads early | Growth | To do / Not checked | To do / Not checked | left as it is | PageSpeed on an article, archive and paywall |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/keep-inp-under-200-ms-by-breaking-up-long-javascript-tasks-yielding-to-t\|PF-02]] INP 200 ms or less | Growth | To do / Not checked | In progress / Bad | Q origin_field | article and subscription page groups |
| PF-03 Space reserved for images, ads and banners | Growth | To do / Not checked | To do / Not checked | left as it is | a mobile article with ads and a consent notice |
| PF-04 No unload handlers, bfcache works | Advanced | To do / Not checked | To do / Not checked | left as it is | Chrome DevTools test on an article |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/compress-images-and-videos-to-the-smallest-size-without-visible-quality\|PF-05]] Compressed images | Essential | To do / Can be improved | To do / Can be improved | left as it is | Lighthouse on a mobile article |
| PF-06 AVIF or WebP with JPEG fallback | Growth | To do / Not checked | To do / Not checked | left as it is | DevTools on a mobile article |
| PF-07 Responsive article images | Growth | To do / Not checked | To do / Not checked | left as it is | an article's img tags and downloads |
| PF-08 Click-to-load article video | Growth | To do / Not checked | To do / Not checked | left as it is | a mobile article with video |
| PF-09 Render-blocking CSS and redirects on articles | Growth | To do / Not checked | To do / Not checked | left as it is | PageSpeed on a mobile article |
| PF-10 Article TTFB per reader market | Growth | To do / Not checked | To do / Not checked | left as it is | WebPageTest on an article |
| PF-11 Long cache on versioned files | Growth | To do / Not checked | To do / Not checked | left as it is | Lighthouse on an article |
| PF-12 Minified CSS and JavaScript | Advanced | To do / Not checked | To do / Not checked | left as it is | Lighthouse on an article |
| PF-13 Unneeded scripts removed, owners recorded | Growth | To do / Not checked | To do / Not checked | left as it is | tag manager list; DevTools on an article |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/on-wordpress-install-and-configure-one-reputable-caching-plugin-page-cac\|PF-14]] WordPress caching test | Growth | To do / Not checked | To do / Not relevant | Q platform_markers | not relevant |
| PF-15 Lazy-load only below the fold | Growth | To do / Not checked | To do / Not checked | left as it is | an article's LCP element |
| PF-16 WOFF2 fonts with font-display | Advanced | To do / Not checked | To do / Not checked | left as it is | DevTools on an article |
| PF-17 Only used font weights | Growth | To do / Not checked | To do / Not checked | left as it is | DevTools on article, archive and subscription pages |
| PF-18 Usable at 320 px | Growth | To do / Not checked | To do / Not checked | left as it is | a 320 px viewport test |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/monitor-field-core-web-vitals-monthly-in-the-search-console-core-web-vit\|PF-19]] Mobile field Core Web Vitals by template | Essential | To do / Not checked | In progress / Bad | Q origin_field | one URL per template; Search Console report |

## Left as they were: 18 items

This batch answered no part of these, so they keep their earlier state:

- **B2B Lead Gen:**
  - PF-04 needs Chrome DevTools' back/forward cache test;
  - PF-17 needs to know which downloaded font files each page actually uses. The saved runs list the files but not their use.
- **Publisher:** PF-01, PF-03 to PF-13, and PF-15 to PF-18. Each tests an article, archive, paywall or subscription page, and none was among the 11 URLs.
  - Publisher PF-05 keeps its earlier crawl evidence on image sizes and its status To do / Can be improved.
  - PF-18 also needs a 320-pixel viewport test.

## Progress now, from the runs after the last refresh

- **B2B Lead Gen run page:** 4 of 287 items done (1%), 56 open Essentials, 30 open legal-risk items.
- **B2B Lead Gen dashboard:**
  - total: 287 items, 4 done, 38 in progress, 1% done, 56 open Essentials, 30 open legal-risk items, top open priority 185;
  - Performance & CWV: 18 items, 1 done, 12 in progress, 6% done, 2 open Essentials.
- **Publisher run page:** 4 of 304 items done (1%), 38 open Essentials, 26 open legal-risk items.
- **Publisher dashboard:**
  - total: 304 items, 4 done, 29 in progress, 1% done, 38 open Essentials, 26 open legal-risk items, top open priority 185;
  - Performance & CWV: 19 items, 0 done, 2 in progress, 0% done, 2 open Essentials.

Before this batch, the totals were 3 done and 26 in progress for B2B Lead Gen, and 4 done and 27 in progress for Publisher, as reported at the close of batch 02. Not relevant items count as neither done nor open in these numbers.

## What would answer the rest

- **PageSpeed runs on a few more pages: a news article, the news listing and one case-study-like story.** These would answer most of the Publisher items and the case-study parts of the B2B items. They would be new calls with your key, so they need your approval before they are made.
- **Search Console's Core Web Vitals report for stevens.edu, from Stevens.** It would give field data by page group for B2B PF-02 and PF-18 and Publisher PF-02 and PF-19.
- **A short Chrome DevTools session** would cover the back/forward cache, response headers, image fallbacks, font use and a 320-pixel viewport: B2B PF-04, PF-06, PF-11, PF-16 and PF-17, and Publisher PF-04, PF-16, PF-17 and PF-18.
- **Stevens' tag manager list with owners** would finish B2B PF-13 and Publisher PF-13.
- **WebPageTest from Stevens' main applicant markets** would finish B2B PF-10 and Publisher PF-10.
