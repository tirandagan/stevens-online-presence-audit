# MCP readiness addendum: Stevens Institute of Technology

Assignment: [[AI Team/Sessions/assignments/2026-11-08t153724z-stevens-mcp-readiness-website-01|2026-11-08t153724z-stevens-mcp-readiness-website-01]]
Task: [[Projects/Active/Stevens online presence audit/_tasks/mcp-readiness-check|MCP readiness check]]
Method: [[Workspaces/AI Marketing Hub/Skills/Other/agent-readiness/SKILL|Agent Readiness]] and [[Workspaces/AI Marketing Hub/Skills/Other/webmcp-readiness/SKILL|WebMCP Readiness]], with the owner procedure in SEO Technical's well-known discovery reference (`Workspaces/AI Marketing Hub/Skills/seo/seo-technical/references/well-known-discovery.md`)
Follows: [[Projects/Active/Stevens online presence audit/deliverables/agent-readiness-review|Agent readiness review]] (accepted by the member on 2026-11-08)
Feeds: [[Projects/Active/Stevens online presence audit/_tasks/ai-opportunities-proposal|AI opportunities proposal]] and [[Projects/Active/Stevens online presence audit/_tasks/leadership-report|Leadership report]]
Date checked: 2026-11-08. [RAW] `run-log.json` records every request and run on that date, between 15:43:02 and 18:56:19 UTC (log times).

## 1. Finding

[INFER] **On 2026-11-08, the three Stevens sites checked (www.stevens.edu, online.stevens.edu and undergradadmissions.stevens.edu) were not MCP-ready.** That conclusion rests on three separate layers, each with its own evidence:

| Layer | What an agent would need | What was found on 2026-11-08 |
|---|---|---|
| MCP server discovery | A published file that tells an agent an MCP server, API, A2A agent or skill set exists and where it is | [FETCH] D: none of the five standard discovery files was served at its standard path on www, online or undergradadmissions (15 of 15 requests, section 3) |
| In-page WebMCP tools | Tools the page registers so an agent in the browser can call them instead of operating the page | [FETCH] X: on the six program and request-information pages tested, in a Chrome with WebMCP support turned on, no tool was registered and no form carried WebMCP annotations. [INFER] Lighthouse detected that support on all six (section 4) |
| Agents reading and operating pages | Pages an agent can reach, read and operate as a person would | [RAW] A, section 2 and checklist rows 1 to 5 and 7, not changed here: readable program pages, accessibility-tree failures on URLs 1, 3 and 9, GPTBot refused by robots.txt on undergradadmissions, and llms.txt only on online |

[INFER] On the evidence checked, no MCP server is announced at the standard paths on these three hosts, and none of the six pages tested offers an agent a tool to call. On those pages an agent can only read the content and operate the page as a person would. Section 5 gives wording for the CIO report and states what this finding does not claim.

## 2. Scope and evidence

[RAW] `deliverables/mcp-readiness/run_mcp_checks.py` (SHA-256 `654601637f64d2d44906466a41c70ed1f86766b4caa6f0f4255c230c8383de83`) made every request and run. Each one is logged in `deliverables/mcp-readiness/run-log.json` (22 rows, SHA-256 `18a055dbde8369833e5516ec6a5e58a7b7d44f876c0694ae2ca8b3863eeb1b7b` when this addendum was written). Each row records the UTC time, the request, the HTTP status or exit code, the saved file and its SHA-256. Discovery rows also record the response headers file and its hash. Raw files are under `deliverables/mcp-readiness/raw/`.

[RAW] The log shows no retries: each call ID appears once, and the script refuses a call that is already logged. It shows no form submission and no use of a key, login, paid tool or origin trial; the script has no code for any of these. [INFER] Since every request was a GET or a page load, nothing on any Stevens system was changed.

[RAW] The evidence keys, from `run-log.json` and the files it names:

| Key | Evidence | Files | Time (UTC) | Rows |
|---|---|---|---|---|
| D | 15 plain GET requests, one at a time, www then online then undergradadmissions, redirects not followed | `raw/discovery/{host}-{1..5}.body` and `.headers.json` | Log time: www 15:43:02 to 15:43:03; online and undergradadmissions 18:54:44 to 18:54:46 | 15 |
| S | Local switch probe with no network: Google Chrome 156.0.8078.80 opens a saved `file://` page with and without `--enable-features=WebMCPTesting` | `raw/switch/webmcp-probe.html`, `probe-without-switch.html`, `probe-with-switch.html` | Log time 18:54:58 | 1, `confirmed: true` |
| X | Local Lighthouse 13.4.1, mobile preset, Agentic Browsing only, `--chrome-flags="--headless=new --enable-features=WebMCPTesting"`, HeadlessChrome 156 | `raw/lighthouse/NN-mobile-webmcp.json` | Log time 18:55:17 to 18:56:19; Lighthouse `fetchTime` 18:55:06 to 18:56:09 | 6, all exit code 0 |
| A | Accepted agent readiness review and its evidence | `deliverables/agent-readiness-review.md` (SHA-256 `c3a55f5fbbd32d42ea7991a0964a8f161e33a16d53195ea9c9656cc587a197a9`) | Measurements 2026-11-08 | Not modified |
| E | The member's email to the CIO, as recorded | [[Projects/Active/Stevens online presence audit/sources/2026-11-07 member email to Michael Parente\|member email to Michael Parente]] | Sent date no data | Framing only |

**Requests made by Lighthouse itself.** [INFER] Each Lighthouse run loads the page with all its subresources, as a browser does. [RAW] The 13.4.1 `llms-txt` check requests `/llms.txt` on the page's host (local `core/gather/gatherers/agentic/llms-txt.js`). These requests are part of the approved runs. [FETCH] D: no response listed a card or catalog URL, so none was fetched.

**Switch probe.** [RAW] S: without the switch, the probe page reported `document.modelContext=false`. With it, the page reported `true`. Both ran in a secure context. [RAW] The script refuses every Lighthouse run until this probe is logged as confirmed, and the probe was logged before the first Lighthouse `fetchTime`.

## 3. Discovery files

[FETCH] D. Each path was requested once on each host. No response carried a `Location` header, so nothing redirected.

| Host | Path | Status | Content type | Bytes | Body | Conforming file present |
|---|---|---|---|---|---|---|
| www | `/.well-known/ai-catalog.json` | 404 | `text/html; charset=utf-8` | 119,897 | Site 404 page | No |
| www | `/.well-known/mcp/server-card.json` | 404 | `text/html; charset=utf-8` | 119,897 | Site 404 page | No |
| www | `/.well-known/api-catalog` | 404 | `text/html; charset=utf-8` | 119,897 | Site 404 page | No |
| www | `/.well-known/agent-card.json` | 404 | `text/html; charset=utf-8` | 119,897 | Site 404 page | No |
| www | `/.well-known/agent-skills/index.json` | 404 | `text/html; charset=utf-8` | 119,897 | Site 404 page | No |
| online | `/.well-known/ai-catalog.json` | 200 | `text/html; charset=utf-8` | 120,883 | Online home page (soft 404) | No |
| online | `/.well-known/mcp/server-card.json` | 200 | `text/html; charset=utf-8` | 120,883 | Online home page (soft 404) | No |
| online | `/.well-known/api-catalog` | 200 | `text/html; charset=utf-8` | 120,883 | Online home page (soft 404) | No |
| online | `/.well-known/agent-card.json` | 200 | `text/html; charset=utf-8` | 120,883 | Online home page (soft 404) | No |
| online | `/.well-known/agent-skills/index.json` | 200 | `text/html; charset=utf-8` | 120,883 | Online home page (soft 404) | No |
| undergradadmissions | `/.well-known/ai-catalog.json` | 404 | `text/html; charset=utf-8` | 6,849 | "Not Found" page | No |
| undergradadmissions | `/.well-known/mcp/server-card.json` | 404 | `text/html; charset=utf-8` | 6,849 | "Not Found" page | No |
| undergradadmissions | `/.well-known/api-catalog` | 404 | `text/html; charset=utf-8` | 6,849 | "Not Found" page | No |
| undergradadmissions | `/.well-known/agent-card.json` | 404 | `text/html; charset=utf-8` | 6,849 | "Not Found" page | No |
| undergradadmissions | `/.well-known/agent-skills/index.json` | 404 | `text/html; charset=utf-8` | 6,849 | "Not Found" page | No |

What the bodies show:

- [FETCH] D, www: all five bodies are byte-identical (SHA-256 `8d149dc1534546677f586e81d99d04eed3c954ab4572066ff97461757c64c350`). Each has the title "404 Page Not Found | Stevens Institute of Technology". The headers show `x-powered-by: Next.js` and `Server: cloudflare`.
- [FETCH] D, online: all five bodies are 120,883 bytes and have the title "Stevens Online | Online Master's Degrees & Certificates". Each has a canonical link to `https://online.stevens.edu/`. The five hashes differ only in a hex token in the body; [INFER] that token likely changes with each response.
  - [RAW] The frozen task criteria and the owner procedure count a 200 response as a file only when its content type and body match the file's format. An HTML page served at a discovery path is therefore a soft 404, not a file.
  - Whether other missing paths on online also return the home page with 200 was not tested.
- [FETCH] D, undergradadmissions: all five bodies are 6,849 bytes, with the title "Not Found". There are two body hashes of the same size, one for paths 1 to 3 and one for paths 4 and 5.
- [FETCH] D: all fifteen bodies were `text/html`; none was JSON or a linkset. [RAW] The reference records a required content type only for the API Catalog (`application/linkset+json`).

**Owner procedure, step 1.** [RAW] The reference's first step is to confirm that the site runs the service a file would describe (an API, an MCP server, an A2A agent or a skill set), and to record "not applicable" if it does not. Whether Stevens operates any such public service is `no data`. [INFER] These results show that none is announced at the standard paths on these three hosts. They do not show that no such service exists anywhere.

**What each file is, and how settled its specification is.** [RAW] Maturity comes from the reference, which checked its rows on 2026-09-25 UTC and re-read SEP-2127 on 2026-10-24:

| File | Specification and maturity (as recorded) | Reference re-check date | Status today |
|---|---|---|---|
| `/.well-known/api-catalog` | [RAW] RFC 9727, IETF Proposed Standard, IANA-registered; requires `application/linkset+json` | 2027-03-26 | Current |
| `/.well-known/agent-card.json` | [RAW] A2A Agent Card, IANA-registered (permanent) | 2026-12-01 | Current |
| `/.well-known/agent-skills/index.json` | [RAW] Cloudflare vendor draft 0.2.0, not registered | 2026-12-01 | Current |
| `/.well-known/ai-catalog.json`, then the card it lists | [RAW] MCP Server Card proposal (SEP-2127), merged on 2026-10-06 and still labelled "in-review" as of 2026-10-24; not part of the released MCP 2026-07-28 specification; contested | 2026-10-26 | `needs_reverification` |
| `/.well-known/mcp/server-card.json` | [RAW] Older path; the reference records that a Cloudflare scanner's guide still tells sites to serve the file there. Not the proposal's path | 2026-10-26 | `needs_reverification` |

[INFER] Whatever the MCP proposal's current status, the result does not change: neither its path nor the older scanner path serves a file on any of the three hosts.

## 4. WebMCP detection runs

[FETCH] X. Each run used Lighthouse 13.4.1 with the mobile preset (`formFactor: mobile`), only the Agentic Browsing category, and headless Chrome 156 launched with `--enable-features=WebMCPTesting`. No run reported a warning, and each final URL equals the URL requested.

| # | URL | Support detected [INFER] | `webmcp-registered-tools` | Tools listed | `webmcp-form-coverage` | `webmcp-schema-validity` | Fraction |
|---|---|---|---|---|---|---|---|
| 4 | https://www.stevens.edu/academics/program-finder | Yes | informative, no details | None | not applicable | not applicable | 2/2 |
| 6 | https://online.stevens.edu/explore-programs/ | Yes | informative, no details | None | not applicable | not applicable | 3/3 |
| 8 | https://www.stevens.edu/admission-aid/request-information | Yes | informative, no details | None | not applicable | not applicable | 2/2 |
| 9 | https://www.stevens.edu/admission-aid/undergraduate-admissions/request-undergraduate-info | Yes | informative, no details | None | informative, 1 form missing annotations (not counted) | not applicable | 0/2 |
| 10 | https://www.stevens.edu/admission-aid/graduate-admissions/request-graduate-info | Yes | informative, no details | None | informative, 1 form missing annotations (not counted) | not applicable | 1/2 |
| 11 | https://online.stevens.edu/request-information/ | Yes | informative, no details | None | informative, 1 form missing annotations (not counted) | not applicable | 3/3 |

How "support detected" is read:

- [RAW] In the local 13.4.1 install, `core/gather/gatherers/webmcp.js` sets `isSupported` only when `navigator.modelContext` or `document.modelContext` exists and the browser accepts the `WebMCP.enable` protocol command.
- [RAW] `core/audits/webmcp-registered-tools.js` returns "not applicable" only when `isSupported` is false. When support exists and no tool is registered, it returns score 1 with no details.
- [FETCH] X: every run returned "informative" with no details, never "not applicable". [INFER] So support was detected on all six pages, and the tool list was empty.
- [RAW] A's evidence: in the accepted review's runs without the switch, the same audit was "not applicable" on URLs 4 and 9 (`deliverables/agent-readiness/raw/lighthouse/04-mobile.json` and `09-mobile.json`).

Forms:

- [FETCH] X: URLs 9, 10 and 11 each have one form with neither a `toolname` nor a `tooldescription` annotation. Their `action` attributes point to `undergradadmissions.stevens.edu/register/form` (URL 9) and `gradadmissions.stevens.edu/register/form` (URLs 10 and 11), and each form sits inside a `slate-form` wrapper.
- [INFER] That fits the accepted review's reading ([RAW] A, section 6) that these are Technolutions (Slate) forms rendered in the page.
- [RAW] In 13.4.1, `webmcp-form-coverage` is "not applicable" when Lighthouse finds no form, or when no form lacks both annotations (local `core/audits/webmcp-form-coverage.js`).
  - [INFER] On URLs 4, 6 and 8 Lighthouse found no form. A fully annotated form would have appeared as a declarative tool, and none did. A partly annotated form would have raised a schema issue, and `webmcp-schema-validity` raised none.
  - Forms that Lighthouse's form gatherer cannot see, such as forms inside an iframe, are outside this check.
- [RAW] `webmcp-schema-validity` is "not applicable" when no tools are registered and no schema issues are raised (local `core/audits/webmcp-schema-validity.js`), which matches all six runs.

What changed from the accepted review:

- [RAW] A, checklist rows 10 and 11, recorded that no WebMCP tools or annotations were found in the three served HTML bodies (URLs 3, 5 and 7), and `no data` for other pages. [INFER] For URLs 4, 6, 8, 9, 10 and 11 that `no data` is now: no tool registered at the time of analysis and no annotated form, with support detected. URLs 3, 5 and 7 stay as the review left them (no tools in the served HTML, script-registered tools `no data`), and URLs 1 and 2 stay `no data`.
- [RAW] A, checklist rows 14 and 15, marked the API Catalog and MCP Server Card rows not applicable because no evidence was supplied. [FETCH] D now supplies that evidence for the API Catalog, MCP Server Card and Agent Skills paths, and adds the A2A Agent Card. OAuth metadata was not requested.
- [FETCH] X and [RAW] A: the Agentic Browsing fractions are unchanged on all six URLs. [INFER] With no tools and no annotated forms, the WebMCP audits still do not count, so turning support on changed no fraction.
- [FETCH] X and [RAW] A: URL 10's category score moved from 0.66 to 0.57, because its layout-shift (CLS) value changed between runs, from 0.346 (score 0.32) to 0.519 (score 0.15). [INFER] That is run-to-run variance, not an effect of WebMCP.

**The member's email, as framing.** [RAW] E reports Stevens at 1 of 2 Agentic Browsing checks and Be Prepared Solutions, the member's own business, at 6 of 6. The email itself says the fractions are not directly comparable rankings.

- [RAW] verify.md records the 13.5.0 counting rules. Registered-tools never counts. Form coverage counts only when every form is annotated. Schema validity counts only when tools are registered. Those rules were due for a re-check on 2026-11-04 and are `needs_reverification`. The 13.6.0 rules, the version the accepted review's PageSpeed runs used, may differ and are `no data`.
- [INFER] If those rules still hold, a 6 of 6 needs the WebMCP audits to count, which means tools are registered and forms annotated. Until the Stevens pages tested register tools and annotate their forms, they cannot reach that count. The Lighthouse version behind the email's figures is `no data`.

[INFER] The email is the reason for this check and the framing for the pilot proposal. It is not evidence of either site's readiness.

## 5. For the CIO report

Suggested wording, [INFER] from D, X and A, at the strength the evidence supports:

> As of 8 November 2026, Stevens' main websites (www.stevens.edu, online.stevens.edu and undergradadmissions.stevens.edu) are not MCP-ready. None of them publishes, at the standard paths, any of the five standard files that let an AI agent discover an MCP server, API, agent or skill set. Six key program and request-information pages were tested in a browser with WebMCP turned on. None of them offers an agent a tool to call, and none of the three request-information forms carries WebMCP annotations. On the evidence checked, AI agents can use these sites only by reading pages and operating them as a person would.

What this finding does not claim:

- [INFER] That Stevens runs no MCP server or API anywhere. Only the standard paths on three hosts were checked. Other hosts were not checked, such as `gradadmissions.stevens.edu`, which [FETCH] X shows two of the forms post to, and neither were internal systems.
- [INFER] That no page anywhere registers a tool. [RAW] Six pages were tested once each, on mobile. Tools a page registers only after a visitor interacts are not seen.
- [INFER] Any effect on rankings, traffic, AI citations, conversions or enrolment. None is measured or claimed.

[RAW] A, section 6: the candidate pilot actions are program discovery, and request information with visitor confirmation. That section's fit verdict stays `needs_reverification` (see section 6 below).

## 6. Sources past their review dates

- [RAW] The WebMCP Readiness verification contract (`webmcp-readiness/evals/evals.json`) has 20 sources.
  - 17 of them had review dates of 2026-11-02 or 2026-11-04. Both dates have passed, and those sources were not re-fetched, so the contract's rule `needs_reverification_until_primary_refetch` applies.
  - Those 17 cover the specification's maturity, browser and client support, the Chrome origin-trial range, and Chrome's WebMCP and Lighthouse documentation; A, section 6, gives the details.
  - The other three stay current until 2026-12-30: webmcp pull request 184, issue 101 and the Edge origin-trial page.
- [RAW] verify.md's record of the Lighthouse Agentic Browsing audits and their 13.5.0 counting rules was due for a re-check on 2026-11-04 and is `needs_reverification`. The section 4 statements about 13.4.1's behaviour come from the local install's own source files and do not depend on that record. The 6-of-6 inference in section 4 does depend on it.
- [RAW] The MCP Server Card and AI Catalog rows in the discovery reference were due for a re-check on 2026-10-26 and are `needs_reverification`. The API Catalog, A2A and Agent Skills rows are current.
- [INFER] The testing switch shows what a browser with WebMCP support would find on these pages. It does not show whether visitors' browsers have WebMCP today, which rests on the stale sources above.

## 7. Limits

- [RAW] One request per host and path, and one Lighthouse run per URL, all on 2026-11-08 (`run-log.json`). A later change to any site is not reflected.
- [RAW] Lighthouse 13.4.1 has no `ard-schema` audit (local `core/config/default-config.js`), so Agent Resource Discovery results are `no data`. The 13.5.0 and 13.6.0 behaviour of the WebMCP audits was not run.
- [RAW] `webmcp-registered-tools` lists tools registered at the time of analysis only (its audit description in the local install). [INFER] Registration after a click, a login or a form step is not seen.
- Permissions-Policy headers:
  - [FETCH] D: online's responses carry `permissions-policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()`. The www and undergradadmissions discovery responses carry no Permissions-Policy header.
  - [INFER] from D and [RAW] verify.md (`needs_reverification`): that policy does not name the `tools` feature, so it would not block tools.
  - Headers on the six tested pages themselves were not captured separately.
- Any change to a Stevens site, such as publishing a discovery file, adding tools or annotating forms, is a separate decision for Stevens. No change is proposed here beyond the candidate actions already listed.
