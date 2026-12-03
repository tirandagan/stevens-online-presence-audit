# AI opportunities proposal: a joint project on AI and the Stevens website

**To:** Michael Parente, Chief Information Officer, Stevens Institute of Technology  
**From:** Tiran Dagan, primary author  
**Proposed joint partner:** Stevens Computer Science department (William Eiers)  
**Prepared:** 9 November 2026 UTC, from saved files only  
**Subject:** A proposal for a joint project on AI and the Stevens website. The first decision needed is in section 1.

## Inventory of inputs

These eight files, and the pages the five logs saved, are the only inputs, apart from the three exceptions stated under the tables. Paths are relative to `Projects/Active/Stevens online presence audit/`. Every SHA-256 was computed for this proposal with `shasum -a 256` on 2026-11-09 UTC and matches the value its Result or log records. Each Result below names its file and records `member_acceptance.decision: accepted`.

| Key | File | SHA-256 | Result ID | Accepted (UTC) |
|---|---|---|---|---|
| AR | `deliverables/agent-readiness-review.md` | `c3a55f5fbbd32d42ea7991a0964a8f161e33a16d53195ea9c9656cc587a197a9` | `2026-11-08t122958z-stevens-agent-readiness-pagespeed-website-02-result` | 2026-11-08T15:26:33Z |
| MCP | `deliverables/mcp-readiness-addendum.md` | `e3af0fcdc7ddfecd829da7176fc6536848cdad524c5bfb3f3aa4bf8e3e86d8e6` | `2026-11-08t153724z-stevens-mcp-readiness-website-01-result` | 2026-11-08T20:48:41Z |
| AIS | `deliverables/ai-search-visibility.md` | `e59e269b84748f30d545131150d11ed275353c4cfe134371429a14eda7415af3` | `2026-11-08t020000z-stevens-ai-search-seo-05-result` | 2026-11-09T04:16:42Z, before this production started |
| L1 | `deliverables/webmcp-recheck-spec-fetch-log.md` | `6a9fd59258fc607c079ec40b1889d73457461fa2f0907d7d5812875ff4d8f2a4` | `2026-11-09t023220z-stevens-webmcp-recheck-website-01-result` | 2026-11-09T04:16:59Z |
| L2 | `deliverables/webmcp-recheck-github-fetch-log.md` | `d8ad1344b63d1061d6ee3786edeefb2edc2a7552c711277a687f48235b9de983` | `2026-11-09t023220z-stevens-webmcp-recheck-website-02-result` | 2026-11-09T04:17:44Z |
| L3 | `deliverables/webmcp-recheck-openai-fetch-log.md` | `073f66aacb6d57cacdf58e387e4eeaea34173f83c6cf9da58bce07eacde1bf2e` | `2026-11-09t023220z-stevens-webmcp-recheck-website-03-result` | 2026-11-09T04:18:01Z |
| L4 | `deliverables/webmcp-recheck-chrome-status-fetch-log.md` | `3bfda382365c0ead82d5d584c67faedae7a991fae85131527d2e1915fb06b26d` | `2026-11-09t023220z-stevens-webmcp-recheck-website-04-result` | 2026-11-09T04:18:04Z |
| L5 | `deliverables/webmcp-recheck-chrome-docs-fetch-log.md` | `686f8440083b9cff94a1d3fa463b2af12e6cf90a0566b49a4034fd565b5d76ff` | `2026-11-09t023220z-stevens-webmcp-recheck-website-05-result` | 2026-11-09T04:18:06Z |

Saved pages used, all under `deliverables/fetch/2026-11-09t023220z-stevens-webmcp-recheck-website-0N/`, where N is the log number:

| Key | Page | Saved file (log) | SHA-256 |
|---|---|---|---|
| S1 | WebMCP Draft Community Group Report, Web Machine Learning Community Group | `001-webmcp.txt` (L1) | `8899796d7bef01f5603848fb1b44890f85b9137350a301aa25c8a5a365b50fed` |
| S2 | WebMCP `index.bs` on GitHub | `001-index.html` (L2) | `ade4e7640df95a2aaa305126b2705496e66c90318eed7a47140688dfc8754002` |
| S3 | WebKit standards-positions #670 | `002-670.txt` (L2) | `9246ce649378cb3bd11aa545b44b3c895e9b97b206d151f8649e153efd6a878a` |
| S4 | Mozilla standards-positions #1412 | `003-1412.txt` (L2) | `46bed3090c57475fcd91b2a29b1486450e9dce1a9084da6766bad49543608fc0` |
| S5 | OpenAI Site tools (WebMCP) page | `001-webmcp.txt` (L3) | `97b9145705683c766546b1c4c093af3686d1a146c81c0499daef478419602423` |
| S6 | Chrome WebMCP overview | `001-webmcp.txt` (L5) | `4fb73bb79861abc91b9d76b7e375dc092de0c1fd148894beb6b1cf61e6091e31` |
| S7 | Chrome Imperative API | `002-imperative-api.txt` (L5) | `80d3aba7639d89ad0d57b8dca28d1a8972a8d6a4fc57ac5edfa3b1441ef9fbf6` |
| S8 | Chrome Declarative API | `003-declarative-api.txt` (L5) | `9b1ff57699af9f8312e2f6e334be6f8e72210037bf13df121575d7201de1321c` |
| S9 | Chrome secure tools | `004-secure-tools.txt` (L5) | `6c347d585afc9547186f0f8ed27410711769b00afeba9d97be9ce824fc93e68d` |
| S10 | Chrome best practices | `005-best-practices.txt` (L5) | `59ec76bb0dc083cfea76b63cb1c3edc98b92e2ecede28bc7694f1644f79633a8` |
| S11 | Chrome build tools | `006-build-tools.txt` (L5) | `ca14eeaa2f6c61c1aa65126cd31493bb6f781d965089f06b3e33d3aa67b6537c` |
| S12 | Chrome evals | `007-evals.txt` (L5) | `2f0682db0f3035c6250d0908ee7a80d6033fa812d839dd7e8191a257ca362c5b` |
| S13 | Chrome DevTools WebMCP pane | `008-webmcp.txt` (L5) | `b8a200cda1f83aa95f4b1a4d1b99cf8c900ed63d260365020354faf5214f22d5` |
| S14 | Lighthouse agentic-browsing scoring | `010-scoring.txt` (L5) | `906524cf1464a49390850dcb2bda86554016e4ac727eaab31773f4b714cc74b5` |
| U1 | Chrome Status robots.txt (the feature page itself was skipped) | `002-robots.raw` (L4) | `6996ee4e7337eaa366749fcd59984605d21956e34e3509ab162a1e2020563a06` |
| U2 | Chrome origin-trials console (blank shell) | `011-origintrials.html` (L5) | `b5735ef3774761ae4c39b29377e1e6b6ba5dc297369322e00d31c9f83231b35b` |
| U3 | Lighthouse agentic-browsing parent address (redirect) | `009-agentic-browsing.html` (L5) | `718e29d7a9a90530066f5a93bbca39fc8398828790b0b7272242180d514d7eb7` |

**How to read the labels.** This proposal fetched nothing and makes no new observation. Every input is a saved local file, so anything read from one is `[RAW]` with its locator, and the date of the original measurement or capture is given in words. `[INFER]` marks a stated inference from a named input. `no data` means the evidence is absent. `needs_input` means a decision only a named person can make. "The member" means Tiran Dagan, for whom this audit was run. AR, MCP and AIS locators give the section (§) and, where useful, the row; S locators give the line of the saved file. Three exceptions to these inputs are stated here. First, Tiran Dagan's role and William Eiers' part in the work are Tiran Dagan's own statements, saved in `sources/2026-11-09 member answers on the AI proposal.md` (lines 16–17; SHA-256 `5ef4c12e5537456adcf459a904fe0b407cb97ea33a0386114f3acd0d6979a08f`). That file says they are not evidence about Stevens or its sites (line 22), so they are scope, not evidence. Second, the project's task note (`_tasks/ai-opportunities-proposal.md`, line 31) records Tiran Dagan's request of 2026-11-07 and is used for scope only. Third, section 8 cites two reference files, only for the last-check and re-check dates it must report: the Agent Readiness Skill (`Workspaces/AI Marketing Hub/Skills/Other/agent-readiness/SKILL.md`, SHA-256 `e70358a10ac04996b6b918741680a94989566d8feae81bf0278de50c5e609bd6`) and `webmcp-readiness/references/verify.md` (SHA-256 `0f80b6558e6245d0b01c8e1a591e9022c12f4231fa99e252f71ad93116829f1a`).

## 1. The proposal and the first decision

This is a proposal for a joint project between the office of the CIO and the Stevens Computer Science department, with William Eiers, on bringing AI into the Stevens website. It would cover how ready the sites are for AI agents, how Stevens appears in AI search, and candidate on-site AI features, each with what it would need. Tiran Dagan says William Eiers is Tiran Dagan's PhD advisor and is part of the work, and that Tiran Dagan is the primary author ([RAW] `sources/2026-11-09 member answers on the AI proposal.md`, lines 16–17: "I am the primary author"; "Will is my PhD Advisor and is part of the work"). That record gives no title for William Eiers and does not say whether he has read this text (line 22). The scope comes from Tiran Dagan's request recorded in the project's task note on 2026-11-07 (line 31); it is scope, not evidence.

An AI agent here means software that reads web pages and takes steps for a person. Two similar names matter below. [RAW] S5 lines 138–143 (saved 2026-11-09): Model Context Protocol (MCP) connects AI software to a server, and WebMCP is a proposal that lets a web page offer tools to an agent in the browser.

**First decision needed (`needs_input`, Michael Parente).** Does the office of the CIO want to take up this joint project at the scope in section 2, and if so, who at Stevens should be its contact?

Nothing in this document says that Stevens, Michael Parente or William Eiers has agreed to anything. Budget, staffing, timeline and any commitment are all `no data`.

Nothing was built, registered or changed on any site, and no form was submitted, for this proposal or for the work behind it ([RAW] AR §1; MCP §2).

## 2. What the project would cover and what each side would be asked for

| Strand | What it would cover | Tied to WebMCP's status? | Where |
|---|---|---|---|
| Site fixes | Checklist rows 1 to 4 of AR: accessible names, valid roles, layout stability, content without scripts | No | Section 7 |
| Access policy | One written decision on crawlers and agents for each host, and the missing evidence on bot settings | No | Sections 3, 7 |
| AI search follow-up | The questions and hosts raised by the AI search work | No | Sections 4, 7 |
| Candidate agent actions | Proposals 1 to 3: listed, with no verdict | Yes, as agent tools | Sections 5, 6 |
| On-site assistant | Proposal 4 | No | Section 5 |

Which audience the project should serve first is `no data` in these inputs. [INFER] The candidates mostly concern prospective students, because the pages tested in AR §1 are program, request-information and campus-visit pages.

Each side would be asked for the following. These are requests, not agreements, and availability is `no data` throughout. [INFER] The requests are drawn from gaps the named inputs record.

| Office of the CIO | Computer Science department (William Eiers) |
|---|---|
| The first decision and a named contact | A technical lead to review the candidates in section 5 against their security and confirmation needs |
| Cloudflare bot and WAF settings and verified-bot logs for the three hosts ([RAW] AR §4 row 6) | A test and evaluation method for any candidate Stevens chooses to examine |
| Whether Stevens runs any public API, MCP server, agent or skill set ([RAW] MCP §3, step 1: `no data`) | A method for reading the site's own logs, and a plain account of what logs cannot show ([RAW] AR §6, "What could be measured") |
| A written crawler decision for each host, including whether the GPTBot block on admissions is intended ([RAW] AR §4 row 5; AIS §11 item 6) | A repeatable method for any further dated AI search run ([RAW] AIS §12) |
| Whether the `stage`, `stage2` and `web` hosts are meant to be public ([RAW] AIS §11 item 4) | |
| The vendor contacts for the request forms and what appears to be a chat widget ([RAW] and [INFER] AR §6) | |
| A staging copy for authorized tests of the request forms ([RAW] AR §4 row 9) | |

## 3. How ready the sites were

**Finding.** [INFER] On 8 November 2026, the three Stevens sites checked (`www.stevens.edu`, `online.stevens.edu` and `undergradadmissions.stevens.edu`) were not MCP-ready (MCP §1). None of the five standard discovery files was served at its standard path (15 of 15 requests). On the six program and request-information pages tested, in a Chrome with WebMCP support turned on, no tool was registered and no form carried WebMCP annotations ([RAW] MCP §1, §3, §4; all measured 2026-11-08).

**What that finding does not claim** ([INFER], the list in MCP §5, kept here beside it):

- That Stevens runs no MCP server or API anywhere. Only the standard paths on three hosts were checked. Other hosts were not checked, such as `gradadmissions.stevens.edu`, which two of the forms post to, and neither were internal systems.
- That no page anywhere registers a tool. Six pages were tested once each, on mobile. Tools a page registers only after a visitor interacts are not seen.
- Any effect on rankings, traffic, AI citations, conversions or enrolment. None is measured or claimed.

**Four separate questions.** Page numbers are AR §1's: 1 home, 3 campus visit, 4 program finder, 5 and 7 computer science master's pages, 6 online program list, 9, 10 and 11 request forms.

| Question | What the inputs show (measured 2026-11-08 unless stated) | Unknown |
|---|---|---|
| Can agents **reach** the sites? | [RAW] AR §4 row 5: robots.txt allows all agents on www and online; admissions has `Disallow: /` groups for `gsa-crawler` and `GPTBot`. [RAW] AIS §10, read 2026-11-08: no rule on the three hosts blocks Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, PerplexityBot or Applebot | WAF, CDN and bot-verification behaviour: `no data` (AR §4 row 6). Whether the admissions block is intended: `no data` |
| Can agents **read** them? | [RAW] AR §4 row 4: pages 5 and 7 serve their content without scripts; page 3 serves 937 characters, with a "Loading..." shell and no event content. [RAW] AR §4 rows 7, 8: `llms.txt` on online only (optional); no Markdown version offered | The other eight pages: `no data` for row 4 |
| Can agents **act** on them? | [RAW] MCP §1, §4: no tools on the six pages tested. [INFER] AR §6: an agent acts by operating the page, which the accessibility-tree failures on pages 1, 3 and 9 make harder | Script-registered tools on pages 3, 5, 7: `no data`; pages 1, 2: `no data` (MCP §4). Confirmation states after an action: `no data` (AR §4 row 9) |
| Does any of it affect **ranking**? | Not assessed and not claimed (AR §6). Section 4's counts are of what AI answers said. [RAW] AIS §6: a numbered list in an answer "is the answer's own arrangement and is not a fact about a school" | `no data` |

[RAW] AR §2 (local Lighthouse 13.4.1, 2026-11-08): Agentic Browsing fractions were 0/2 on pages 3 and 9, 1/2 on pages 1 and 10, and full on the other seven. AR §1 notes that 3 of 3 is the maximum possible in those runs, "not a full Agentic Browsing pass".

[RAW] AR §2 also records the member's emailed figures, performance 48/100 and Agentic Browsing 1 of 2, as an undated earlier report: its URL, date and Lighthouse version are not recorded, so it is not used as a measurement here. The same email's 6 of 6 for Be Prepared Solutions, Tiran Dagan's own business, was not measured and no comparison is drawn.

## 4. How Stevens appeared in AI search

All of this section comes from AIS and adds no observation. **Observation dates and method:** [RAW] AIS §1: 300 asks on 2026-11-09 UTC (20 queries, 5 repeats, on ChatGPT, Gemini and Google AI Mode), United States, English.

**Stated limits** ([RAW] AIS §3): "One day, one location, one language, one run of a sample of what these platforms returned to DataForSEO's collection". No trend, and no claim about rankings, traffic, applications or enrolment. Differences between schools are only as observed on these queries on these dates. AI answer text is what the platform said on that date, never a fact about any school. Google AI Overviews asked directly, Perplexity and Claude are `no data` (AIS §1).

| Queries | Stevens named: ChatGPT / Gemini / AI Mode | A Stevens page cited: ChatGPT / Gemini / AI Mode |
|---|---|---|
| Four regional queries | 20/20, 18/20, 15/19 | 12/20, 2/19, 1/19 |
| Six naming no region and no school | 6/30, 6/30, 6/30 | 2/30, 2/30, 1/30 |

([RAW] AIS §2, §6, with key paths `comparison.regional_q01_q05_q10_q11` and `comparison.other_six_q06_q07_q08_q12_q14_q15`. The denominators of 19 arise because one Google AI Mode ask, q01 repeat 2, returned no answer, and one Gemini answer, q11 repeat 3, had no source list. The Google AI Mode ask is in no denominator. The Gemini answer's citations are `no data`, so it leaves only the cited denominator: [RAW] AIS §3.)

- [INFER] AIS §6: wording that names a region favours schools there. On the regional queries NJIT was named in 18/20, 12/20 and 13/19.
- [RAW] AIS §2: of the 15 answers each on international engineering, online master's in data science and AI training for companies, none named Stevens; on financial engineering, 1 of 15 did.
- [RAW] AIS §2: being named is not being cited. Of the 12 ChatGPT answers that cited Stevens on the regional queries, 10 linked only to the home page.
- [RAW] AIS §4: answers cited `stage.stevens.edu` in 5 answers, `stage2.stevens.edu` in 1 and `web.stevens.edu` in 5. [INFER] AIS §4: these look like staging and older-archive addresses; whether they should be public is `no data`.
- [RAW] AIS §7: of the rank-and-outcome sentences about Stevens, 6 of 9 on ChatGPT, 8 of 24 on Gemini and 5 of 14 on Google AI Mode name a publisher. These counts measure wording, not whether a claim is true.
- [RAW] AIS §8: a separate database of past answers is kept apart and is not comparable across schools; many of its top rows are unrelated to the school, and whether it covers subdomains is `no data`.

## 5. Candidates (all are proposals)

No tool was designed in code, registered or tested. No effect on rankings, traffic, AI citations, conversions or enrolment is claimed for any of them. Proposals 1 to 3 are WebMCP candidates in the sense of section 6; their listing here is not advice on WebMCP.

**Proposal 1: program discovery (read-only).** From AR §6, Proposal A.

| Field | Content |
|---|---|
| What it is | A tool on the program finder (page 4) and the online program list (page 6) that takes level, delivery mode and subject area and returns matching programs with links |
| Evidence | [RAW] AR §3: page 4's field INP was 572 ms at p75 on mobile and its document is 14,101,893 bytes (2026-11-08). [RAW] MCP §4: no tool registered on pages 4 and 6. [INFER] AR §6: a real, bounded action that changes nothing |
| Data source | [RAW] AR §6: must be the same source as the visible page, so the two cannot disagree. Which system that is: `no data` |
| Stevens owner | `no data` |
| Vendor question | Who supplies these two pages, and can the same data feed a tool? `no data`. [RAW] MCP §3 records `x-powered-by: Next.js` and `Server: cloudflare` on www |
| Visitor consent and confirmation | [RAW] AR §6: read-only, so no confirmation step. Whether logging a visitor's search terms needs notice or consent: `no data` |
| What the site's own logs could show | [RAW] AR §6: the site can log its own tool handler calls, including whether a call was agent-invoked; how a handler registered in script would tell an agent call apart is `no data` in the saved pages (section 6, disagreement item 4). Counts of calls, inputs, empty results and errors. [RAW] AR §6, citing `verify.md`, which gives no date for this statement: no browser telemetry, analytics vendor or standard exposes tool invocation externally. AR §6 also warns against reading a quiet log as failure |

**Proposal 2: request information, with visitor confirmation.** From AR §6, Proposal B.

| Field | Content |
|---|---|
| What it is | A tool for the request forms (pages 9, 10 and 11) that prepares a submission and asks the visitor to confirm before anything is sent |
| Evidence | [RAW] MCP §4: forms on pages 9, 10 and 11 have no annotations and post to `undergradadmissions.stevens.edu/register/form` (9) and `gradadmissions.stevens.edu/register/form` (10, 11). [RAW] AR §3, §4 row 2: page 9's form has a role failure on a text area, and lab CLS is poor on pages 9 and 10 (field data `no data`). [INFER] AR §6: consequential, because a person's contact details reach Stevens, which then follows up |
| Data source | The existing form fields. Where submissions land: `no data` |
| Stevens owner | `no data` |
| Vendor question | [INFER] AR §6, MCP §4: the forms appear to be served by Technolutions (Slate). Whether a tool can be added to that vendor's embed: `no data`. [RAW] AR §6: page 11 loads a separate document from `chat.learnwise.ai`, and [INFER] AR §6: that appears to be a third-party chat widget. How it would relate: `no data` |
| Visitor consent and confirmation | [RAW] AR §6: prepare-then-confirm, explicit visitor confirmation, logging of agent-invoked calls, and never submitting on the agent's say-so alone. [RAW] S8 lines 168–169 describes two options: "The user must manually click Submit to complete the task", or `toolautosubmit`. [INFER] from AR §6 and S8: the review's rule, never submitting on the agent's say-so alone, fits only the first option. Consent wording and privacy terms: `no data` |
| What the site's own logs could show | Counts of prepared, confirmed, cancelled and failed submissions. A count of confirmed submissions is a log count, not a conversion effect. What the vendor's system logs: `no data` |

**Proposal 3: campus-visit event lookup (read-only).** `[INFER]` from AR §4 rows 1, 3 and 4 and AR §2.

| Field | Content |
|---|---|
| What it is | A read-only way for an agent to list campus-visit events by date from page 3 |
| Evidence | [RAW] AR §4 row 4: page 3's served HTML has no event names or dates. [RAW] AR §4 row 3: field CLS at p75 is 0.42 on mobile and 0.32 on desktop. [RAW] AR §4 row 1: a button and the logo link have no discernible text (all 2026-11-08). The row 4 fix in section 7 stands by itself |
| Why it is listed, and its limits | `[INFER]` from AR §4 rows 1, 3 and 4 and AR §2: listing events is a bounded, read-only task, on a page that served no event content without scripts and scored 0/2 on local Lighthouse Agentic Browsing, 2026-11-08. Limits: that evidence is what the row 1 to 4 fixes in section 7 address, so what this candidate would add beyond those fixes is `no data`. [RAW] MCP §4: page 3 was not among the six pages tested with WebMCP support, so script-registered tools on it are `no data`. Whether visitors want this: `no data` |
| Data source | The events system behind that page: `no data` |
| Stevens owner | `no data` |
| Vendor question | Who supplies the portal on that host, and can events be exposed read-only? `no data` |
| Visitor consent and confirmation | Read-only listing, so none is proposed. Booking is outside this candidate; [INFER] from AR §6's rule for tools that send personal data, it would need visitor confirmation |
| What the site's own logs could show | Counts of calls, date ranges asked for, and empty results. Whether that host can log them: `no data` |

**Proposal 4: an on-site assistant that answers only from Stevens' own pages.** `[INFER]` from AR §6 (the chat widget) and AIS §7.

| Field | Content |
|---|---|
| What it is | A question box on program or request pages that answers from Stevens pages and shows which page it used. It would not use WebMCP |
| Evidence | [RAW] AR §6: page 11 loads a separate document from `chat.learnwise.ai`, and [INFER] AR §6: that appears to be a third-party chat widget. [RAW] AIS §7: ten AI answers stated a student figure and the figures vary; 3 count all students and 7 count undergraduates only. [RAW] AIS §7: Stevens' outcome claims often carry no source on its sites or in answers. Whether visitors want this: `no data` |
| Why it is listed, and its limits | `[INFER]` from AR §6 and AIS §7: a chat tool appears to have a place on one Stevens page already, and outside AI answers gave varying student figures, so an assistant limited to Stevens' own pages could show a visitor the page behind each answer. Limits: AIS §7 records what outside AI services said, and an on-site assistant would not change those answers. What visitors would do with it: `no data` |
| Data source | Stevens' own pages. Which pages, and who checks them: `no data`. [INFER] AIS §11 item 1: claims without a named source would need sourcing first, or the assistant would repeat them |
| Stevens owner | `no data` |
| Vendor question | How it would relate to the widget on page 11, and whether that widget can already do this: `no data` |
| Visitor consent and confirmation | What visitors are told, and how conversation text is kept: `no data` |
| What the site's own logs could show | Counts of questions, pages used and questions left unanswered. Whether a vendor-hosted tool gives Stevens those logs: `no data` |

## 6. WebMCP: where things stand

**What it is.** [RAW] S5 lines 138–143 (saved 2026-11-09): Model Context Protocol "connects an AI application to a local or remote server", while "WebMCP lets a website make its capabilities available to an agent as a set of predefined tools". Section 3's finding covers both.

**Fit verdict: `needs_reverification`.** [RAW] AR §6 and MCP §6: 17 of the verification contract's 20 sources had review dates of 2026-11-02 or 2026-11-04, and those dates have passed. The member-approved re-check of 2026-11-09 UTC read 14 of the 17. The other three are:

| Source | What happened | Result |
|---|---|---|
| Chrome Status entry | [RAW] L4: page skipped, flag "robots unavailable; no data". The saved robots.txt (U1) is gzip-compressed and the capture tool could not parse it. [RAW] U1, decompressed locally, disallows only `/admin/` and `/data/`. [INFER] A tool limit, not a refusal by the site | `no data` |
| Chrome origin-trials console | [RAW] L5, U2: HTTP 200, 2,402 bytes, text length 0, flag "may need rendering; no data" | `no data` |
| Lighthouse agentic-browsing parent address | [RAW] L5, U3: HTTP 301 to its `/scoring` page, not followed. The scoring page was saved separately (S14) | Redirect only |

Chrome Status and the origin-trials console are both required by the WebMCP Readiness verification contract ([RAW] AR §6 names both among its sources) and both are `no data`, so the verdict stays. Only an accepted Result recording a member-approved re-read of those two sources can change it. Chrome's trial status and shipping status are `no data`. This proposal gives no advice on WebMCP, in either direction.

**What the 14 re-read sources said.** All [RAW]. The saved date is the UTC time recorded in L1 to L5. These say what each page said on the saved date.

| Key | Saved | Date(s) on the page | What it said |
|---|---|---|---|
| S1 | 2026-11-09 02:40:08Z | "2 November 2026" (line 3) | "Draft Community Group Report" (line 2); "It is not a W3C Standard nor is it on the W3C Standards Track." (line 23). The consequential annotation is a signal with which clients or agents "can selectively enforce mandatory user confirmation prompts" (line 1279) |
| S2 | 2026-11-09 02:41:07Z | None shown. Commit `6cd745ac8a186122bd3f4aeaeb1d6cfa820251d2` (`refInfo.currentOid`) | Cited from the saved full page, because the plain-text copy holds only navigation: `payload["codeViewBlobLayoutRoute.StyledBlob"].rawLines`, 2,216 lines. "Status: CG-DRAFT" (index 4); `consequentialHint` defaults to false (index 1241) |
| S3 | 2026-11-09 02:41:09Z | None shown; last comment Jun 17, 2026 | Label `position: oppose`, added Jun 11, 2026 (lines 179–180). A comment of Jun 3, 2026: "WebKit is opposed to this proposal due to the following concerns:" (line 165). Issue closed |
| S4 | 2026-11-09 02:41:11Z | None shown; last comment Aug 26, 2026 | Labels `position: neutral` and `venue: W3C CG`, added Aug 3, 2026 (lines 149–151); project status "Position is proposed" (line 202). Comment of Jun 1, 2026: "There is no MCP here." (line 140). Issue closed |
| S5 | 2026-11-09 02:41:38Z | None shown | "Site tools are ChatGPT’s implementation of the proposed WebMCP standard." (lines 127–128). "Site tools currently run only in the ChatGPT desktop app’s built-in browser." (line 206). "The built-in browser can discover tools in the top-level page and in same-origin and cross-origin iframes." (lines 211–213) |
| S6 | 2026-11-09 02:42:39Z | Published May 18, 2026. Header and footer agree: October 7, 2026 (lines 78, 251) | "WebMCP is a proposed web standard" (lines 79–80). "Clients and browsers must visit a site directly to know if it has callable tools." (lines 184–185). "primarily designed for local browser workflows with a human in the loop" (lines 179–180) |
| S7 | 2026-11-09 02:42:41Z | Published May 18, 2026. Header and footer agree: October 16, 2026 (lines 74, 340) | `consequentialHint` "allows agents and browsers to enforce mandatory user confirmation prompts before executing high-stakes tools" (lines 153–154) |
| S8 | 2026-11-09 02:42:42Z | Published May 18, 2026. Header and footer agree: September 25, 2026 (lines 74, 243) | "Use the Declarative API to transform standard HTML forms into WebMCP tools by adding annotations." (lines 84–85) |
| S9 | 2026-11-09 02:42:44Z | Published June 9, 2026. Header and footer agree: September 1, 2026 (lines 74, 181) | "preliminary guidance on security" (lines 100–101). "it's impossible to guarantee safety inside of a large language model (LLM)" (lines 93–94) |
| S10 | 2026-11-09 02:42:45Z | Published May 18, 2026. **Header: October 30, 2026 (line 78). Footer: 2026-05-18 (line 208)** | "Keep the visible user interface (UI), WebMCP tools, and testing environments in sync by sharing a single application service for validation, permissions, and side effects." (line 102) |
| S11 | 2026-11-09 02:42:47Z | Published August 26, 2026. **Header: October 30, 2026 (line 62). Footer: 2026-08-26 (line 256)** | "There is no one right answer" about which tools to offer (line 77) |
| S12 | 2026-11-09 02:42:49Z | Published May 19, 2026. **Header: May 28, 2026 (line 73). Footer: 2026-05-19 (line 347)** | "Before releasing tools into production, you must confirm agents understand when to call the tool, how to execute it, and what answers are acceptable." (lines 89–90) |
| S13 | 2026-11-09 02:42:50Z | Footer 2026-05-12 (line 274); no header date | "The Invoked tools log provides a persistent record of tool interactions." (line 217) |
| S14 | 2026-11-09 02:42:53Z | Footer 2026-05-05 (line 135); no header date | "The Agentic Browsing category and WebMCP support are experimental and based on proposed standards." (lines 67–68) |

**Who could call such tools.** [RAW] S5 lines 206 and 134–135 (saved 2026-11-09) name only the ChatGPT desktop app's built-in browser, and say "Your account or your managed workspace’s browser policy can grant access." Whether Stevens visitors use that browser, or a Stevens-managed workspace allows it: `no data`. [RAW] AR §6 also records what the WebMCP project's implementation-status page said when read on 2026-11-08: "WebMCP is supported in ChatGPT Desktop", "An Origin Trial is live in Chrome 149", "An Origin Trial is live in Edge 150" and, for Brave, "Experimental support is added to Leo AI chat". That is what the page said on that date. It is not one of the verification contract's sources (AR §6), and Chrome's trial status stays `no data`.

[RAW] Neither S3 nor S4 states what Safari or Firefox will ship: `no data`. Those labels and comments show what each public issue showed on the saved date. The saved Chrome pages also mention a trial and carry vendor suggestions to developers; those are not used here for whether a trial is running or for what Stevens should do.

**Where the sources disagree, or where the re-read differs from an accepted input.**

1. Iframes. [RAW] AR §6 Proposal B reports OpenAI's page, as last fetched 2026-10-24, as saying tools inside iframes are not discovered. [RAW] S5 lines 211–213 (saved 2026-11-09) says the built-in browser can discover them. AR §6 had already marked its statement stale.
2. Whether form annotations are in the specification. [RAW] S1 and S2 contain neither the form attributes `toolname` and `tooldescription` (exact case) nor the word "declarative". [RAW] S8 (updated September 25, 2026) and S5 line 211 ("add WebMCP attributes to an HTML form") describe them.
3. A confirmation call in the specification. [RAW] S9 line 161 (updated September 1, 2026) says the spec draft includes `requestUserInteraction()`. [RAW] S1 and S2 contain no occurrence of that name. Whether the draft offers a confirmation step beyond the consequential hint is `no data`, which bears on Proposal 2.
4. `agentInvoked`. [RAW] AR §6 relies on logging agent-invoked calls. [RAW] S8 line 171 describes an `agentInvoked` attribute on form submission. [RAW] S1, S2 and S7 contain no occurrence of it. For tools registered in script, how a handler would tell an agent call apart is `no data` in these saved pages.
5. Chrome's trial. [RAW] AR §6: the implementation-status page, read 2026-11-08, said "An Origin Trial is live in Chrome 149"; AR §6 also records `[INFER]` that Chrome 157 is outside the approved range. [RAW] S14 (footer 2026-05-05) says WebMCP audits need trial registration, while [RAW] MCP §2, §4 detected support on 2026-11-08 with a local testing switch and no trial. Trial status stays `no data`.
6. Agent discovery of sites. [RAW] AR §6 left open whether Chrome's sentence on visiting a site directly still stood on 2026-10-24. It is on the page saved 2026-11-09 (S6). [INFER] from AR §6: on that wording, WebMCP concerns an agent already on the page, which is the "act" question in section 3, not "reach".
7. Which browsers take form annotations. [RAW] AR §4 row 11 records declarative WebMCP on forms as "Chrome only (Skill record re-read 2026-10-24)". [RAW] S5 line 211, saved 2026-11-09, on OpenAI's page for ChatGPT's browser, reads "Register a tool with JavaScript or add WebMCP attributes to an HTML form." These two statements, from 2026-10-24 and 2026-11-09, do not agree. These inputs do not resolve them, and this proposal leaves the conflict open. It bears on Proposal 2.

[RAW] AR §6 and MCP §5: the candidate actions go forward as candidates only. Whatever the sources say about browsers and clients, the Stevens result in section 3 was measured directly on 2026-11-08.

## 7. Work that does not depend on WebMCP's status

[INFER] AR §6: the fixes in checklist rows 1 to 4 "do not depend on WebMCP's status". No effect on rankings, traffic, AI citations, conversions or enrolment is claimed. All are proposals. The results below are [RAW] AR §3 and §4, measured 2026-11-08. The owner of each is `no data`; AR §4 names only the Skill reference that holds the method.

| AR row | Result on 2026-11-08 | Proposal | How to check |
|---|---|---|---|
| 1 | Page 3: a button and the logo link have no discernible text | Give every interactive element an accessible name | Lighthouse Agentic Browsing on page 3; `agent-accessibility-tree` score 1 |
| 2 | Pages 1, 3 and 9: invalid ARIA use, including focusable content inside an `aria-hidden` carousel and a role problem on a request form field | Correct the roles and tree errors | The same audit on pages 1, 3 and 9. The page 9 field sits in the form that [INFER] AR §6 attributes to the vendor, so the fix may be the vendor's: `no data` |
| 3 | Page 3 field CLS at p75: 0.42 mobile, 0.32 desktop. Page 4 field CLS needs improvement: 0.12 mobile, 0.17 desktop. Pages 9 and 10 fail in the lab; field `no data` | Stop layout movement on those pages | Field CLS p75 at or below 0.1 on pages 3 and 4 after a full collection period; lab CLS on pages 9 and 10 |
| 4 | Page 3 serves no event content without scripts | Serve campus-visit event names and dates in the HTML | Plain request to page 3 with no scripts; event names and dates present |

**Order, for the work above.** `[INFER]` This order is this proposal's own, set by what each step needs from an earlier step, where one does; steps 3 to 5 do not depend on each other. Dates are `no data`.

1. The first decision and a named contact (section 1).
2. The missing evidence only Stevens holds: bot settings and logs, whether any public API or MCP server exists, vendor contacts, a staging copy.
3. The row 1 to 4 fixes, each with its own retest.
4. A written crawler and agent-access decision for each host ([RAW] AR §4 row 5; AIS §11 item 6). This is a decision, and it needs the evidence in step 2.
5. The AI search items that fall to this project: whether the staging and archive hosts should be public ([RAW] AIS §11 item 4), and which of the topics in AIS §11 items 3 and 5 Stevens wants to be named for, and what page would plainly answer each ([RAW] AIS, Handoff to the AI opportunities proposal). A new dated run needs a new approval ([RAW] AIS §12).

`[INFER]` How this differs from AIS §11's own priority order. AIS §11 lists sourced outcome claims (item 1) and one core self-description (item 2) first, and crawler policy (item 6) after its items 3 to 5. Here the crawler decision comes before those items, because it belongs to the access-policy strand and uses the evidence from step 2. AIS items 1 and 2 are not in this order, because AIS §11 names Communications (item 1) and marketing and communications leadership (item 2) as their owners. AIS item 6's two open handoffs from the SEO audit, F2 (email links) and F9 (structured data), are also not in this order; AIS §11 names IT and the web team for F2 and a separate structured-data review for F9.

Proposals 1 to 4 have no place in this order: no input supports ranking them, and for Proposals 1 to 3 any position would be advice on WebMCP.

**Left out, and why.** No recommendation rests on the MCP Server Card or AI Catalog rows (section 8). `llms.txt` on www and Markdown versions are optional or contested ([RAW] AR §4 rows 7, 8). Commerce protocols, API Catalog and x402 had no supporting evidence that they apply ([RAW] AR §5), though MCP §4 updated the discovery part of that. No scanner was run ([RAW] AR §4).

**What would change this proposal.**

- An accepted Result recording a member-approved re-read of Chrome Status and the origin-trials console can change the WebMCP verdict.
- If Stevens confirms a public API or MCP server, the relevant rows apply ([RAW] AR §5).
- A vendor's answer that a tool cannot be added to the form embed changes Proposal 2.
- If the office of the CIO declines, the project stops and nothing here has any effect.

**Measures.** The retests in the table above; the log counts in section 5; a new dated AI search run compared like for like ([RAW] AIS §11 item 7).

## 8. Source freshness beyond WebMCP

Assessment date: 2026-11-09 UTC. Items past their date are reported with the last check, and no recommendation in this proposal rests on them.

| Item | Last check | Re-check date | Status on 2026-11-09 | Locator |
|---|---|---|---|---|
| MCP Server Card proposal and `/.well-known/ai-catalog.json` | 2026-10-24 | 2026-10-26 | **Past. `needs_reverification`** | [RAW] MCP §3, §6 |
| Older path `/.well-known/mcp/server-card.json` | 2026-09-25 | 2026-10-26 | **Past. `needs_reverification`** | [RAW] MCP §3 |
| Lighthouse Agentic Browsing audit record, 13.5.0 counting rules | 2026-10-24 | 2026-11-04 | **Past. `needs_reverification`** | [RAW] MCP §6; `webmcp-readiness/references/verify.md` |
| Agent Readiness Skill's WebMCP row | Skill record: 2026-10-24. AR re-read only the implementation-status page, on 2026-11-08 | At or after 2026-11-04 | **Past.** AR §4 keeps it overdue, and AR §6 says that page is not one of the contract's sources, so re-reading it clears none of them | [RAW] AR §4, §6; Agent Readiness Skill, Freshness |
| Lighthouse audit list and scanner facts | 2026-10-24 | At or after 2026-11-21 | Not yet due. **Due 2026-11-21**, after which they need a re-check before use | [RAW] Agent Readiness Skill, Freshness; AR §7 |
| Sources not re-read on 2026-10-24 (web.dev CLS, Content-Signal policy, UCP guide, ACP site, web.dev agent UX, x402) | 2026-09-25 or 2026-09-26 | At or after 2026-12-01 | Not yet due | [RAW] Agent Readiness Skill, Freshness |
| Rung-2 ladder rows re-read on 2026-10-24 | 2026-10-24 | At or after 2026-12-30 | Not yet due | [RAW] Agent Readiness Skill, Freshness |
| API Catalog row | 2026-09-25 | 2027-03-26 | Current | [RAW] MCP §3 |
| A2A Agent Card and Agent Skills rows | 2026-09-25 | 2026-12-01 | Current | [RAW] MCP §3 |

[INFER] MCP §3: whatever the MCP proposal's current status, neither its path nor the older path served a file on any of the three hosts on 2026-11-08. The Stevens measurements in sections 3 and 5 are dated 2026-11-08 and are one run per page and strategy ([RAW] AR §7).

## 9. What is missing

Decision-relevant gaps not settled by these inputs:

- `needs_input` (Michael Parente): the first decision and a named contact.
- `no data`: budget, staffing, timeline and any commitment.
- `no data`: the Stevens owner of every candidate; data sources; visitor consent terms; whether a tool can be added to the form vendor's embed; how the chat widget relates.
- `no data`: WAF, CDN and bot-verification behaviour; whether Stevens runs a public API or MCP server.
- `no data`: Chrome's trial and shipping status; Safari and Firefox shipping intent.

## 10. Closing chapter: AI and the Stevens website

### The short version

This chapter proposes a joint project on AI and the Stevens website. The partners would be the office of the Chief Information Officer, Michael Parente (the CIO), and the Computer Science department, with William Eiers. Tiran Dagan says William Eiers is Tiran Dagan's PhD advisor and is part of the work. Tiran Dagan is the primary author. Whether William Eiers has reviewed this text is no data. Nothing has been agreed. Budget, staff and timing are no data.

The first decision is simple. Does the CIO's office want this project, and who at Stevens should be the contact?

An AI agent is software that can read web pages and take steps for a person. On 8 November 2026, tests of three Stevens websites found them not ready for AI agents to use built-in tools. On the six pages tested that day, agents could only read the content and work the page the way a person would. In our judgment, some pages are harder for agents to read or work.

Some fixes do not depend on any new standard. They are listed below. In our judgment they would help AI agents and people who use screen readers, which read a page aloud.

WebMCP is a proposed standard for those built-in tools. This chapter makes no call on it, either way. Two key pages could not be read, so that question stays open.

### What was checked, and what it does not show

The work kept four questions apart.

**Can AI tools reach the sites?** Tests on 8 November 2026 found that the rule files on the main and online sites, which tell automated visitors what they may read, let all such visitors in. The admissions site turned away OpenAI's training crawler, a program that collects pages to train AI. Whether Stevens meant to do that is no data. How Stevens' security service treats AI visitors is also no data.

**Can they read the sites?** On 8 November 2026, two program pages showed their content without running scripts, the small programs a page runs in the browser. The campus visit page did not. It showed a loading message and no event details.

**Can they act on the sites?** Six key pages were tested on 8 November 2026 in a browser with WebMCP turned on. None offered an agent a tool to call. The five standard files that announce AI services were not found on any of the three sites. So on those six pages an agent can only read the content and work the page the way a person would. In our judgment, faults on three of the eleven pages tested make that harder.

**Does any of this affect search rank?** This was not tested, and no effect is claimed.

These tests do not show that Stevens has no AI services anywhere. Only the standard locations on three sites were checked, and internal systems were not. They do not show that no page anywhere offers a tool, because six pages were tested once each, on mobile. They did not measure any effect on rankings, traffic, links in AI answers, sign-ups or enrolment.

An earlier report, which carries no date, gave a speed score of 48 out of 100 and 1 of 2 on AI agent checks. Its page and date are not recorded, so it is not used as a measurement here.

### How Stevens appeared in AI answers

On 9 November 2026, the audit asked ChatGPT, Gemini and Google AI Mode 20 questions, five times each. This is one day's sample, from one location and in one language. It shows no trend.

On four questions naming New Jersey or New York, Stevens was named in 20 of 20 ChatGPT answers, 18 of 20 Gemini answers and 15 of 19 Google AI Mode answers. In our judgment, those questions favour schools in the region. On six broader questions, Stevens was named in 6 of 30 answers on each service.

Stevens was named in none of the 15 answers each on engineering for international students, online master's degrees in data science, and AI training for companies.

Being named is not the same as being linked. On the regional questions, answers linked to a Stevens page in 12 of 20 ChatGPT answers, 2 of 19 Gemini answers and 1 of 19 Google AI Mode answers. Ten of those 12 ChatGPT answers linked only to the home page.

Some answers linked to Stevens addresses that look like test or archive sites. Whether those should be public is no data.

### Ideas the project could look at

All four ideas are proposals. None was built or tested.

1. **Program search for AI agents.** An agent could ask for programs by level, format and subject and get links back. It would only read, and it would change nothing.
2. **Request for information, with the visitor's approval.** An agent could fill in the form, and nothing would be sent until the visitor confirmed it. These forms appear to come from an outside company. Whether that company allows this is no data.
3. **Campus visit lookup.** An agent could list visit events by date. This idea is our own judgment, drawn from the campus visit page test.
4. **An on-site helper.** It would answer only from Stevens pages and show which page it used. The online request page appears to have a chat tool already. How the two would fit together is no data. This idea is also our own judgment.

For each idea, the data source, the owner at Stevens and the visitor consent terms are no data. The site's own logs could count how often each tool is used and how often a request is confirmed or dropped. Those counts would not show any effect on enrolment.

### Where WebMCP stands

WebMCP would let a web page offer named tools to an AI agent in the browser. It is different from MCP, the Model Context Protocol, which connects AI software to separate servers.

The audit's view of WebMCP for Stevens is that it needs checking again. Seventeen outside sources behind that view had passed their review dates. Fourteen were read again on 9 November 2026. Three were not fully read. Chrome's status page could not be read. Neither could the page Chrome uses for its trials, which let websites test a new browser feature early. Both are required, so what they say is no data. A third Chrome address only sent the reader on to another page.

Whether Chrome's trial is open today, and whether Chrome will ship WebMCP, are no data.

The fourteen sources said these things on the days they were saved. The Web Machine Learning Community Group published the WebMCP report, dated 2 November 2026. It says it is a draft and is not a standard of the W3C, the group that sets web standards, or on the W3C's standards track. A public discussion page for WebKit, the engine behind Apple's Safari browser, carries the label "position: oppose". A public discussion page at Mozilla, which makes Firefox, carries the label "position: neutral". Those labels show what the pages said. They are not promises about what those browsers will do. OpenAI's page says its own version runs only in the built-in browser of the ChatGPT desktop app.

This chapter makes no call on WebMCP, either way. Only an accepted new reading of the two missing pages can change this view.

### Fixes that do not depend on WebMCP

Tests on 8 November 2026 point to four fixes. Each is a proposal, and the owner of each is no data.

1. Give every button and link a name that software can read. The campus visit page failed this test.
2. Correct errors in page structure that confuse software and screen readers. The home page, the campus visit page and the undergraduate request form had these errors.
3. Stop parts of the page from jumping as it loads. Real visitors met this on the campus visit page and the program finder page. Lab tests, run on a simulated device, found it on two request form pages.
4. Put the campus visit dates and names in the page itself, so software that does not run scripts can read them.

### What each side would be asked to bring

The CIO's office would be asked for the first decision, a named contact, the security service's settings and logs for AI visitors, and a written decision on which automated visitors each site should allow. It would also be asked whether Stevens runs any public AI service and who manages the outside vendors.

The Computer Science department would be asked for a technical lead, a way to test the ideas, and a method for reading the site's logs. These are requests. Nobody has agreed to them.

### What is still missing

Budget, staffing, timeline and owners are no data. So are the vendors' answers, the visitor consent terms and how Stevens' security service treats AI visitors. Nothing in this chapter says that Stevens, Michael Parente or William Eiers has agreed to anything.
