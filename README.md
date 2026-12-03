# Stevens online presence audit

An outside audit of Stevens Institute of Technology's public websites, run between 7 and 10 November 2026 by Tiran Dagan with William Eiers, and extended on 3 December 2026 with a meeting deck. Stevens did not commission it. Three sites were covered: www.stevens.edu, online.stevens.edu and undergradadmissions.stevens.edu. The work had no traffic data and no internal access, and nothing here predicts rankings, traffic or enrollment.

This repository is the technical handover copy of the project folder from the working vault. Every report, every number behind it, and the raw files those numbers came from sit side by side. The member's own notes and correspondence, the marketing analysis, the earlier report versions and the vault's task records are not included.

## The leadership report

**[Stevens Website: Technical and AI Readiness Audit](deliverables/Leadership%20report/leadership-report-v3.md)**, version 3, sent to Michael Parente, Vice President for Information Technology and CIO, on 10 November 2026. Also as [Word](deliverables/Leadership%20report/leadership-report-v3.docx) and [PDF](deliverables/Leadership%20report/leadership-report-v3.pdf). Its executive summary stands alone, and its last section is the punch list of twenty fixes ranked by severity, each with owner, fix and check.

What it found, in its own order:

- The six key pages tested offer AI agents no tools, and the five standard files that announce AI services were not found on any of the three sites.
- Google's new Agentic Browsing checks in Lighthouse gave mixed results. They are experimental. Four of six pages passed every check that counted, and two request forms did not.
- On regional questions, ChatGPT named Stevens in 20 of 20 answers but linked past the home page in only 2 of 12 linking answers. One day's sample.
- Phones are slow in Google's lab test: eleven pages scored 12 to 62 out of 100. Real visitors' taps get a slow response, though loading passes.
- The campus visit page is nearly blank to software that skips scripts.
- 1,480 links on 816 pages lead to dead addresses, most of them in news stories.

What it proposes: a partnership between the CIO's office, the Computer Science department and the authors, in three stages. Repair the faults, make the sites readable to AI tools, then let agents act. Nothing has been agreed.

Beside the report:

- [leadership-report-v3-package.md](deliverables/Leadership%20report/leadership-report-v3-package.md). One ledger row per claim in the report: its evidence label, exact source, date, denominator and limitation. Start here to trace any number.
- [leadership-report-v3-check.py](deliverables/Leadership%20report/leadership-report-v3-check.py) and its [log](deliverables/Leadership%20report/leadership-report-v3-check-log.json). The readability and internal-label check the report passed.

## The meeting deck

**[Mobile & Agentic Readiness for stevens.edu](deliverables/Meeting%20deck/stevens-mobile-and-agentic-readiness.pptx)**, sixteen slides with speaker notes, built on 3 December 2026 for a Teams meeting with Alexis Watson, Associate Director, Platform Integration and Automation, after the CIO forwarded the report to the platform and content teams. Also as [PDF](deliverables/Meeting%20deck/stevens-mobile-and-agentic-readiness-render.pdf). Every slide carries numbered links to the pages it refers to. Its [package](deliverables/Meeting%20deck/stevens-mobile-and-agentic-readiness-package.md) lists the source of every figure, slide by slide.

## The key reports

Each is a finished report, accepted before it was used. Every figure in the leadership report and the deck traces to one of them.

| Report | What it covers |
|---|---|
| [SEO health audit](deliverables/SEO%20and%20site%20health/seo-health-audit.md) | Twelve numbered findings from the crawl: broken links, contact emails hidden from crawlers, missing and shared descriptions, long and shared titles, test pages and template paths, sitemap dates, unlinked pages, insecure links and redirect chains, structured data, the admissions site, indexing signals and page weight. Most of the punch list comes from here |
| [Agent readiness review](deliverables/AI%20and%20agent%20readiness/agent-readiness-review.md) | Lighthouse Agentic Browsing results for eleven pages, PageSpeed lab and real-visitor figures, the failing accessibility-tree checks with example elements, the agent readiness checklist rows, where WebMCP stands, and the first candidate agent actions |
| [MCP readiness addendum](deliverables/AI%20and%20agent%20readiness/mcp-readiness-addendum.md) | Fifteen requests for the standard files that announce AI services, on three sites, none found. WebMCP detection on six pages, no tool offered. Suggested wording for the CIO report and what the finding does not claim |
| [AI opportunities proposal](deliverables/AI%20and%20agent%20readiness/ai-opportunities-proposal.md) | The four proposals for agent tools on the site, each with data source, owner, vendor question, consent terms and what the site's logs could show, stated as known or `no data` |
| [AI search visibility](deliverables/AI%20search%20visibility/ai-search-visibility.md) | Twenty questions asked five times each of ChatGPT, Gemini and Google AI Mode on 9 November 2026. How often Stevens and seven peer schools were named and linked, which topics Stevens was absent from, and the test sites AI answers linked to |
| [Structured data URL mismatch](deliverables/SEO%20and%20site%20health/structured-data-url-mismatch.md) | Fifteen of nineteen checked pages carry a hidden page label with an internal address instead of the public one |
| [Technical SEO batch](deliverables/checklists/technical-seo-batch-01.md), [On-page SEO batch](deliverables/checklists/on-page-seo-batch-02.md), [Performance batch](deliverables/checklists/performance-cwv-batch-03.md), [AI search and agents batch](deliverables/checklists/ai-search-agents-batch-04.md) | Row-by-row checklist results for the website, each row with its evidence, verdict and what was not checked |
| [B2B lead generation top 25](deliverables/checklists/b2b-lead-gen-top-25.md) and [Publisher top 25](deliverables/checklists/publisher-top-25.md), with the [B2B](deliverables/checklists/b2b-remaining-items.md) and [Publisher](deliverables/checklists/publisher-remaining-items.md) remaining items | The two broader marketing checklists applied to Stevens, with the items that did not fit a university marked as such |

Supporting plans and logs, for readers who want to see how a report was scoped:

- [crawl-plan.md](deliverables/SEO%20and%20site%20health/crawl-plan.md) and [www-supplement-plan.md](deliverables/SEO%20and%20site%20health/www-supplement-plan.md), how the crawl was sized and extended.
- [ai-visibility-plan.md](deliverables/AI%20search%20visibility/ai-visibility-plan.md), its two addenda and the [run notes](deliverables/AI%20search%20visibility/ai-visibility-run-notes.md), the question set, the peers and how the run went.
- [Site captures](deliverables/Site%20captures/), page-level evidence packs for the main site, the chosen pages, the online site and the admissions site, each with a fetch log.
- [Peer schools](deliverables/Peer%20schools/), fetch logs for Case Western Reserve, Drexel, NJIT, Northeastern, RIT, RPI and WPI.
- The `llms-*-fetch-log.md` and `webmcp-recheck-*-fetch-log.md` files under [AI and agent readiness](deliverables/AI%20and%20agent%20readiness/), what each llms.txt request and each WebMCP status page returned.
- [Checklists](Checklists/), the two checklist runs as a catalog of items and categories, with a dashboard and run record each.

## How to read the evidence labels

- `[RAW]` is a saved file: a crawl record, a test result, or an earlier accepted report.
- `[FETCH]` is a public page read on the date given.
- `[SEARCH]` was seen only in a search result.
- `[INFER]` is the authors' judgment from the named evidence.
- `no data` means the authors looked and did not find it.

A full pass in an automated check is not proof the site is right, and an automated accessibility scan cannot show the site meets a standard.

## The analyzed data

Each report quotes counts computed by a script from the raw files. The script and its output sit together, so any number can be recomputed.

| Folder | Contents | Feeds |
|---|---|---|
| [seo-audit-data](deliverables/seo-audit-data/) | `metrics.json`, every count the SEO health audit quotes, and `analyze.py`, which computed it from the crawl | SEO health audit, punch list |
| [ai-search-data](deliverables/ai-search-data/) | `visibility-metrics.json` and `analyze_visibility.py`, computed from the 300 saved AI answers | AI search visibility |
| [structured-data-url-mismatch-data](deliverables/structured-data-url-mismatch-data/) | Metrics and script for the hidden page label finding | Structured data URL mismatch |
| [checklists/*-data](deliverables/checklists/) | One metrics file and script per checklist batch | The four checklist batches and the remaining-items reports |
| [agent-readiness/run-log.json](deliverables/agent-readiness/run-log.json) and [run_checks.py](deliverables/agent-readiness/run_checks.py) | Every Lighthouse and PageSpeed call, its time, status and file hash, and the script that made them | Agent readiness review |
| [mcp-readiness/run-log.json](deliverables/mcp-readiness/run-log.json) and [run_mcp_checks.py](deliverables/mcp-readiness/run_mcp_checks.py) | Every discovery request and WebMCP run, with hashes, and the script | MCP readiness addendum |
| [revisions](deliverables/revisions/) | Earlier revisions of reports and metrics, with diffs between rounds | All of the above |

## The raw data

Paths inside the logs are vault-relative and start with `Projects/Active/Stevens online presence audit/`. Drop that prefix to find the file here.

| Folder | What it holds | Size |
|---|---|---|
| [crawl/2026-11-07](deliverables/crawl/2026-11-07/) | The full crawl of 7 November 2026 through the DataForSEO on-page service: every page's parsed text and links for `www` (6,795 files), `online` (130), `admissions` (11), a `pilot-www` test run (45) and the `www-supplement` pass. `manifest.json` lists every call with its time, status and file hash, beside the run log and run summaries | 979 MB |
| [agent-readiness/raw](deliverables/agent-readiness/raw/) | 22 local Lighthouse runs (`lighthouse/`, Agentic Browsing category, mobile and desktop for eleven pages), 22 PageSpeed Insights results (`psi-key/`), the three sites' robots files (`robots/`), six `Accept: text/markdown` responses (`markdown/`), and the WebMCP implementation-status page (`webmcp/`) | 27 MB |
| [mcp-readiness/raw](deliverables/mcp-readiness/raw/) | The 30 discovery requests for standard AI service files (`discovery/`) and the Lighthouse runs with WebMCP support turned on (`switch/`, `lighthouse/`) | 2 MB |
| [fetch](deliverables/fetch/) | Twenty-two fetch sessions, one folder each, holding the saved copy of every page a report cites, named by session and task | 15 MB |
| [ai-visibility-run/20261109T0040Z](deliverables/ai-visibility-run/) | The 300 saved AI answers from 9 November 2026, with links and timing | 27 MB |

## Project record

[Stevens online presence audit.md](Stevens%20online%20presence%20audit.md) is the project overview with the task list in the order the work ran. Each report above was produced under one of those tasks, with frozen acceptance criteria and an independent review, and was accepted before use. The task notes themselves stay in the working vault.

## Things to know before reading

- The top level of `deliverables/` holds the original copies of several reports, identical to the copies in the topic subfolders. The vault's records bind the originals by hash, so both are kept.
- Markdown files use `[[double bracket]]` links that resolve inside the vault, not here. The path inside the brackets is the file to open.
- Some reports cite notes under `sources/` or files under `Brand and audience/` as inputs. Those folders are not in this copy. The cited figures are reproduced in the report that cites them.
- Three kinds of key-shaped string were redacted in saved evidence: Google's own browser API keys embedded in ten saved developer.chrome.com pages, and the temporary AWS credentials and signatures inside two presigned download links that ChatGPT returned in saved answers. Each is replaced by the word REDACTED. None belonged to the authors or to Stevens, and no figure depends on them.
- Dates matter. The crawl is from 7 November 2026, the page tests from 8 November, the AI questions from 9 November, the WebMCP status pages from 10 November, and the Lighthouse documentation check from 3 December 2026. Pages can have changed since.
