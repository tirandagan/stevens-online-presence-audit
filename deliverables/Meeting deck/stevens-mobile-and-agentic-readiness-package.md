# Package: Mobile & Agentic Readiness for stevens.edu (meeting deck)

Not reader-facing. This package records where every figure on the deck comes from, what was fetched anew, what was checked, and what the deck does not claim. The deck itself is `deliverables/Meeting deck/stevens-mobile-and-agentic-readiness.pptx`, 16 slides, 16:9, built on 3 December 2026 UTC. On the member's request of 3 December 2026 the opening two slides were merged into one. A slide on the technology seen, the access needed and the working approach was added as slide 15, keeping the count at 16 for a Teams meeting with Alexis Watson, Associate Director, Platform Integration and Automation, Division of Information Technology, Stevens Institute of Technology.

## 1. Inputs

Every Stevens figure traces to one of the four accepted deliverables below. SHA-256 computed with `shasum -a 256` on 2026-12-03 UTC and matching the values the V3 package and the earlier Results record.

| Key | File | SHA-256 | Accepted via |
|---|---|---|---|
| V3 | `deliverables/leadership-report-v3.md` | `fe7fac30d12f71e97c399146d89114296fc42bd5276214e9bb2fd0b0ecb5f973` | Result `2026-11-10t143609z-stevens-report-v3-strategy-01-result`, accepted 2026-11-10 |
| AR | `deliverables/agent-readiness-review.md` | `c3a55f5fbbd32d42ea7991a0964a8f161e33a16d53195ea9c9656cc587a197a9` | Result `2026-11-08t122958z-stevens-agent-readiness-pagespeed-website-02-result` |
| MCP | `deliverables/mcp-readiness-addendum.md` | `e3af0fcdc7ddfecd829da7176fc6536848cdad524c5bfb3f3aa4bf8e3e86d8e6` | Result `2026-11-08t153724z-stevens-mcp-readiness-website-01-result` |
| AIP | `deliverables/ai-opportunities-proposal.md` | `3d3d3dea1352a5f51f9babef2d5c55f9fdef42eeb76b28fe2c045c9634d9e1d4` | V3 package inventory |
| LDR | `deliverables/stevens-leaders-for-audit-findings.md` | `93c384850a814f0c3ddac5709f037a5115365dd2d3392649be2424a016a75fed` | V3 package inventory (used only for Alexis Watson's title, superseded by the email thread) |

Member-supplied sources, this task only:

- `sources/2026-12-03 Email thread with Alexis Watson and Michael Parente.md` `[RAW]`: the thread the member pasted on 3 December 2026. Gives Alexis Watson's title and team, Vincent Scordo's team, the 13 November forwarding, the Teams format.
- `sources/2026-12-03 Chrome Lighthouse agentic browsing docs.md` `[FETCH]`: Chrome's Agentic Browsing documentation read on 3 December 2026 by a web-fetch subagent. Used only for how Google scores the category and the audit list its documentation now shows (the ard.json addition). Not used for any Stevens figure. This is the one new fetch of the task.

No new Stevens measurement, crawl, PageSpeed run, AI question or paid call was made.

## 2. Source ledger by slide

GL-007 labels: `[RAW]` saved accepted file; `[FETCH]` page read for this task; `[INFER]` judgment from the named evidence. Dates are the measurement dates the sources state.

| Slide | Claim on the slide or in its notes | Label | Source | Limitation |
|---|---|---|---|---|
| 1 | Presenters and William Eiers' title | `[RAW]` | V3 title block (criterion c1 of the V3 task) | None |
| 1 | Alexis Watson, Division of Information Technology | `[RAW]` | Email thread, signature | Pronouns they/them per signature; the deck uses the name only |
| 1, 2 | Michael Parente forwarded the report to Alexis Watson and Vincent Scordo on 13 November 2026; platform team supports infrastructure, Digital Strategy and Engagement supports content | `[RAW]` | Email thread, message 1 | Whether Vincent Scordo attends: no data |
| 2 | Stevens did not commission the work (slide text) | `[RAW]` | V3 "How this analysis was done" | The member asked on 3 December 2026 for the "nothing has been agreed" callout to come off this slide; slide 14 still carries it |
| 2 | 5,900 pages, 700,000 links, three sites, 22 PageSpeed runs, 300 AI questions; 7, 8 and 9 November 2026 | `[RAW]` | V3 executive summary and "How this analysis was done"; the cover note of 10 November restates the same figures | "About 5,900" and "roughly 700,000" in V3; the deck shows them as round figures |
| 2 notes | Crawl read 6,000 main site pages then linked pages, plus online site and visit page; 20 questions five times each of three tools | `[RAW]` | V3 "Site issues and SEO" opening; "How AI tools name and link Stevens" | One day's sample, one location, one language |
| 3 | Eleven phone and desktop lab scores; middle 30 and 65; ten of eleven under 50 on phones; 8 November 2026 | `[RAW]` | V3 "Lab scores" table and the sentence below it | Each score is one simulated load |
| 4 | Tap response 302 ms main, 238 online, target 200; three in four visits at or under; program finder 572 ms phone and about 14 MB; layout shift 0.42 campus visit phone, target 0.1; forms 0.343 and 0.519 lab; loading passes | `[RAW]` | V3 "What real visitors get" | 28-day rolling window with no start and end dates; three of eleven pages have own real-visitor data; cause of page size not traced |
| 5 | Reach, read and act findings; admissions turns away OpenAI's crawler; campus visit page loading message; llms.txt only on online; none of six pages offers a tool; three forms lack labels; 15 of 15 discovery files missing; six pages once each on mobile; internal systems not checked | `[RAW]` | V3 "Can AI tools reach the sites?", "Can they read the sites?", "Can they act on the sites?" | Only standard locations on three sites were checked |
| 6 | Lighthouse Agentic Browsing shows a fraction, not 0 to 100; experimental and based on proposed standards; Chrome 150 or later; WebMCP checks need the origin trial | `[RAW]` | V3 "Google's new AI checks" | Same on the Chrome page read 3 December 2026 `[FETCH]` |
| 6 | The six checks in the version run on 8 November 2026 | `[RAW]` | AR section 2 columns: agent-accessibility-tree, cumulative-layout-shift, llms-txt, three WebMCP audits (`webmcp-form-coverage`, `webmcp-registered-tools`, `webmcp-schema-validity`), Lighthouse 13.4.1 | The slide's plain-language names are this package's rendering of those audit ids |
| 6 | Google's documentation now also lists an ard.json check | `[FETCH]` | Chrome docs source note, 3 December 2026 | The pages state no count; "six" is the saved run, not a Google figure |
| 6 notes | A page shows 6 of 6 only when all six apply and pass; the aim is to gather data and give useful signals | `[INFER]` from AR section 2 and `[RAW]` V3 "Google's new AI checks" | The member's earlier "6 of 6" referred to the member's own site and is not shown (V3 criterion c10) |
| 7 | Six pages with fractions 2 of 2, 3 of 3, 2 of 2, 0 of 2, 1 of 2, 3 of 3, all "None" for tools; tool checks did not count; two forms failed on page jumping; undergraduate form also failed structure; only online pages had the llms.txt check; mobile and desktop same fraction (the switch and no-switch runs are in the "7 notes" row below) | `[RAW]` | V3 "Google's new AI checks" table and paragraph; AR section 2 | Pages tested once each |
| 8 | MCP and WebMCP definitions; today an agent can only read and click as a person would; visibility effect not measured; Chrome's documentation says an AI tool must visit a site to know it has tools (V3 quotes "Clients and browsers must visit a site directly") | `[RAW]` | V3 "AI readiness" opening, "Can they act on the sites?", "What we do not claim" | The quotation in "What we do not claim" is from Chrome documentation saved 9 November 2026 |
| 9 | Program discovery: level, format and subject; links back; read only; same data source as the page; where we would start; data source and owner not known; logs could count calls | `[RAW]` | AIP section 5 Proposal 1; V3 stage three idea 1 | Not built, not tested |
| 10 | Campus visit lookup by date range; read only; page shows a loading message and no events; 0 of 2 on agent checks; booking needs confirmation; events system not known; outside portal not named | `[RAW]` | AIP section 5 Proposal 3; V3 stage three idea 2 and "Can they read the sites?"; AR section 2 row 3 | Page 3 was not among the six WebMCP-tested pages |
| 11 | Request information: prepare, show, confirm; nothing sent on the agent's say-so; forms appear to come from an outside vendor; consent wording and destination not known; logs count prepared, confirmed, cancelled; a confirmed count is a log count and says nothing about enrollment | `[RAW]` | AIP section 5 Proposal 2; V3 stage three idea 3 | Slide 11 says "an outside vendor"; slide 15 names Technolutions Slate with "appears to", as AIP infers it |
| 12 | Chrome status as of 10 November 2026: a proposal being developed in an open group before any formal standard (V3: "incubated in a Community Group, an open group that develops an idea before any formal standard"); Chrome's plan estimates a developer trial from version 146; origin trial 149 to 162, active; "Will ship enabled for all users"; no shipping version; Firefox and WebKit, the engine behind Safari, "No signal"; WebKit "position: oppose", Mozilla "position: neutral"; OpenAI's version only in the ChatGPT desktop app's browser; judgment to test small and not depend; stages one and two need no WebMCP; notes: "no signal from Firefox or WebKit, and the other signals are unclear" | `[RAW]` | V3 "Where WebMCP stands" | Trial terms and end date not read; labels are what pages said, not promises |
| 12 notes | "Chrome's status page shows no signal from Firefox or WebKit, and the other signals are unclear" | `[RAW]` | V3 "Where WebMCP stands": "No signal" from Firefox and WebKit; "the signals from other browsers are unclear" | Labels as saved on 9 and 10 November 2026 |
| 13 | Items 1, 3, 4, 8, 9, 11, 13, 16, 19 with their counts and severities | `[RAW]` | V3 punch list table and items; counts from "Broken links" (1,480 on 816), "What real visitors get" (302 ms, 0.42), "Housekeeping" (3 test pages, 5 placeholder pages, 5,711 sitemap dates, 891 pages with http links, 47 temporary redirects), "The admissions site" (GPTBot block), "A hidden page label" (15 of 19), "Possible test copies" (stage, stage2, web) | The split between the platform team and the content team is `[INFER]`, stated on the slide as "our reading"; V3 names offices, not teams |
| 13 notes | 1,383 of 1,480 broken links are in news articles | `[RAW]` | V3 "Broken links" | None |
| 13 | Content items sit with Vincent Scordo's team | `[INFER]` from the email thread (content team) and V3 owners "communications" | Discussion point, not a finding |
| 14 | Three stages and their contents; first-stage ask (named contact; read access to traffic reports, Google Search Console, settings and logs for AI visitors); what the authors bring; nothing agreed; budget, staffing, timeline unknown; each stage stands alone | `[RAW]` | V3 "The proposed partnership", stages one to three, "What is still missing" | None |
| 14 notes | Stage one covers items 1, 2, 3, 12; stage two 11, 16, 19; stage three 18; "The other IT items, 4, 8, 9 and 13, are upkeep outside the stages" | `[RAW]` | V3 "How the punch list fits": "The other items are upkeep that Stevens can take up separately" | None |
| 1 | "Prepared December 2026" | `[RAW]` | Build date of this deck, 3 December 2026 | The meeting date is no data and is not stated |
| 1 notes | Stevens figures are from 7 to 10 November 2026, plus one documentation check on 3 December | `[RAW]` | V3 measurement dates; Chrome docs source note | None |
| 2 | "Round figures. No traffic data and no internal access. Stevens did not commission this work. Each finding in the report carries its own date and its limits." | `[RAW]` | V3 "How this analysis was done": 7,090 web addresses read, about 5,900 pages with text, 701,774 links counted with repeats | The slide rounds; the lead line says so |
| 7 notes | The fractions come from runs without the WebMCP switch; a second run with the switch on found no tool registered on any of the six pages | `[RAW]` | AR section 2 (local Lighthouse 13.4.1, no testing flag, WebMCP audits N/A); MCP section 4 (Chrome with WebMCP support on, no tool registered, no form annotations) | Pages tested once each |
| 13 | "At least 3 test pages, 5 placeholder pages" | `[RAW]` | V3 "Housekeeping" | None |
| 15 | Front end: Next.js on the main site | `[RAW]` | MCP section 3: header `x-powered-by: Next.js` on www; initial capture pack: `/_next/` file paths and `data-next-head`; chosen pages capture pack: `__NEXT_DATA__` block on 18 of 18 pages | Observed on www only; the online site's front end was not identified |
| 15 | Edge: Cloudflare in front of the main and online sites; Vercel caching headers too; reading: Cloudflare in front of Vercel | `[RAW]` and `[INFER]` | AR section 4 row 6: headers `Server: cloudflare`, `CF-RAY` and `x-vercel-cache` on URLs 5 and 7, no CDN header on URL 3; SEO health audit F6: both hosts served through Cloudflare; AR's own reading "www and online are served through Cloudflare in front of Vercel" | A header reading, not a supplied architecture |
| 15 | Content system: 485 pages carry a page template name in their address; which system not recorded | `[RAW]` | V3 "Housekeeping": "On 485 pages the address carries the name of a page template rather than the subject" | No source names the system |
| 15 | Forms: Technolutions Slate appears to serve the request forms | `[INFER]` | AR section 6: scripts from `fw.cdn.technolutions.net`; MCP section 4: forms post to the admissions hosts | Vendor inferred from script hosts |
| 15 | learnwise.ai chat widget on the online request page; visit portal vendor unknown | `[RAW]` | AR section 6 and online capture pack (learnwise.ai scripts and stylesheets); AIP Proposal 3 (portal vendor no data) | None |
| 15 | Middleware, database, code repository: not visible from outside | `[RAW]` | No saved file records any of them | Stated as no data |
| 15 | Access list: repository mirror or branch; Search Console; Analytics 4 and Tag Manager, which the saved page tests show on the main and online sites; Cloudflare bot and firewall settings and verified-bot logs; hosting logs and cache settings; staging copy; vendor contacts | `[INFER]` | V3 stage one ask (traffic reports, Search Console, settings and logs for AI visitors from the service that screens web traffic); V3 stage three (staging copy, vendor contacts); AR section 4 row 6 (Cloudflare bot and WAF settings and verified-bot logs); checklist batch 04 (Search Console, Bing, GA4, CDN and WAF logs as needed access); the member's request of 3 December 2026 (repository mirror, Tag Manager, Analytics 4); AR section 1 row K's saved PageSpeed runs (`agent-readiness/raw/psi-key/NN-mobile.json` and desktop), which record `googletagmanager.com/gtm.js?id=GTM-WZCLP6` on the main site pages, `gtm.js?id=GTM-MFCT65FZ` on the online pages and `gtag/js?id=G-F3YFVCKB9Z` on both | The admissions campus visit page shows neither; the ids are read from the saved runs of 8 November 2026 |
| 15 | Working approach: confirm the stack; branch and pull request; staging only; the same checks each change; content through the content team; vendors through tickets | `[INFER]` | V3 stage one ("Stevens' web team would make any change to a live site"), stage three (staging copy), "What could be measured before and after"; the member's direction of 3 December 2026 (branch of the site repository) | A proposal; whether Stevens keeps a repository is no data |
| 16 | Four questions for the meeting | `[INFER]` | From V3 stage asks (named contact, staging copy, which tools) and the member's direction of 3 December 2026 | Questions, not claims |
| 16 | Measures to repeat: dead links, agent checks on the same six pages, tap response, page jumping | `[RAW]` | V3 "What could be measured before and after" | No particular figure is promised |

## 2a. Footnote links

On 3 December 2026 the member asked for numbered footnote links on every slide to the pages referenced, so a page such as the program finder can be opened during the call. Slides 2 to 15 carry a footnote line of numbered, clickable page names. The addresses are the eleven tested URLs recorded in AR section 1 `[RAW]`, the admissions `robots.txt` and online `llms.txt` addresses AR section 1 rows R and T fetched `[RAW]`, and the three Chrome pages named in V3's sources `[RAW]` (`sources/2026-11-10 Chrome status pages for WebMCP.md` and the Lighthouse scoring page cited in the cover note of 10 November 2026).

| Short name on the slides | Address |
|---|---|
| Main site home | https://www.stevens.edu/ |
| Online site home | https://online.stevens.edu/ |
| Campus visit page | https://undergradadmissions.stevens.edu/portal/campus-visit |
| Program finder | https://www.stevens.edu/academics/program-finder |
| CS master's (main) | https://www.stevens.edu/program/computer-science-masters |
| Program search (online) | https://online.stevens.edu/explore-programs/ |
| CS master's (online) | https://online.stevens.edu/online-masters-computer-science-mscs/ |
| Request information (main) | https://www.stevens.edu/admission-aid/request-information |
| Undergraduate request form | https://www.stevens.edu/admission-aid/undergraduate-admissions/request-undergraduate-info |
| Graduate request form | https://www.stevens.edu/admission-aid/graduate-admissions/request-graduate-info |
| Request information (online) | https://online.stevens.edu/request-information/ |
| Admissions robots.txt | https://undergradadmissions.stevens.edu/robots.txt |
| Online site llms.txt | https://online.stevens.edu/llms.txt |
| Google's Agentic Browsing scoring page | https://developer.chrome.com/docs/lighthouse/agentic-browsing/scoring |
| Chrome status page for WebMCP | https://chromestatus.com/feature/5117755740913664 |
| Chrome origin trials | https://developer.chrome.com/origintrials/ |

Slide 3's chart rows are numbered 1 to 11 to match that slide's footnote. Slide 5's footnote says which five entries are rule files and pages read and which six are the key pages tested for tools. Slide 7's footnote follows the table order. The addresses were not re-fetched for this task; pages can have changed since November 2026.

The check script treats a footnote line of links as a list, not a sentence, so the 20-word sentence rule is not applied to it. The label patterns are still applied to it.

## 3. What the deck leaves out, and why

- The member asked for an example of "the course catalog". No accepted finding or proposal covers a catalog lookup, so the deck uses the three proposals the report holds: program list, campus visit dates and request for information. A catalog lookup would follow the same read-only pattern as illustration 1, and adding it is the member's call.
- The on-site assistant idea (AIP Proposal 4, V3 stage three idea 4) is left out to keep the three illustrations to the "without leaving the chat" pattern the member asked for.
- Marketing, brand, audience and peer-messaging findings are absent, as V3 criterion c2 requires.
- The member's own site and its undated earlier figures are absent, as the task's criterion c3 requires.
- The seven peer schools appear nowhere, since the slide set skips the AI-answer comparison table.

## 4. Checks run

| Check | Result | Where |
|---|---|---|
| Sentence-length and internal-label check (`stevens-mobile-and-agentic-readiness-check.py`) on the final file | 16 slides, 0 findings, passed | `stevens-mobile-and-agentic-readiness-check-log.json` |
| pptx validation script from the slide-building skill (`scripts/office/validate.py`) | All validations passed | Run on 3 December 2026 on the final file |
| Visual check | Each of the 16 slides exported to PDF through Microsoft PowerPoint on the member's Mac and rendered to an image, after every build. After the first build, the images showed a crowded heading on slide 7, long titles on slides 10 and 12, and invisible number circles on slide 16, all corrected. Later builds were checked for the footnote lines, the slide 5 spacing, the slide 2 change, the merged slide 2 and the new slide 15 | Session artifacts |
| Humanize pass | The `humanize:humanize` skill's gate run on all slide text and notes: 0 em dashes, 0 semicolons, 0 curly quotes, 0 banned words | Recorded here; the member asked for this on 3 December 2026 |
| Fonts and colours | Saira for headings, IBM Plex Sans for body, Stevens red `#A32638`, white and the neutral greys of the V3 Word copy; the word STEVENS set as text on the two red slides; no logo file used | Theme written into the file |

## 5. What this deck does not claim

- That any tool exists, was built or was tested at Stevens.
- That MCP or WebMCP makes Stevens more visible to chatbots or AI models.
- Any ranking, traffic, application or enrollment outcome.
- That Stevens, Michael Parente, Alexis Watson, Vincent Scordo, Hammad Ali, the Computer Science department or William Eiers has agreed to anything, or that William Eiers has reviewed the deck.
- A date, length or attendee list for the meeting: no data.

Nothing is sent, shared, uploaded or published by this task. The member decides any delivery.
