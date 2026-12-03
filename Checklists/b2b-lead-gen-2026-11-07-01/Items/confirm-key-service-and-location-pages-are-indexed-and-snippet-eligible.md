---
type: checklist-run-item
run: "[[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Run|Run]]"
item: "[[Workspaces/AI Marketing Hub/Checklists/Items/b2b-lead-gen/confirm-key-service-and-location-pages-are-indexed-and-snippet-eligible|AI-01]]"
edition_id: b2b-lead-gen
key: confirm-key-service-and-location-pages-are-indexed-and-snippet-eligible
workbook_status: To do
evaluation: Can be improved
evidence_state: partial
evidence: "[FETCH] The crawl's non-indexable list (Projects/Active/Stevens online presence audit/deliverables/crawl/2026-11-07/www/01089-non-indexable-0.json) names https://www.stevens.edu/school-business/unlock-ai-expertise-for-your-organization-tailored-programs-to-drive with reason meta_tag; the supplement record of that page (Projects/Active/Stevens online presence audit/deliverables/crawl/2026-11-07/www-supplement/pilot/000618-instant.json) has meta.follow false, and its saved text (www-supplement/pilot/000619-content.json, main_topic) is a School of Business offer to companies: 'A Strategic Opportunity for Business Leaders ... AI Graduate Certificate program'. [RAW] The same URL is listed in Stevens' sitemap (Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/003-sitemap.xml line 1026, accepted capture), so the block is likely accidental [INFER]. [FETCH] The same non-indexable list has 100 URLs with reason 'attribute'. 59 of them are HTML pages in the crawl (Projects/Active/Stevens online presence audit/deliverables/crawl/2026-11-07/www/01076-pages-0.json to 01082-pages-5000.json); all 59 have checks.is_link_relation_conflict true and 56 name themselves in their canonical tag, so the saved data does not show these pages as blocked from search [INFER]. [RAW] www.stevens.edu/robots.txt allows all crawlers (Projects/Active/Stevens online presence audit/deliverables/fetch/2026-11-07t104532z-stevens-online-presence-audit-website-01/002-robots.txt lines 2-3, accepted capture). Source: raw output of the approved DataForSEO crawl run of 2026-11-07 (finished 2026-11-07 19:41 local time, 2026-11-08T00:41Z), saved in Projects/Active/Stevens online presence audit/deliverables/crawl/2026-11-07/; the member has not reviewed or accepted this output. The text above was recorded by the strategy role on 2026-11-07. Added on 2026-11-08 UTC by the seo role from saved files only (Q = Projects/Active/Stevens online presence audit/deliverables/checklists/ai-search-agents-batch-04-data/metrics.json, computed 2026-11-08 by analyze.py beside it from saved files only, no network call). [RAW] All 22 PageSpeed runs of 2026-11-08 (11 URLs, mobile and desktop) pass Lighthouse's is-crawlable audit, so none of those pages is blocked from indexing by a robots meta tag, an X-Robots-Tag header or robots.txt; they include the offer pages /program/computer-science-masters and online /online-masters-computer-science-mscs/ (Q psi.<run>.is_crawlable, psi_rollup.is_crawlable_all_pass). The served HTML of those two offer pages, the admissions campus-visit page and the www and online home pages has no nosnippet, max-snippet or data-nosnippet; the www pages carry the robots meta tag 'index,follow' (Q served_html_snippet_directives). No X-Robots-Tag header appears in the saved headers of those offer pages, the campus-visit page, the www home page or a news article (Q headers). [INFER] The School of Business page named above is still the one key offer page found blocked. Missing: whether each key page is stored by Google (Search Console URL Inspection), no data; no case-study or use-case page was tested. Sources: Q = Projects/Active/Stevens online presence audit/deliverables/checklists/ai-search-agents-batch-04-data/metrics.json, computed 2026-11-08 by analyze.py beside it from saved files only, no network call; Projects/Active/Stevens online presence audit/deliverables/agent-readiness-review.md, accepted by the member on 2026-11-08, with its saved runs under Projects/Active/Stevens online presence audit/deliverables/agent-readiness/ (run-log.json; raw/psi-key/ PageSpeed Insights, Lighthouse 13.6.0; raw/lighthouse/ local Lighthouse 13.4.1 Agentic Browsing; raw/robots/; raw/markdown/ served HTML and headers)."
checked_at: 2026-11-08
evaluator: seo
applicability_reason:
decision: open
client_notes: "Whether these pages are actually stored by Google: no data (needs Search Console). nosnippet: no data (the crawl does not report it). Corporate education pages such as /corporate-education and the /page-branding-landing/corporate-education-for-... pages are not on the non-indexable list."
updated: 2026-11-08
created: 2026-11-07
tags: []
---

# AI-01

[[Workspaces/AI Marketing Hub/Checklists/Items/b2b-lead-gen/confirm-key-service-and-location-pages-are-indexed-and-snippet-eligible|Catalog item]] | [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Run|Run]]

| Field | Value |
|---|---|
| Task | Confirm key offer, use-case and case study pages are indexed (stored by Google and able to appear in results) and snippet-eligible (allowed to show a text preview), with no accidental noindex or nosnippet tag or robots.txt block on Googlebot. |
| Status | To do |
| Evaluation | Can be improved |
| Priority | 127 |
| Priority bar | ██████ |

---
Generated by checklist-run.py from this run's item notes and the pinned Business Master Checklist catalog. Update this run with checklist-run.py set or refresh; do not edit by hand.

## Notes

