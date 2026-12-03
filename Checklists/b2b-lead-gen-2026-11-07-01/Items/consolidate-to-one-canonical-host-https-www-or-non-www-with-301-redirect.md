---
type: checklist-run-item
run: "[[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Run|Run]]"
item: "[[Workspaces/AI Marketing Hub/Checklists/Items/b2b-lead-gen/consolidate-to-one-canonical-host-https-www-or-non-www-with-301-redirect|TS-01]]"
edition_id: b2b-lead-gen
key: consolidate-to-one-canonical-host-https-www-or-non-www-with-301-redirect
workbook_status: In progress
evaluation: Can be improved
evidence_state: partial
evidence: "[FETCH] All 5,763 HTML pages that answered 200 on www.stevens.edu were served over https://www (Projects/Active/Stevens online presence audit/deliverables/crawl/2026-11-07/www/01076-pages-0.json to 01082-pages-5000.json, checks.is_https and is_www true on every one). All 13 http:// URLs the crawler found redirect to https: 11 with 301 to https://www, e.g. http://www.stevens.edu/ -> https://www.stevens.edu/, and 2 with 308 to a different host, https://web.stevens.edu/algebraic/... (www/01082-pages-5000.json). 891 of the 5,763 pages contain links to http:// URLs (checks.https_to_http_links). online.stevens.edu: 120 of 120 HTML pages on https, 1 page with http links (online/06886-pages-0.json). [FETCH] Canonical tags (meta.canonical): 5,703 of 5,763 pages point to themselves with an absolute https://www URL; 29 query-string URLs point to the URL without the query (e.g. /directory?letter=a -> /directory); 23 point to another page (e.g. /page-basic/federal-programs -> /admission-aid/tuition-financial-aid/federal-programs); 8 have none: the two inquiry forms /admission-aid/graduate-admissions/request-graduate-info and /admission-aid/undergraduate-admissions/request-undergraduate-info, /schedule-a-group-visit, /slate-embed, /page-webform/grad-marketing-page-exceptional-awareness-form and three test forms /page-webform/test-1, /page-webform/test-intro and /page-webform/grad-marketing-test-form. Of 163 redirects, 47 use 307 (temporary), e.g. /about-stevens/rankings-and-recognition -> /page-branding-landing/rankings-recognition, rather than a permanent 301 or 308. Source: raw output of the approved DataForSEO crawl run of 2026-11-07 (finished 2026-11-07 19:41 local time, 2026-11-08T00:41Z), saved in Projects/Active/Stevens online presence audit/deliverables/crawl/2026-11-07/; the member has not reviewed or accepted this output. [FETCH] Bare host: http://stevens.edu/ answers 301 to https://stevens.edu/, which answers 302 (temporary) to https://www.stevens.edu/, which answers 200 (Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/002-bare-http.txt); https://stevens.edu/ answers 302 to https://www.stevens.edu/ (Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/003-bare-https.txt). So the non-www host forwards to www, but with a temporary 302 and, from http, in two steps instead of one 301. Lookups run 2026-11-08T02:32Z (2026-11-07 21:32 local time) on the member's approval of 2026-11-07; raw outputs saved in Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/. The text above was recorded by the strategy role on 2026-11-07. Added on 2026-11-08 UTC (the evening of 2026-11-07 local time) by the seo role from saved files only (T = Projects/Active/Stevens online presence audit/deliverables/checklists/technical-seo-batch-01-data/metrics.json, computed 2026-11-08 by analyze.py beside it from saved files only, no network call; M = Projects/Active/Stevens online presence audit/deliverables/seo-audit-data/metrics.json, from the accepted SEO health audit). [RAW] The www home page source declares the absolute self canonical https://www.stevens.edu/ (T home_html.www.canonical; Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/001-index.html (fetched 2026-11-07)). [RAW] All 2,441 crawled pages under /news/ name their own absolute URL as canonical (T crawl.www.news_articles). [RAW] DataForSEO's test_canonicalization check is false for www, online and undergradadmissions (M hosts.<host>.summary.domain_info_checks); [INFER] this fits the temporary 302 from stevens.edu to www. Missing: URL Inspection (the Google-selected canonical), no data."
checked_at: 2026-11-07
evaluator: seo
applicability_reason:
decision: open
client_notes: Duplicate copies under /page-basic/ and similar paths overlap with OP-03 duplicate titles in the Publisher run.
updated: 2026-11-08
created: 2026-11-07
tags: []
---

# TS-01

[[Workspaces/AI Marketing Hub/Checklists/Items/b2b-lead-gen/consolidate-to-one-canonical-host-https-www-or-non-www-with-301-redirect|Catalog item]] | [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Run|Run]]

| Field | Value |
|---|---|
| Task | Consolidate to one canonical host (https, www or non-www) with 301 redirects and a self-referencing absolute rel=canonical on every indexable page. |
| Status | In progress |
| Evaluation | Can be improved |
| Priority | 121 |
| Priority bar | ██████ |

---
Generated by checklist-run.py from this run's item notes and the pinned Business Master Checklist catalog. Update this run with checklist-run.py set or refresh; do not edit by hand.

## Notes

