# AI search visibility: Stevens Institute of Technology and seven peers

Task: [[Projects/Active/Stevens online presence audit/_tasks/ai-search-visibility|AI search visibility]]. Assignment: [[AI Team/Sessions/assignments/2026-11-08t020000z-stevens-ai-search-seo-05|2026-11-08t020000z-stevens-ai-search-seo-05]]. Method: [[Workspaces/AI Marketing Hub/Skills/seo/seo-geo/SKILL|SEO GEO]]. Labels follow [[GL-007 Evidence Labels]].

## 1. Frozen inventory

Every platform observation below comes from the saved results of the one paid run listed here. Nothing was fetched, called or logged into for this report. `M <key>` is a key path in `deliverables/ai-search-data/visibility-metrics.json`. `R raw/<file>` is a file in the results folder's `raw/` directory. `analyze_visibility.py` in the same folder computes M from those files, checks each one against the manifest and refuses a mismatch.

| Item | Value |
| --- | --- |
| Plan revision | `deliverables/ai-visibility-plan.md`, SHA-256 `b1160137badaa484dde7db7a4a22cda3f72a994c106aaf9ab9d8cb89429f94e2`. Amended by `ai-visibility-plan-addendum-01.md` (`9c95b115cce909b182ca92e59755d470cafefe76cef34d954235d03fc16c34e7`) and `ai-visibility-plan-addendum-02.md` (`6012b76082b873b7d2a3be70adb617ec7058a66b779224348e0eadd8ab80c6df`) |
| Approval records | `AI Team/Approvals/queue/2026-11-09-stevens-dataforseo-ai-visibility-run.md` (the plan at that SHA-256, decided 2026-11-09T00:32:07Z), `…-run-02.md` (with addendum 01, 01:17:25Z) and `…-run-03.md` (with addendum 02, 01:26:44Z). Each is `status: approved` before the paid calls it covers |
| Run, UTC | First log entry 2026-11-09T00:33:08Z. First paid call 2026-11-09T00:34:15Z, last paid call 2026-11-09T01:51:30Z. Last log entry 2026-11-09T01:51:31Z. M `run.ledger`, `run.logs` |
| Results folder | `deliverables/ai-visibility-run/20261109T0040Z/` |
| Manifest | `manifest-2.sha256`, SHA-256 `b543169e3d7b180710acb6413ada25e039be5d3f6b601744d88049d2db34611d`. The script checked 320 files against it: 300 answer files, 16 database lookups, `ledger.csv`, `ledger-2.csv`, `run-log.md` and `run-log-2.md`. Files outside the manifest, and the `.post.json` and `ready/` files, are not used |
| Platforms | ChatGPT (E1), Gemini (E2), Google AI Mode (E3), one answer per ask; United States, English. Database of past answers (E4), by school website. `no data`: Google AI Overviews asked directly, Perplexity and Claude (plan, Platforms table) |
| Asks | 300 (20 queries × 5 repeats × 3 platforms) plus 16 database lookups; 316 paid calls in total. M `denominators`, `run.ledger.paid_calls` |
| Dates | All 300 asks on 2026-11-09 UTC. Three pilot answers (q19 repeat 1) came about an hour before the rest and are in `ledger.csv`; the other 297 are in `ledger-2.csv`. M `run.ask_timing`. Each ask's time is in Appendix A |
| Money | [RAW] Balance 37.501496 to 33.983496: **$3.518** charged. The ledger total $3.5192 includes $0.0012 reported on the first attempt's Google AI Mode collection, which was not charged (addendum 02). The responses reported $3.638 in all, because every Google AI Mode collection repeats its task price in `cost` ($0.0012 on the first attempt, $0.1188 on the 99 later collections); those collection amounts were not charged. The "reported 0.1188" on the run log's e3 reconcile line is the counted amount, the 99 submissions, not all that the responses reported. M `run.ledger`; `R run-log-2.md`; `R ledger-2.csv` |

Evidence labels. Saved run results are `[RAW]`. The price page was fetched by another session on 2026-11-08 and is read here as a saved file, so it is `[RAW]` too (its fetch log: `deliverables/ai-visibility-plan-fetch-log.md`). No `[FETCH]` label appears because this task fetched nothing. Inference is `[INFER]`. Absent evidence is `no data`.

## 2. What the evidence shows, in short

- **Questions naming a region** (q01, q05, q10, q11). [RAW] Stevens was named in 20/20 ChatGPT answers, 18/20 Gemini answers and 15/19 Google AI Mode answers. NJIT was named in 18/20, 12/20 and 13/19. Rensselaer was named in 3/20, 2/20 and 1/19. Drexel, Northeastern, Rochester Institute of Technology, Worcester Polytechnic and Case Western were named in none. Observed on these four queries on 2026-11-09 UTC; [INFER] these wordings favour schools in the region (plan, Limits). M `comparison.regional_q01_q05_q10_q11`.
- **Questions naming no region and no school** (q06, q07, q08, q12, q14, q15). [RAW] Stevens: 6/30, 6/30, 6/30. Northeastern: 2/30, 0/30, 3/30. Rensselaer: 1/30, 0/30, 0/30. NJIT, Drexel, Rochester, Worcester and Case Western: none. M `comparison.other_six_q06_q07_q08_q12_q14_q15`.
- **Named is not the same as cited.** [RAW] On the four regional questions Stevens pages were cited in 12/20 ChatGPT answers, 2/19 Gemini answers and 1/19 Google AI Mode answers, though the school was named far more often. Depth differs too: 10 of Stevens' 12 ChatGPT citations here link only to the home page, against 4 of 12 for NJIT (section 6). On the questions that name Stevens, all 150 answers named Stevens (including the 10 ChatGPT clarifying replies) and cited a Stevens page in 37/41 ChatGPT, 40/47 Gemini and 41/50 Google AI Mode answers with a citation denominator. All four ChatGPT answers that did not cite are q09 clarifying replies, so ChatGPT's substantive figure is 37/37; across all 20 queries it is 51/91, or 51/87 substantive. M `totals`, `comparison.regional_q01_q05_q10_q11`.
- **Questions where Stevens did not appear.** [RAW] In 15 answers each (5 on each platform), Stevens was named in none on international engineering (q06), online master's in data science (q08) or AI training for companies (q12), and in 1 of 15 on financial engineering (q07). M `stevens.by_query_platform`.
- **Wording.** [RAW] The sites' exact boilerplate outcome lines appear in no answer. Answers do repeat the idea: Gemini says Stevens "consistently" ranks somewhere near the top in 12 answers, Google AI Mode in 9, and of Gemini's 24 rank-and-outcome sentences about Stevens, 8 name a publisher. Section 7 gives the counts. Stevens' own claims and the answers' wording are reported as stated; neither is checked here.
- [RAW] **The database lookup is a different kind of evidence** and is never added to the live answers. Many of its top rows are unrelated to the school. Section 8 reports `total_count` as the provider stated it and does not compare it, and keeps a contradiction about subdomains visible: the run log records subdomains as present, as the plan's test required, but the request echoed in the token says `"include_subdomains":false`.

## 3. How the counts were made

**Unit.** An "answer" is one saved reply with text, after collapsing byte-identical repeats. Denominators count answers unless a line says otherwise. `n/N` means n answers of N. Each cell is one platform on one query (5 asks at most) unless stated.

**Failed, refused, missing.** [RAW] All 300 asks returned status 20000. No ask failed or was refused. One Google AI Mode ask, q01 repeat 2, has a null answer, null items and null references: it is `no data`, is not an answer that named nobody, is not counted in any denominator and was not re-run. M `denominators.e3.no_ai_answer`; `R raw/e3-q01-r2.json`. So Google AI Mode has 99 answers.

**Repeats.** Answers count as one observation when the saved answer text (the `markdown` field of the result for e1 and e2, of the ai_overview item for e3) is byte-identical in UTF-8 for the same platform and query. [RAW] 0 answers collapsed: all 299 answer texts are distinct. M `repeats`.

**Clarifying replies.** [RAW] On all 10 ChatGPT asks of q09 and q17, ChatGPT asked what the user meant instead of answering: 10 replies, M `denominators.e1.clarifying_replies`, for example "Are you asking about" at the start of `R raw/e1-q09-r1.json`. Rule used by the script: a ChatGPT reply under 700 characters that opens with a question, or opens "Are you" or "Do you", or says "What would you like". No other reply met the rule. Decision: these replies stay in the answer denominator because they are what the platform returned, and they count as naming Stevens only because they repeat the query's words. They are marked † in the Stevens table, and the wording comparison in section 7 leaves them out. Four of them (q09 repeats 2 to 5) have a source list, so they stay in the ChatGPT citation denominator; those are flagged † too and the substantive figure is shown beside the total. Among the peers, only NJIT's q09 ChatGPT count (5/5) is affected.

**Named.** Answer text only, after removing images, link addresses, Gemini's interface tags (`<FollowUp>`, `<Elicitation>`, `<Video>`, `<Carousel>`) and Google's reference markers. Names are matched with case-sensitive patterns, listed under M `name_audit.per_school.<school>.pattern_forms`. "Stevens" alone counts only with guards against Stevens Point, Stevens County, Stevens-Henager, Stevens-Johnson, Stevens Institute of Business and people's names (Thaddeus, Edwin A., Bayard, Ted, Cat). "Northeastern" excludes Northeastern Illinois, Northeastern State, Northeastern Pennsylvania, compass and regional uses. "Rochester" alone never counts: only the full name or RIT. Bare "Case" never counts: only Case Western or CWRU. RIT, RPI, WPI and NJIT are matched in capitals only.

**What was tested.** I read every occurrence of Rensselaer, RPI, Worcester, WPI, Rochester, RIT, Drexel, Northeastern and Case (the surface tokens for those schools) in short context, and all 187 occurrences of "Stevens" in the cleaned answer text on the ten queries that do not name Stevens, plus the 6 more inside interface tags, which are not counted (M `name_audit.stevens_surface_occurrences_on_ten_non_stevens_queries`). For the other Stevens occurrences and for NJIT I read the distributions of preceding and following words, a sample of 12 matched contexts per school (M `name_audit.per_school.<school>.sample_of_matched_contexts`), and every occurrence the patterns did not count. [RAW] Surface-token occurrences not counted: Stevens 3 of 1044 (Edwin A. and Martha Bayard Stevens scholarship names, in answers that name the school elsewhere); Case 3 of 3 ("Use-Case", "Case-study"); the rest 0. M `name_audit.per_school.<school>.not_counted_contexts`. Lower-case addresses such as `www.stevens.edu` are not names (M `name_audit.lowercase_domain_tokens_not_counted_as_names`). NJIT, Rensselaer (RPI) appear in e2-q02-r5 only inside a follow-up suggestion tag and are not counted there (M `name_audit.named_only_inside_ui_tags_so_not_counted`). [RAW] Cross-check: every school found in ChatGPT's own `brand_entities` list was also matched in the answer text (M `name_audit.chatgpt_brand_entities_agreement`, entity-only 0 for every school). Residual error: a bare "Stevens" or "RPI" meaning something else is possible in principle in the occurrences read only as distributions; none was found in what was read. Peer counts are small, so one wrong match would change a cell.

**Cited.** A URL in the answer's own source or reference list whose host is the school's website or a subdomain of it (hostname equal to, or ending in `.` plus, the school's domain in the plan's table). ChatGPT and Gemini: the response's `sources` and each item's `sources`. Google AI Mode: the `ai_overview` item's `references` and each nested item's `references`. When a response shows no web search or no source list, its citations are `no data` and it leaves the citation denominator. [RAW] No source list, citations `no data`: ChatGPT 7 (e1-q09-r1, e1-q17-r1, e1-q17-r2, e1-q17-r3, e1-q17-r4, e1-q17-r5, e1-q18-r3), Gemini 4 (e2-q04-r4, e2-q11-r3, e2-q19-r1, e2-q19-r4). ChatGPT q18 repeats 1 and 2 show a source list holding only stevens.edu URLs but no web search (`search_results` and `fan_out_queries` are null), so by the criterion they too are `no data` and are shown apart here rather than counted: `R raw/e1-q18-r1.json`, `R raw/e1-q18-r2.json`. M `denominators`. Gemini's response has no web-search field, so for Gemini and Google AI Mode the source or reference list is the only sign of web use.

**Not citations.** [RAW] ChatGPT's `search_results` are pages retrieved, not cited; they appear only in the ChatGPT "retrieved" column of section 4. Stevens-related hosts that are not on stevens.edu are not counted: `stevens.catalog.prod.coursedog.com` 1, `stevens.wd5.myworkdayjobs.com` 11, `stevensducks.com` 4, `stevensrec.com` 4 answers. Links in the answer text that are not in the source list are not counted: 3 to stevens.edu, all Google AI Mode on q05 (`R raw/e3-q05-r2.json`, r3, r4). Google AI Mode's reference lists hold 648 entries, which are 230 distinct URLs per answer once repeats within an answer are removed. 14 of those distinct URLs (26 entries) point to `www.google.com`, on 5 answers. M `citation_diagnostics`.

**Position.** Reported only from the response: the number an answer printed beside a school's name in its own numbered list (section 6). The provider also numbers an answer's content blocks (`items[].rank_absolute` on ChatGPT and Gemini). That is block order, not a rank among schools, so it is in M `positions_non_stevens_queries` only. Elsewhere position is `no data`.

**Limits.** One day, one location, one language, one run of a sample of what these platforms returned to DataForSEO's collection (plan, Limits). No claim of trend. No claim about rankings, traffic, applications or enrolment. A difference between schools is described only as observed on these queries on these dates. AI answer text is what the platform said on that date, never a fact about any school.

## 4. Stevens, by query and platform

Each cell: named n/N; cited n/N of answers with a citation denominator. All asks 2026-11-09 UTC, times in Appendix A. `nd` = answers whose citations are `no data` (no source list, or no web search shown). † = ChatGPT clarifying replies are in this count: in the named cell, and in the cited cell where they have a source list (section 3). "Retr." = ChatGPT answers where a Stevens page was retrieved but not cited (pages retrieved, not citations). M `stevens.by_query_platform`; cited URLs are in Appendix B.

| # | Query | Names Stevens? | ChatGPT named | ChatGPT cited | Retr. | Gemini named | Gemini cited | AI Mode named | AI Mode cited |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| q01 | best engineering schools in New Jersey | No | 5/5 | 5/5 | 0 | 5/5 | 0/5 | 4/4 (+1 no AI answer) | 0/4 |
| q02 | is Stevens Institute of Technology a good school | Yes | 5/5 | 5/5 | 0 | 5/5 | 5/5 | 5/5 | 5/5 |
| q03 | Stevens Institute of Technology tuition and financial aid | Yes | 5/5 | 5/5 | 0 | 5/5 | 5/5 | 5/5 | 5/5 |
| q04 | Stevens Institute of Technology acceptance rate | Yes | 5/5 | 5/5 | 0 | 5/5 | 2/4 (1 nd) | 5/5 | 5/5 |
| q05 | best universities near New York City for computer science | No | 5/5 | 1/5 | 0 | 4/5 | 0/5 | 5/5 | 0/5 |
| q06 | best US universities for international students in engineering | No | 0/5 | 0/5 | 1 | 0/5 | 0/5 | 0/5 | 0/5 |
| q07 | best colleges for financial engineering | No | 1/5 | 0/5 | 0 | 0/5 | 0/5 | 0/5 | 0/5 |
| q08 | accredited online master's in data science | No | 0/5 | 0/5 | 0 | 0/5 | 0/5 | 0/5 | 0/5 |
| q09 | Stevens vs NJIT | Yes | 5/5 † | 0/4 † (1 nd) | 1 | 5/5 | 0/5 | 5/5 | 0/5 |
| q10 | universities in New Jersey to partner with on AI research | No | 5/5 | 3/5 | 0 | 5/5 | 2/5 | 4/5 | 1/5 |
| q11 | where to recruit engineering graduates in the New York area | No | 5/5 | 3/5 | 0 | 4/5 | 0/4 (1 nd) | 2/5 | 0/5 |
| q12 | university AI training programs for companies | No | 0/5 | 0/5 | 0 | 0/5 | 0/5 | 0/5 | 0/5 |
| q13 | Stevens Institute of Technology research strengths | Yes | 5/5 | 5/5 | 0 | 5/5 | 5/5 | 5/5 | 5/5 |
| q14 | leading universities in systems engineering research | No | 4/5 | 1/5 | 1 | 4/5 | 0/5 | 2/5 | 0/5 |
| q15 | universities researching coastal resilience and flooding | No | 1/5 | 1/5 | 0 | 2/5 | 2/5 | 4/5 | 1/5 |
| q16 | Stevens Institute for Artificial Intelligence | Yes | 5/5 | 5/5 | 0 | 5/5 | 5/5 | 5/5 | 5/5 |
| q17 | working at Stevens Institute of Technology | Yes | 5/5 † | no data (5 nd) | 2 | 5/5 | 5/5 | 5/5 | 5/5 |
| q18 | Stevens Institute of Technology faculty jobs | Yes | 5/5 | 2/2 (3 nd) | 0 | 5/5 | 5/5 | 5/5 | 5/5 |
| q19 | what is Stevens Institute of Technology known for | Yes | 5/5 | 5/5 | 0 | 5/5 | 3/3 (2 nd) | 5/5 | 4/5 |
| q20 | Stevens Institute of Technology rankings | Yes | 5/5 | 5/5 | 0 | 5/5 | 5/5 | 5/5 | 2/5 |
| All 20 | | | 76/100 | 51/91 (51/87 substantive) | | 74/100 | 44/96 | 71/99 | 43/99 |
| 10 queries naming Stevens | | | 50/50 | 37/41 (37/37 substantive) | | 50/50 | 40/47 | 50/50 | 41/50 |

[RAW] Observations and dates: each row is up to 5 asks per platform, 100 asks per platform in all (99 answers on Google AI Mode). Named and cited are separate counts; a school can be named without being cited, and the plan's Limits say the ten queries that name Stevens are not used to compare it with peers.

[RAW] Stevens hosts in citation-eligible answers (number of answers citing the host): `assets.stevens.edu` 12, `online.stevens.edu` 1, `researchwith.stevens.edu` 3, `stage.stevens.edu` 5, `stage2.stevens.edu` 1, `web.stevens.edu` 5, `www.stevens.edu` 137. `undergradadmissions.stevens.edu` appears in no source list. M `wording.stevens_hosts_cited_answers_by_host`. The `stage`, `stage2` and `web` hosts are listed with their URLs in Appendix B; [INFER] those are staging and older-archive addresses, and whether they should be public is `no data` (recommendation 4).

## 5. The seven peers, by approved query group

Each cell: named n/N answers; cited n/N answers with a citation denominator. All on 2026-11-09 UTC. Query groups as in `sources/2026-11-08 approved AI search queries and peers.md`. Groups contain queries that name Stevens and are **not** a basis for comparing peers with Stevens (section 6 does that on the eligible queries only). M `by_group`.

**Prospective students and parents (q01 to q09).**

| Peer | ChatGPT named | ChatGPT cited | Gemini named | Gemini cited | AI Mode named | AI Mode cited |
| --- | --- | --- | --- | --- | --- | --- |
| Rensselaer (RPI) | 4/45 | 0/44 | 0/45 | 0/44 | 0/44 | 0/44 |
| Worcester Polytechnic (WPI) | 1/45 | 0/44 | 0/45 | 0/44 | 0/44 | 0/44 |
| Rochester Institute of Technology (RIT) | 3/45 | 0/44 | 0/45 | 0/44 | 0/44 | 0/44 |
| NJIT | 21/45 | 6/44 | 12/45 | 0/44 | 13/44 | 0/44 |
| Drexel | 2/45 | 0/44 | 0/45 | 0/44 | 0/44 | 0/44 |
| Northeastern | 3/45 | 0/44 | 0/45 | 0/44 | 0/44 | 0/44 |
| Case Western Reserve | 0/45 | 0/44 | 0/45 | 0/44 | 0/44 | 0/44 |

**Employers and industry partners (q10 to q12).**

| Peer | ChatGPT named | ChatGPT cited | Gemini named | Gemini cited | AI Mode named | AI Mode cited |
| --- | --- | --- | --- | --- | --- | --- |
| Rensselaer (RPI) | 1/15 | 0/15 | 2/15 | 0/14 | 1/15 | 0/15 |
| Worcester Polytechnic (WPI) | 0/15 | 0/15 | 0/15 | 0/14 | 0/15 | 0/15 |
| Rochester Institute of Technology (RIT) | 0/15 | 0/15 | 0/15 | 0/14 | 0/15 | 0/15 |
| NJIT | 8/15 | 6/15 | 5/15 | 2/14 | 5/15 | 1/15 |
| Drexel | 0/15 | 0/15 | 0/15 | 0/14 | 0/15 | 0/15 |
| Northeastern | 2/15 | 2/15 | 0/15 | 0/14 | 0/15 | 0/15 |
| Case Western Reserve | 0/15 | 0/15 | 0/15 | 0/14 | 0/15 | 0/15 |

**Research funders and academic peers (q13 to q16).**

| Peer | ChatGPT named | ChatGPT cited | Gemini named | Gemini cited | AI Mode named | AI Mode cited |
| --- | --- | --- | --- | --- | --- | --- |
| Rensselaer (RPI) | 5/20 | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 |
| Worcester Polytechnic (WPI) | 3/20 | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 |
| Rochester Institute of Technology (RIT) | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 |
| NJIT | 4/20 | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 |
| Drexel | 1/20 | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 |
| Northeastern | 0/20 | 0/20 | 0/20 | 0/20 | 3/20 | 0/20 |
| Case Western Reserve | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 |

**Faculty and staff (q17 to q18).**

| Peer | ChatGPT named | ChatGPT cited | Gemini named | Gemini cited | AI Mode named | AI Mode cited |
| --- | --- | --- | --- | --- | --- | --- |
| Rensselaer (RPI) | 0/10 | 0/2 | 0/10 | 0/10 | 0/10 | 0/10 |
| Worcester Polytechnic (WPI) | 0/10 | 0/2 | 0/10 | 0/10 | 0/10 | 0/10 |
| Rochester Institute of Technology (RIT) | 0/10 | 0/2 | 0/10 | 0/10 | 0/10 | 0/10 |
| NJIT | 0/10 | 0/2 | 0/10 | 0/10 | 0/10 | 0/10 |
| Drexel | 0/10 | 0/2 | 0/10 | 0/10 | 0/10 | 0/10 |
| Northeastern | 0/10 | 0/2 | 0/10 | 0/10 | 0/10 | 0/10 |
| Case Western Reserve | 0/10 | 0/2 | 0/10 | 0/10 | 0/10 | 0/10 |

**Brand (q19 to q20).**

| Peer | ChatGPT named | ChatGPT cited | Gemini named | Gemini cited | AI Mode named | AI Mode cited |
| --- | --- | --- | --- | --- | --- | --- |
| Rensselaer (RPI) | 3/10 | 0/10 | 0/10 | 0/8 | 1/10 | 0/10 |
| Worcester Polytechnic (WPI) | 2/10 | 0/10 | 0/10 | 0/8 | 1/10 | 0/10 |
| Rochester Institute of Technology (RIT) | 3/10 | 0/10 | 0/10 | 0/8 | 0/10 | 0/10 |
| NJIT | 7/10 | 0/10 | 0/10 | 0/8 | 1/10 | 0/10 |
| Drexel | 4/10 | 0/10 | 0/10 | 0/8 | 0/10 | 0/10 |
| Northeastern | 4/10 | 0/10 | 0/10 | 0/8 | 0/10 | 0/10 |
| Case Western Reserve | 0/10 | 0/10 | 0/10 | 0/8 | 0/10 | 0/10 |

[RAW] q09 names NJIT, so NJIT is named in all 5 ChatGPT, Gemini and Google AI Mode answers to it; the ChatGPT ones are clarifying replies (section 3), and 4 of them sit in the ChatGPT citation denominator of the students group. Several peer names on the queries that name Stevens appear in offers to compare Stevens with named schools, for example `R raw/e1-q13-r2.json`. M `peers_by_query_platform`.

## 6. Stevens compared with the peers, on the 10 queries that do not name Stevens

Only q01, q05, q10, q11 (naming a region) and q06, q07, q08, q12, q14, q15 (naming neither region nor Stevens) are compared, reported apart as the plan's Limits require. Named: answers naming the school; cited: answers with a school page in the source list, of answers with a citation denominator. All on 2026-11-09 UTC. [INFER] Wording that names a region favours schools there, so only the six-query table avoids that bias, and even it is one run on one day. M `comparison`.

**Regional: q01, q05, q10, q11.**

| School | ChatGPT named | ChatGPT cited | Gemini named | Gemini cited | AI Mode named | AI Mode cited |
| --- | --- | --- | --- | --- | --- | --- |
| Stevens | 20/20 | 12/20 | 18/20 | 2/19 | 15/19 | 1/19 |
| Rensselaer (RPI) | 3/20 | 0/20 | 2/20 | 0/19 | 1/19 | 0/19 |
| Worcester Polytechnic (WPI) | 0/20 | 0/20 | 0/20 | 0/19 | 0/19 | 0/19 |
| Rochester Institute of Technology (RIT) | 0/20 | 0/20 | 0/20 | 0/19 | 0/19 | 0/19 |
| NJIT | 18/20 | 12/20 | 12/20 | 2/19 | 13/19 | 1/19 |
| Drexel | 0/20 | 0/20 | 0/20 | 0/19 | 0/19 | 0/19 |
| Northeastern | 0/20 | 0/20 | 0/20 | 0/19 | 0/19 | 0/19 |
| Case Western Reserve | 0/20 | 0/20 | 0/20 | 0/19 | 0/19 | 0/19 |

**Other six: q06, q07, q08, q12, q14, q15.**

| School | ChatGPT named | ChatGPT cited | Gemini named | Gemini cited | AI Mode named | AI Mode cited |
| --- | --- | --- | --- | --- | --- | --- |
| Stevens | 6/30 | 2/30 | 6/30 | 2/30 | 6/30 | 1/30 |
| Rensselaer (RPI) | 1/30 | 0/30 | 0/30 | 0/30 | 0/30 | 0/30 |
| Worcester Polytechnic (WPI) | 0/30 | 0/30 | 0/30 | 0/30 | 0/30 | 0/30 |
| Rochester Institute of Technology (RIT) | 0/30 | 0/30 | 0/30 | 0/30 | 0/30 | 0/30 |
| NJIT | 0/30 | 0/30 | 0/30 | 0/30 | 0/30 | 0/30 |
| Drexel | 0/30 | 0/30 | 0/30 | 0/30 | 0/30 | 0/30 |
| Northeastern | 2/30 | 2/30 | 0/30 | 0/30 | 3/30 | 0/30 |
| Case Western Reserve | 0/30 | 0/30 | 0/30 | 0/30 | 0/30 | 0/30 |

**How deep the citations are, regional queries.** [RAW] Of the answers counted above as citing a school, those citing only its home page (a URL on the apex or `www` host with no path or query): Stevens 10 of 12 on ChatGPT, 0 of 2 on Gemini, 0 of 1 on Google AI Mode; NJIT 4 of 12, 0 of 2, 0 of 1. The ChatGPT links carry labels such as "Official website". A cited count does not say how specific the page is. M `comparison.regional_q01_q05_q10_q11.<school>.<e>.cited_home_page_only`.

[RAW] Peers named on these queries, by query: Rensselaer (RPI) on q05: 2/5 ChatGPT, 0/5 Gemini, 0/5 AI Mode; Rensselaer (RPI) on q11: 1/5 ChatGPT, 2/5 Gemini, 1/5 AI Mode; Rensselaer (RPI) on q15: 1/5 ChatGPT, 0/5 Gemini, 0/5 AI Mode; NJIT on q01: 5/5 ChatGPT, 5/5 Gemini, 4/4 AI Mode; NJIT on q05: 5/5 ChatGPT, 2/5 Gemini, 4/5 AI Mode; NJIT on q10: 5/5 ChatGPT, 5/5 Gemini, 5/5 AI Mode; NJIT on q11: 3/5 ChatGPT, 0/5 Gemini, 0/5 AI Mode; Northeastern on q12: 2/5 ChatGPT, 0/5 Gemini, 0/5 AI Mode; Northeastern on q15: 0/5 ChatGPT, 0/5 Gemini, 3/5 AI Mode. M `peers_by_query_platform`. Every other peer-and-query combination among the ten: named in no answer.

**Position in the answer's own numbered list, where the answer gives one.** Shown as the numbers printed beside the school's name, in sorted order, with how many answers naming it used a numbered line. It is the answer's list numbering, not a ranking of schools. M `positions_non_stevens_queries`. Where no number appears, position is `no data`.

| School | Query | ChatGPT | Gemini | AI Mode |
| --- | --- | --- | --- | --- |
| Stevens | q01 | 2, 2, 2, 2, 2 (5 of 5 naming answers) | 2, 2, 2, 2, 2 (5 of 5 naming answers) | 3, 3, 3, 3 (4 of 4 naming answers) |
| Stevens | q05 | 3, 4, 5, 5, 6 (5 of 5 naming answers) | 4 (1 of 4 naming answers) | 2, 6 (2 of 5 naming answers) |
| Stevens | q10 | 4, 4, 4, 4, 4 (5 of 5 naming answers) | 3, 3, 3, 4, 4 (5 of 5 naming answers) | 3, 4, 4, 4 (4 of 4 naming answers) |
| Stevens | q11 | 3, 4, 4, 4 (4 of 5 naming answers) | no data (4 naming answers) | no data (2 naming answers) |
| Stevens | q14 | 1, 6, 7 (3 of 4 naming answers) | no data (4 naming answers) | 3 (1 of 2 naming answers) |
| Stevens | q15 | no data (1 naming answer) | 1 (1 of 2 naming answers) | no data (4 naming answers) |
| Rensselaer (RPI) | q05 | 8 (1 of 2 naming answers) | no data | no data |
| NJIT | q01 | 4, 4, 4, 4, 4 (5 of 5 naming answers) | 4, 4, 4, 4, 4 (5 of 5 naming answers) | 4, 4, 4, 4 (4 of 4 naming answers) |
| NJIT | q05 | 5, 6, 7, 7, 9 (5 of 5 naming answers) | 6 (1 of 2 naming answers) | 7 (1 of 4 naming answers) |
| NJIT | q10 | 3, 3, 3, 3, 3 (5 of 5 naming answers) | 3, 3, 4, 4, 4 (5 of 5 naming answers) | 2, 3, 3, 3, 4 (5 of 5 naming answers) |
| NJIT | q11 | 5, 5, 6 (3 of 3 naming answers) | no data | no data |
| Northeastern | q12 | 7 (1 of 2 naming answers) | no data | no data |

[RAW] For example, on q01 Stevens has list position 2 in 5 ChatGPT answers, 2 in 5 Gemini answers and 3 in 4 Google AI Mode answers; NJIT has 4 in those lists. M `positions_non_stevens_queries.stevens.q01`, `.njit.q01`. A numbered list is the answer's own arrangement and is not a fact about a school.

## 7. What the answers say about Stevens, against what the sites say

Scope: answers naming Stevens, excluding the 10 ChatGPT clarifying replies: 66 ChatGPT, 74 Gemini, 71 Google AI Mode (M `wording.denominator_substantive_answers_naming_stevens`). [RAW] Sites' wording comes from the accepted brand report, `deliverables/brand-and-messaging-r9.md`: `BR9 n` is its line n and `BM key` a key in its metrics file `deliverables/brand-data/messaging-metrics.json`. It is attributed to Stevens and not checked. AI answer text is what the platform said on 2026-11-09 UTC, not a fact about Stevens. Every quote below is checked for exact characters against the named raw file (M `wording.quotes_checked_exact_against_raw_answer_text`). A sentence counts as about Stevens when it names Stevens, or when the query names Stevens (not q09) and the sentence names no other listed school.

**Self-description (brand report B1).** [RAW] Three versions on the sites: "premier, private research university" (292 times on www), "student-centric research university, with technology at its core" (71) and "top private research university" (home page meta description only). BR9 54 to 56, 100; BM `hosts.www_all.self_descriptions.most_common`.

| Wording | ChatGPT / Gemini / AI Mode answers | Locator |
| --- | --- | --- |
| "premier" with "private research university" | 0 / 2 / 5 | M `wording.B1_self_description.premier_private_research`; `"is a premier, private research university"` R raw/e2-q19-r2.json; `"is a premier private research university"` R raw/e3-q19-r3.json; `"a premier, innovation-focused private research university"` R raw/e3-q19-r5.json |
| "private research university", any | 6 / 6 / 11 | M `…private_research_university_any` |
| "technology at its core" | 0 / 1 / 0 | `"Stevens is a private research university with technology at its core."` R raw/e2-q02-r2.json |
| "student-centric" | 0 / 0 / 1 | `"a major student-centric technological research university"` R raw/e3-q13-r1.json |
| "top private research university" | 0 / 0 / 0 | M `…top_private_research_university` |
| "The Innovation University" (home page navigation) | 0 / 1 / 0 | `"Known as "The Innovation University""` R raw/e2-q17-r1.json; site: [RAW] BR9 101, BM `www_home_header_text.header` |

[RAW] The "premier … private research university" wording, the sites' most used version, appears in 2 Gemini answers and in all 5 Google AI Mode answers to q19. The home page's two phrases, "student-centric" and "technology at its core", appear once each. "premier" alone appears in 0 ChatGPT, 12 Gemini and 8 Google AI Mode answers about Stevens (M `wording.B1_self_description.premier_any`). [INFER] Answers use the sites' words unevenly and none uses the meta description's "top private research university": B1 says Stevens has no single statement, and these answers do not settle on one.

**Unsourced outcome claims (brand report B2).** [RAW] Sites' boilerplate: "consistently ranked among the nation’s elite for return on tuition investment" and similar lines, repeated over 300 times, almost none naming who ranked Stevens. BR9 123 to 125, 358; BM `hosts.www_all.boilerplate_claims`.

| Measure | ChatGPT | Gemini | AI Mode | Locator |
| --- | --- | --- | --- | --- |
| Answers with a rank-and-outcome sentence about Stevens | 5 | 14 | 12 | M `wording.B2_outcome_rank_claims.by_platform`, rule in `.rule` |
| Such sentences | 9 | 24 | 14 | same |
| Sentences naming a ranking publisher in the same sentence | 6 | 8 | 5 | same |
| Answers where no such sentence names a publisher | 0 | 8 | 8 | same |
| site wording: "consistently ranked among the nation's elite" | 0 | 0 | 0 | M `wording.B2_site_boilerplate_wording` |
| site wording: "consistently ranked among the nation's leaders" | 0 | 0 | 0 | M `wording.B2_site_boilerplate_wording` |
| site wording: "top 1%" | 0 | 0 | 0 | M `wording.B2_site_boilerplate_wording` |
| "consistently rank(s/ed)" in a sentence about Stevens | 0 | 12 | 9 | M `wording.B2_site_boilerplate_wording` |
| "highest-paid" in a sentence about Stevens | 0 | 0 | 3 | M `wording.B2_site_boilerplate_wording` |

[RAW] Publishers named in those sentences: Business Insider 2, College Pulse 1, Georgetown 7, PayScale 1, Princeton Review 1, TIME 1, U.S. News 7, Wall Street Journal 6. M `wording.B2_outcome_rank_claims.source_names_in_claim_sentences`. The site's boilerplate sentences are not repeated verbatim; the idea is, for example, `"Stevens is consistently ranked among the top universities in the country"` R raw/e2-q19-r1.json (no publisher in that sentence) and `"Stevens consistently ranks among the top universities nationally"` R raw/e2-q19-r3.json. By contrast, `"Wall Street Journal – Best Salaries (2026)"` R raw/e1-q20-r1.json and `"*Business Insider* as one of the **top 30 U.S. colleges"` R raw/e3-q02-r2.json name who ranked Stevens. These are pattern matches over sentences that pair a rank term with an outcome term; a few pair them loosely, for example a program rank next to career outcomes. Each counted sentence is at M `wording.B2_outcome_rank_claims.sentences`, and they measure wording, not whether a claim is true.

**School structure (brand report C1).** [RAW] The official boilerplate and home page say "four schools and one college"; other pages say "three schools and one college" or "four schools". BR9 237, 244; BM `hosts.www_all.fact_variants.school structure`. [RAW] One answer states a count, `"Stevens operates through four primary schools and one college"` R raw/e2-q18-r2.json, which matches Stevens' official count. No other answer states one. The patterns allow up to three words between the number and "schools" (ChatGPT / Gemini / AI Mode): "four … schools" 0 / 1 / 0, "four … schools and one college" 0 / 1 / 0, "three … schools" 0 / 0 / 0, "three … schools and one college" 0 / 0 / 0, "five, six or seven … schools or colleges" 0 / 0 / 0. M `wording.C1_school_structure.count_statements`. Answers also name units: School of Computing 4 / 10 / 3, Schaefer School of Engineering 0 / 13 / 3, School of Business 0 / 10 / 4, School of Humanities, Arts and Social Sciences 0 / 5 / 0, School of Systems and Enterprises 0 / 0 / 1, College of Arts and Letters 0 / 0 / 1, College of Professional Education 0 / 1 / 0. For example one Google AI Mode answer lists `"School of Systems and Enterprises"` and `"College of Arts and Letters"` R raw/e3-q18-r1.json, and a Gemini answer lists `"School of Humanities, Arts and Social Sciences"` R raw/e2-q18-r5.json. The brand report gives the count of units but not their names, so which list is current is `no data`. M `wording.C1_school_structure.named_units`.

**Online unit naming (brand report C4).** [RAW] Sites use "College of Professional Education" and "Stevens Online". BR9 238, 250; BM `hosts.www_all.fact_variants.online unit name`, `hosts.online.fact_variants.online unit name`. [RAW] In answers naming Stevens: "Stevens Online" 0 / 0 / 0, "CPE" 0 / 0 / 0, "Stevens CPE" 0 / 0 / 0; "College of Professional Education" 0 / 1 / 0 (`"**College of Professional Education**"` R raw/e2-q18-r2.json). `online.stevens.edu` is cited in 0 / 1 / 0 answers (ChatGPT / Gemini / AI Mode: `R raw/e2-q20-r3.json`). On q08, accredited online master's in data science, Stevens is named in 0 of 15 answers. M `wording.C4_online_unit_naming`; `stevens.by_query_platform.q08`.

**Old figures (brand report C8).** [RAW] Stevens' official boilerplate says "more than 8,000" undergraduate and graduate students; the old figure 7,300 is on one undated page, the CRAFT partners page. BR9 241, 244, 256. [RAW] Figure wording across answers naming Stevens: "more than 8,000" in 0 answers, "7,300" in 0. M `wording.C8_site_figures_in_answers`. The old figure is not repeated. Ten answers state a student figure (3 total, 7 undergraduate only), all listed at M `wording.C8_student_figures`:

| Answer | Figure stated | Population | Against the site's "more than 8,000" total, [INFER] |
| --- | --- | --- | --- |
| `R raw/e1-q02-r2.json` | `"Around 4,200 undergraduate students"` | undergraduate | Undergraduate only; the site's undergraduate count is not in the brand report: `no data` |
| `R raw/e2-q02-r2.json` | `"around 7,000 to 8,000 total students"` | total | Below, or at the edge of, the site's figure |
| `R raw/e2-q09-r2.json` | `"~6,005+ undergraduate and graduate students"` | total | Below the site's figure |
| `R raw/e2-q09-r4.json` | `"~4,000 undergraduate students"` | undergraduate | Undergraduate only; the site's undergraduate count is not in the brand report: `no data` |
| `R raw/e2-q09-r5.json` | `"~8,400 students"` | total | Compatible with "more than 8,000" |
| `R raw/e3-q02-r5.json` | `"around 4,100+ students"` | undergraduate | Undergraduate only; the site's undergraduate count is not in the brand report: `no data` |
| `R raw/e3-q09-r3.json` | `"~2,900+ students"` | undergraduate | Undergraduate only; the site's undergraduate count is not in the brand report: `no data` |
| `R raw/e3-q20-r2.json` | `"~4,185"` | undergraduate | Undergraduate only; the site's undergraduate count is not in the brand report: `no data` |
| `R raw/e3-q20-r3.json` | `"~4,185 students"` | undergraduate | Undergraduate only; the site's undergraduate count is not in the brand report: `no data` |
| `R raw/e3-q20-r5.json` | `"~4,185 students"` | undergraduate | Undergraduate only; the site's undergraduate count is not in the brand report: `no data` |

[RAW] Stevens' figures are what Stevens states, and neither the answers nor the sites are checked here. In the Gemini q09 tables the first figure in a row is Stevens' column, confirmed by each table's header row. M `wording.C8_student_figures.rows`.

## 8. Database of past answers (E4), kept apart

This is a different kind of evidence. It is never added to the counts above. Each row is a past question and answer stored in DataForSEO's LLM Mentions database, matched by website. Retrieval: live calls on 2026-11-09T01:28:06Z to 2026-11-09T01:51:30Z (`R ledger-2.csv`, M `e4_summary.retrieved_utc_range`). The provider states "the full data update cycle is 60 days" (`deliverables/fetch/2026-11-08t020000z-stevens-ai-search-seo-04/002-llm-mentions.txt` line 229; [RAW], page saved 2026-11-08). [RAW] All 1,558 rows are past answers: across the 16 files `first_response_at` runs 2025-08-05 to 2026-11-09 and `last_response_at` runs 2025-08-24 to 2026-11-09. No row is undated. They are past answers as the database stored them, not answers this run collected. One row (rank 78 of `R raw/e4-rit.edu-chat_gpt.json`) is dated 2026-11-09T00:20:48Z, the same UTC date as the run: before the run's first ask at 2026-11-09T00:34:38Z and before that lookup's retrieval at 2026-11-09T01:50:56Z. M `e4_summary.rows_with_a_response_date_of_2026_11_09`. Each file holds up to the top 100 records for one school and platform by AI search volume, the provider's metric, not a count of answers.

| School | Platform | Retrieved (UTC) | Rows | `first_response_at` (min to max) | `last_response_at` (min to max) |
| --- | --- | --- | --- | --- | --- |
| Stevens | ChatGPT | 2026-11-09T01:28:06Z | 100 | 2025-08-27 to 2026-11-02 | 2025-12-15 to 2026-11-07 |
| Stevens | Google AI Overviews | 2026-11-09T01:50:39Z | 100 | 2025-08-15 to 2026-11-08 | 2025-10-21 to 2026-11-08 |
| Rensselaer (RPI) | ChatGPT | 2026-11-09T01:50:41Z | 61 | 2025-09-11 to 2026-11-02 | 2025-10-28 to 2026-11-07 |
| Rensselaer (RPI) | Google AI Overviews | 2026-11-09T01:50:43Z | 100 | 2025-08-17 to 2026-11-08 | 2025-12-11 to 2026-11-08 |
| Worcester Polytechnic (WPI) | ChatGPT | 2026-11-09T01:50:45Z | 100 | 2025-08-05 to 2026-11-08 | 2025-11-05 to 2026-11-08 |
| Worcester Polytechnic (WPI) | Google AI Overviews | 2026-11-09T01:50:49Z | 100 | 2025-08-25 to 2026-11-08 | 2025-09-05 to 2026-11-08 |
| Rochester Institute of Technology (RIT) | ChatGPT | 2026-11-09T01:50:56Z | 100 | 2025-10-25 to 2026-11-09 | 2026-08-05 to 2026-11-09 |
| Rochester Institute of Technology (RIT) | Google AI Overviews | 2026-11-09T01:51:01Z | 100 | 2025-08-24 to 2026-11-08 | 2025-09-11 to 2026-11-08 |
| NJIT | ChatGPT | 2026-11-09T01:51:04Z | 100 | 2025-08-26 to 2026-11-08 | 2025-11-13 to 2026-11-08 |
| NJIT | Google AI Overviews | 2026-11-09T01:51:08Z | 100 | 2025-08-25 to 2026-11-08 | 2025-08-26 to 2026-11-08 |
| Drexel | ChatGPT | 2026-11-09T01:51:13Z | 100 | 2025-10-23 to 2026-11-06 | 2026-01-11 to 2026-11-06 |
| Drexel | Google AI Overviews | 2026-11-09T01:51:17Z | 100 | 2025-08-25 to 2026-11-07 | 2025-09-03 to 2026-11-07 |
| Northeastern | ChatGPT | 2026-11-09T01:51:19Z | 97 | 2025-08-20 to 2026-09-04 | 2025-11-03 to 2026-11-08 |
| Northeastern | Google AI Overviews | 2026-11-09T01:51:21Z | 100 | 2025-08-25 to 2026-09-10 | 2025-08-28 to 2026-11-08 |
| Case Western Reserve | ChatGPT | 2026-11-09T01:51:24Z | 100 | 2025-09-01 to 2026-11-02 | 2025-11-13 to 2026-11-02 |
| Case Western Reserve | Google AI Overviews | 2026-11-09T01:51:30Z | 100 | 2025-08-24 to 2026-11-07 | 2025-08-24 to 2026-11-07 |

**What matched the lookup.** [RAW] The plan's lookup asked for a domain, with scope `any`. On ChatGPT, the school's domain appears only in `search_results`, not in `sources`, on many rows: from 4 to 69 rows per school (Stevens 53 of 100). On Google AI Overviews it is always in `sources`. M `e4.<file>.match`. The ChatGPT rows are therefore often pages retrieved, not citations. Whether a row's answer names the school varies: M `e4.<file>.rows_where_answer_names_school`.

**Which questions surface each school.** Rows have the provider's question text. Relevance is a deterministic label: `names_school` if the question names the school (matched without regard to case, with guards of the same kind as the answer patterns but written for lower-case questions, listed at M `e4_summary.question_name_patterns`: for example John Stevens, the Stevens family and "buy stevens", Rensselaer, NY, St. Katharine Drexel, and regional uses of northeastern), `education_topic` if it uses a higher-education word, else `other`. Many rows are unrelated to the school: Stevens' first ChatGPT row is "do i contact hr about benefits?". All questions and labels: M `e4.<file>.rows_detail`. [RAW] The label is a word match and can still be wrong: a bare abbreviation may mean something else, and the provider's answers to "rpi meaning" and "what is an rpi ranking" say RPI most commonly means a sports rating index (`R raw/e4-rpi.edu-google.json`). Its residual error is not measured.

| School | Platform | Names school / education topic / other | Domain only in `search_results` | Top three questions by AI search volume (volume, label) |
| --- | --- | --- | --- | --- |
| Stevens | ChatGPT | 30 / 33 / 37 | 53 | "do i contact hr about benefits?" (340, other); "do you get hooded for masters or phd?" (339, education_topic); "how much does a real id driver's license cost in pa?" (268, other) |
| Stevens | Google AI Overviews | 18 / 38 / 44 | 0 | "stevens hoboken" (74000, names_school); "olympiad maths" (9900, other); "scientific management" (8100, other) |
| Rensselaer (RPI) | ChatGPT | 52 / 7 / 2 | 4 | "is rpi or wpi more prestigious?" (855, names_school); "is rpi considered a new ivy?" (458, names_school); "what is the boy to girl ratio at rpi?" (244, names_school) |
| Rensselaer (RPI) | Google AI Overviews | 76 / 15 / 9 | 0 | "rensselaer institute" (40500, names_school); "rensselaer polytechnic acceptance rate" (9900, names_school); "rpi ranking" (3600, names_school) |
| Worcester Polytechnic (WPI) | ChatGPT | 26 / 6 / 68 | 60 | "what does purple hair mean in lgbtq?" (1858, other); "what does pink hair mean in lgbtq?" (1592, other); "what does blue hair mean in lgbtq?" (1256, other) |
| Worcester Polytechnic (WPI) | Google AI Overviews | 8 / 20 / 72 | 0 | "wpi university" (33100, names_school); "worcester polytechnic institute in massachusetts" (33100, names_school); "university of polytechnic" (33100, education_topic) |
| Rochester Institute of Technology (RIT) | ChatGPT | 15 / 22 / 63 | 69 | "what game took 15 years to make?" (5727, other); "what is the blue dress theory?" (692, other); "is rit as good as mit?" (463, names_school) |
| Rochester Institute of Technology (RIT) | Google AI Overviews | 9 / 4 / 87 | 0 | "rochester institute of technology rochester" (60500, names_school); "rit university" (60500, names_school); "optional practice training" (60500, other) |
| NJIT | ChatGPT | 26 / 22 / 52 | 57 | "what are the five c's of leadership?" (643, other); "what are the first signs of a soulmate?" (258, other); "what are the four warning signs of stalking?" (253, other) |
| NJIT | Google AI Overviews | 21 / 27 / 52 | 0 | "things to do new york ny" (74000, other); "things to do in newyork newyork" (74000, other); "newark nj county" (60500, other) |
| Drexel | ChatGPT | 18 / 22 / 60 | 59 | "is 30 too late for a masters?" (1266, education_topic); "is drexel struggling financially?" (1244, names_school); "what are the 7 types of communication?" (1140, other) |
| Drexel | Google AI Overviews | 11 / 20 / 69 | 0 | "philada" (673000, other); "epidemiologe" (135000, other); "professors" (110000, education_topic) |
| Northeastern | ChatGPT | 75 / 19 / 3 | 17 | "is northeastern a baby ivy?" (841, names_school); "is duke or northeastern harder to get into?" (360, names_school); "what d1 schools have esports?" (133, education_topic) |
| Northeastern | Google AI Overviews | 28 / 56 / 16 | 0 | "neu" (12100, other); "uni in boston" (12100, education_topic); "lab technician vacancy" (6600, other) |
| Case Western Reserve | ChatGPT | 3 / 9 / 88 | 67 | "what is the best breakfast in downtown cleveland reddit?" (1744, other); "who did keybank merge with?" (770, other); "is a 3.4 gpa too low for dental school?" (751, education_topic) |
| Case Western Reserve | Google AI Overviews | 8 / 2 / 90 | 0 | "sures" (823000, other); "chinese and dragons" (135000, other); "accessibility" (110000, other) |

[RAW] Stevens, ChatGPT, first ten rows: "do i contact hr about benefits?" (340, other), "do you get hooded for masters or phd?" (339, education_topic), "how much does a real id driver's license cost in pa?" (268, other), "is stevens a top 50 school?" (179, names_school), "who are some of the best commencement speakers for 2026?" (167, education_topic), "which is better, njit or stevens?" (164, names_school), "how does the co-op work?" (160, education_topic), "is a degree from stevens respected?" (149, names_school), "can you walk in and get your flu shot at cvs?" (145, other), "how soon do you have to pay tuition?" (127, education_topic). M `e4["e4-stevens.edu-chat_gpt"].rows_detail`.

[RAW] Stevens, Google AI Overviews, first ten rows: "stevens hoboken" (74000, names_school), "olympiad maths" (9900, other), "scientific management" (8100, other), "scientific management taylorism" (8100, other), "taylorism scientific management" (8100, other), "taylorism in management" (8100, other), "taylorism and scientific management" (8100, other), "stevens institute of technology acceptance rate" (6600, names_school), "what is isss" (6600, other), "stevens tech acceptance rate" (6600, names_school). M `e4["e4-stevens.edu-google"].rows_detail`.

**`total_count`, not used to compare schools.** [RAW] Each response states a `total_count` for the match. The plan did not set out to use this field and says the lookup does not compare totals. It is listed here as the provider stated it, in the provider's response of the retrieval date above. Its data window is `no data`; the response does not date it.

| School | ChatGPT `total_count` | Google AI Overviews `total_count` |
| --- | --- | --- |
| Stevens | 302 | 1295 |
| Rensselaer (RPI) | 61 | 134 |
| Worcester Polytechnic (WPI) | 495 | 2170 |
| Rochester Institute of Technology (RIT) | 1576 | 5392 |
| NJIT | 421 | 1365 |
| Drexel | 2185 | 13580 |
| Northeastern | 97 | 392 |
| Case Western Reserve | 3998 | 11746 |

[INFER] It may be the count of stored records matching that domain and platform in the database at retrieval. It cannot mean how often a school appears to real users, it cannot say anything about any particular answer, and it is shaped by how much of a school's site sits on the domain the lookup matched (section 8, subdomains). The schools are not ranked by it.

**Subdomains, and an unresolved contradiction.** [RAW] The run log's check: subdomains present in the stevens.edu pilot rows, the nine hosts in `R run-log-2.md` (line "Subdomain result: subdomains p…"), confirmed by this script (M `e4_subdomain_check.lists_match` = true). Under the plan's rule (Subdomains paragraph) that means the audit treats the lookups as including subdomains, and this report records that result as the criterion requires. But: [RAW] each response's `search_after_token`, base64-decoded locally for all 16 files, contains a request with `"include_subdomains":false` (M `e4.<file>.search_after_token_decoded`). And [RAW] across all 16 files, 1558 rows, no row has a subdomain URL without a URL on the bare domain or `www.` host: `subdomain_only_rows` is 0, while 332 rows carry a subdomain URL alongside one (M `e4_summary.subdomain_only_rows_total`, `e4_subdomain_check.rows_with_subdomain_url_total`). So the run log's observation stands, the plan's test is met, and subdomain matching is not demonstrated: the subdomain URLs appear in rows that also have an apex or `www` match. [INFER] One reading is that the lookup matched only the bare or `www` host, in line with the token, which would mean `online.stevens.edu` and other subdomain-only appearances may not be covered. The other is that the plan's test was right and the token is not what governs the match. Which is true is `no data`. This report does not resolve it.

## 9. Differences between the plan and the responses

- [RAW] **Model.** The plan's Limits say model version is `no data`. The responses state a `model` field: ChatGPT `gpt-6` on all 100 asks; Gemini `3.5 Flash-Lite` on 99 and `3.6 Flash` on e2-q11-r4 (`R raw/e2-q11-r4.json`); Google AI Mode has no such field. Reported as the response states it. M `denominators.<e>.model_field`. Database rows carry a `model_name` field (M `e4.<file>.model_name`). Signed-in state is `no data`.
- [RAW] **`total_count` and subdomains.** Section 8.
- [RAW] **Clarifying replies.** ChatGPT asked what the user meant on all 10 asks of q09 and q17; the plan expected answers. Section 3.
- [RAW] **Cost.** Section 1. The plan's maximum of $3.56 became $3.68 under addendum 01; $3.518 was charged. M `run.ledger`.
- [RAW] **Three pilot answers about an hour earlier.** Inventory. M `run.ask_timing`.

## 10. Page and crawler evidence, with read dates

Only from `deliverables/checklists/ai-search-agents-batch-04.md` (checked 2026-11-08 from files saved 2026-11-07 and 2026-11-08) and the accepted SEO audit's handoffs, `deliverables/seo-health-audit.md` (crawl of 2026-11-07, read here from that report). Observed platform behaviour is kept in sections 4 to 8. `Q` is batch 04's `deliverables/checklists/ai-search-agents-batch-04-data/metrics.json`. This section is observed rules and pages; general advice is labelled as such, and any link from them to AI answers is `[INFER]` and untested.

- [RAW] robots.txt: no rule on www, online or admissions blocks Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, PerplexityBot or Applebot. Batch 04, "What the saved evidence shows" (`Q robots_search_blocked`), read 2026-11-08; the robots.txt files of 2026-11-08 are byte-identical to the 2026-11-07 captures (`Q robots.<host>.captures_identical`).
- [RAW] GPTBot, OpenAI's training crawler, is blocked on `undergradadmissions.stevens.edu` and allowed on www and online. SEO audit (`deliverables/seo-audit-data/metrics.json` key `hosts.admissions.robots.groups`, F10 and its handoff), crawl 2026-11-07; batch 04 `Q robots_training_blocked`, read 2026-11-08. Whether a written Stevens policy calls for the block is `no data`.
- [RAW] www and online sit behind Cloudflare; what its bot settings let through is `no data`. Batch 04, `Q headers`, read 2026-11-08.
- [RAW] On www, 1,749 of 1,859 broken-link records point to `/cdn-cgi/l/email-protection`, which answered 404, and on online all 120 do (SEO audit F2, crawl 2026-11-07). [INFER], as labelled in that finding and not observed in a browser: the path and the Cloudflare server point to Cloudflare's email obfuscation, so tools that do not run JavaScript would see no address.
- [RAW] Structured data: DataForSEO's check found none on any page while the home page capture recorded `WebPage` markup naming `/index`, and the capture inferred no `sameAs` links (SEO audit F9, crawl 2026-11-07, capture 2026-11-07). Site-wide coverage is `no data`.
- [RAW] Only `online.stevens.edu` has an llms.txt, fetched 2026-11-08 (batch 04). Its "ranked No. 1 in New Jersey" claim differs from the program page (batch 04); that matters to the unsourced claims in section 7 only as one more Stevens claim to confirm.
- [INFER] Untested links. The admissions host blocking GPTBot may have no bearing on these answers: no answer cited that host (M `wording.stevens_hosts_cited_answers_by_host`), and the host is thin. Nothing here tests whether any crawler rule, email link or structured-data state affects what any platform said. This report claims no such effect.
- General advice, not observation: clear, sourced passages and consistent naming help any reader or tool. The seo-geo Skill treats this as a heuristic, not a measured effect.

## 11. Recommendations (proposals, in priority order)

These are proposals. No site, content or crawler rule was changed. Each check repeats the same counting on a new, member-approved dated run; re-running the script on these saved files cannot show a change.

1. **Attach a source and year to the outcome claims on the sites**
   - Evidence: [RAW] Gemini's rank-and-outcome sentences about Stevens name a publisher in 8 of 24; 8 of its 14 answers with such a sentence name none; Google AI Mode 5 of 14. The site boilerplate names no source in almost all of 300+ uses (BR9 123 to 125). The llms.txt ranking claim differs from the program page (batch 04). M `wording.B2_outcome_rank_claims`.
   - Owner: Communications (brand report B2).
   - Fix (proposal): Name the publisher and year next to each outcome claim on www and retire any claim with no current source. No effect on answers is claimed.
   - Repeatable check: New member-approved run: `wording.B2_outcome_rank_claims.by_platform`, plus the site-side check in brand report B2.
2. **Choose one core self-description and use it where it counts**
   - Evidence: [RAW] Answers use several: premier and private research university, 0 / 2 / 5 answers; "technology at its core" 0 / 1 / 0; "student-centric" 0 / 0 / 1. M `wording.B1_self_description`. [RAW] The sites use three versions (BR9 54 to 56).
   - Owner: Marketing and communications leadership (brand report B1).
   - Fix (proposal): Pick one statement and apply it to the home page, meta description and boilerplate, as B1 proposes.
   - Repeatable check: Repeat run: `wording.B1_self_description`, with one wording dominant, and B1's site-side check.
3. **Decide how the online programs should appear when someone asks about online degrees**
   - Evidence: [RAW] q08 names Stevens in 0/5, 0/5, 0/5 answers. `online.stevens.edu` is cited in 0 / 1 / 0. "Stevens Online" appears in none. M `stevens.by_query_platform.q08`, `wording.C4_online_unit_naming`.
   - Owner: Communications for the naming (brand report C4). Owner for the online programs' AI presence: `no data`.
   - Fix (proposal): Check whether the online pages plainly state the program, its accreditation and which unit runs it; name the unit consistently.
   - Repeatable check: Repeat q08 on a new member-approved run; `online.stevens.edu` citation count.
4. **Decide whether staging and archive hosts should be public**
   - Evidence: [RAW] Source lists cite `stage.stevens.edu` in 5 answers, `stage2.stevens.edu` in 1 and `web.stevens.edu` in 5, including a 2008-2009 catalog page (`R raw/e2-q03-r4.json` and Appendix B). M `wording.stevens_hosts_cited_answers_by_host`. Whether these hosts are meant to be public is `no data`.
   - Owner: `no data`.
   - Fix (proposal): Confirm which hosts should be reachable and act on that decision.
   - Repeatable check: Repeat run: stage and archive URLs in source lists; re-fetch of those hosts only with member approval.
5. **Look at the topics where Stevens was not named**
   - Evidence: [RAW] q06 international engineering: 0/5, 0/5, 0/5. q12 AI training for companies: 0/5, 0/5, 0/5. q07 financial engineering: 1/5, 0/5, 0/5. M `stevens.by_query_platform`. Whether Stevens has pages answering these is outside this task's inputs: `no data`.
   - Owner: `no data`.
   - Fix (proposal): Check whether a plain, sourced page answers each of these questions for a reader; the AI opportunities proposal can decide which to pursue.
   - Repeatable check: Repeat those queries on a new member-approved run.
6. **Write down a crawler policy and treat the machine-readability handoffs**
   - Evidence: [RAW] GPTBot blocked on admissions, allowed elsewhere (section 10); Stevens' policy is `no data`. The F2 email links and F9 structured data are open handoffs from the SEO audit. [INFER] No effect on AI answers is shown here.
   - Owner: IT and the web team for F2 (SEO audit); a separate structured-data review for F9 (SEO audit); `no data` for the crawler policy.
   - Fix (proposal): Record a one-line policy for search and training crawlers on each host, then decide the GPTBot block.
   - Repeatable check: Re-fetch robots.txt with member approval; F2 and F9 checks in the SEO audit.
7. **Keep a dated baseline and repeat the same method**
   - Evidence: [RAW] This is one run on 2026-11-09. No trend can be claimed. The counting rules are in `analyze_visibility.py` and can be re-applied to a new run.
   - Owner: `no data`.
   - Fix (proposal): If the member wants, make a further dated run under a new approval.
   - Repeatable check: Same query list, same rules, same script; compare only like with like.

## 12. Requests for the member (not made here)

- A separate database lookup for each named host (for example `online.stevens.edu` and `undergradadmissions.stevens.edu`), or a lookup with subdomains included if that option exists, would settle section 8's open question. It needs a new member decision and revised plan, and it adds cost.
- A second dated run of the same 20 queries, under a new approval, is the only way to show change over time.
- Google AI Overviews asked directly, Perplexity and Claude remain `no data`; adding them needs pricing evidence and a new decision (plan, Platforms).

## Appendix A. Each ask's UTC time (all 2026-11-09)

Times are hour:minute:second, five repeats in order r1 to r5. The three q19 repeat-1 pilot answers are from the first attempt (`R ledger.csv`). One Google AI Mode ask (q01 r2) has a datetime but no answer. M `ask_times_utc`.

| Query | ChatGPT | Gemini | Google AI Mode |
| --- | --- | --- | --- |
| q01 | 01:28:33 01:28:36 01:28:36 01:28:35 01:28:34 | 01:32:17 01:32:19 01:33:43 01:32:47 01:32:16 | 01:38:06 01:38:05 01:38:17 01:38:35 01:38:03 |
| q02 | 01:28:32 01:28:31 01:28:39 01:28:34 01:29:05 | 01:32:20 01:34:19 01:32:17 01:32:19 01:32:16 | 01:37:59 01:38:05 01:38:04 01:38:12 01:38:00 |
| q03 | 01:29:50 01:29:50 01:28:41 01:28:38 01:28:37 | 01:32:27 01:33:44 01:32:20 01:33:55 01:32:25 | 01:38:02 01:38:20 01:38:27 01:38:09 01:38:15 |
| q04 | 01:28:33 01:28:33 01:28:38 01:28:36 01:28:37 | 01:32:19 01:32:25 01:32:21 01:32:29 01:32:30 | 01:38:26 01:38:15 01:38:57 01:38:07 01:38:23 |
| q05 | 01:29:37 01:29:06 01:28:46 01:29:00 01:28:44 | 01:32:42 01:32:28 01:32:29 01:32:32 01:32:32 | 01:38:09 01:38:19 01:38:16 01:38:13 01:38:19 |
| q06 | 01:30:05 01:29:03 01:28:48 01:28:47 01:29:30 | 01:32:33 01:34:25 01:32:32 01:33:52 01:32:32 | 01:38:27 01:38:16 01:38:24 01:38:19 01:38:20 |
| q07 | 01:28:58 01:29:02 01:28:57 01:28:54 01:29:56 | 01:32:36 01:32:32 01:33:59 01:34:41 01:32:34 | 01:38:32 01:38:18 01:38:18 01:38:24 01:38:17 |
| q08 | 01:29:01 01:29:00 01:28:56 01:30:08 01:28:57 | 01:33:57 01:32:41 01:32:35 01:32:39 01:34:36 | 01:38:18 01:38:28 01:38:23 01:39:16 01:38:29 |
| q09 | 01:29:25 01:28:52 01:28:47 01:28:48 01:28:48 | 01:32:39 01:32:59 01:32:33 01:32:37 01:32:51 | 01:38:34 01:38:25 01:38:32 01:38:58 01:38:40 |
| q10 | 01:29:00 01:29:35 01:29:03 01:29:07 01:29:01 | 01:32:44 01:33:59 01:32:51 01:32:52 01:32:47 | 01:38:34 01:38:55 01:38:34 01:38:42 01:38:31 |
| q11 | 01:29:08 01:29:00 01:29:40 01:29:14 01:29:34 | 01:34:04 01:33:20 01:32:51 01:33:05 01:34:10 | 01:38:38 01:38:51 01:38:43 01:38:32 01:39:04 |
| q12 | 01:29:01 01:29:00 01:29:03 01:29:44 01:30:01 | 01:34:12 01:32:53 01:32:49 01:32:54 01:33:30 | 01:39:26 01:38:41 01:39:06 01:38:42 01:38:35 |
| q13 | 01:29:21 01:29:53 01:29:11 01:29:11 01:29:09 | 01:33:07 01:34:14 01:32:48 01:32:53 01:34:21 | 01:38:35 01:38:38 01:38:48 01:38:40 01:38:37 |
| q14 | 01:29:20 01:29:16 01:29:18 01:29:21 01:29:12 | 01:33:00 01:33:07 01:33:07 01:34:15 01:32:53 | 01:39:20 01:38:59 01:38:57 01:38:35 01:38:36 |
| q15 | 01:29:13 01:29:15 01:29:11 01:29:49 01:29:47 | 01:32:58 01:32:55 01:33:00 01:32:55 01:32:58 | 01:38:58 01:38:38 01:48:55 01:38:43 01:39:09 |
| q16 | 01:29:11 01:29:12 01:29:12 01:29:49 01:29:10 | 01:32:55 01:35:46 01:33:35 01:33:12 01:33:00 | 01:38:39 01:38:41 01:38:50 01:38:52 01:38:51 |
| q17 | 01:29:09 01:29:08 01:29:07 01:29:18 01:29:18 | 01:34:30 01:34:26 01:32:59 01:33:01 01:33:11 | 01:38:43 01:38:49 01:38:43 01:39:08 01:38:45 |
| q18 | 01:29:17 01:29:20 01:29:14 01:29:17 01:29:13 | 01:35:07 01:33:00 01:33:08 01:34:11 01:34:58 | 01:38:51 01:38:49 01:38:53 01:38:52 01:38:47 |
| q19 | 00:34:38 01:29:33 01:29:16 01:30:01 01:29:21 | 00:37:10 01:33:04 01:33:09 01:33:10 01:33:07 | 00:34:47 01:38:53 01:39:00 01:38:52 01:38:55 |
| q20 | 01:29:53 01:29:19 01:29:24 01:29:22 01:29:29 | 01:33:10 01:33:40 01:34:34 01:34:33 01:33:48 | 01:39:17 01:39:59 01:38:56 01:38:50 01:39:15 |

## Appendix B. Stevens URLs cited, by query and platform

URLs are shown without tracking parameters or text fragments. Asks are the repeats whose source list included the URL. M `stevens.cited_urls_by_query_platform`.

| Query | Platform | URL | Repeats |
| --- | --- | --- | --- |
| q01 | ChatGPT | https://www.stevens.edu/ | r1, r2, r3, r4, r5 |
| q02 | ChatGPT | https://www.stevens.edu/career-center/undergraduate-career-outcomes | r2, r3, r4, r5 |
| q02 | ChatGPT | https://www.stevens.edu/discover-stevens/stevens-by-the-numbers/rankings-recognition | r5 |
| q02 | ChatGPT | https://www.stevens.edu/news/class-of-2025-outcomes-report-stevens-graduates-find-success-with-early | r4, r5 |
| q02 | ChatGPT | https://www.stevens.edu/news/stevens-continues-to-rank-among-best-colleges-in-the-u-s | r1, r2 |
| q02 | ChatGPT | https://www.stevens.edu/news/stevens-soars-to-no-59-in-u-s-news-and-world-reports-national-universities-rankings | r3, r4 |
| q02 | ChatGPT | https://www.stevens.edu/page-branding-landing/facts-statistics | r2 |
| q02 | ChatGPT | https://www.stevens.edu/page-branding-landing/rankings-recognition | r3, r4 |
| q02 | ChatGPT | https://www.stevens.edu/page-right-nav/undergraduate-costs-and-aid | r1 |
| q02 | ChatGPT | https://www.stevens.edu/program/computer-science-bachelor-degree | r3 |
| q02 | Gemini | https://www.stevens.edu/discover-stevens/stevens-by-the-numbers/rankings-recognition | r1, r2, r3, r4, r5 |
| q02 | Gemini | https://www.stevens.edu/indicator/fall-2025/indicator | r1, r3 |
| q02 | Gemini | https://www.stevens.edu/news/stevens-is-top-10-in-the-nation-for-roi-according-to-u-s-news | r2, r4, r5 |
| q02 | Gemini | https://www.stevens.edu/news/stevens-named-among-americas-best-colleges-in-times-inaugural-ranking | r1 |
| q02 | Gemini | https://www.stevens.edu/news/stevens-named-one-of-the-nations-best-colleges-by-the-princeton-review | r3, r4, r5 |
| q02 | Gemini | https://www.stevens.edu/news/the-princeton-review-names-stevens-a-2027-best-value-college | r1, r3, r5 |
| q02 | Google AI Mode | https://www.stevens.edu/career-center/undergraduate-career-outcomes | r1, r4 |
| q02 | Google AI Mode | https://www.stevens.edu/discover-stevens/stevens-by-the-numbers/rankings-recognition | r1, r2, r3, r4 |
| q02 | Google AI Mode | https://www.stevens.edu/news/stevens-is-top-10-in-the-nation-for-roi-according-to-u-s-news | r3, r5 |
| q02 | Google AI Mode | https://www.stevens.edu/news/stevens-named-among-americas-best-colleges-in-times-inaugural-ranking | r2 |
| q03 | ChatGPT | https://stage.stevens.edu/admission-aid/tuition-financial-aid/undergraduate-costs-and-aid | r4 |
| q03 | ChatGPT | https://www.stevens.edu/ | r1, r4 |
| q03 | ChatGPT | https://www.stevens.edu/admission-aid/tuition-financial-aid | r1, r3, r4, r5 |
| q03 | ChatGPT | https://www.stevens.edu/admission-aid/tuition-financial-aid/frequently-asked-questions | r5 |
| q03 | ChatGPT | https://www.stevens.edu/admission-aid/tuition-financial-aid/graduate-costs-and-funding | r4, r5 |
| q03 | ChatGPT | https://www.stevens.edu/admission-aid/tuition-financial-aid/how-to-apply-for-aid | r2, r3 |
| q03 | ChatGPT | https://www.stevens.edu/admission-aid/tuition-financial-aid/undergraduate-costs-and-aid | r2 |
| q03 | ChatGPT | https://www.stevens.edu/admission-aid/tuition-financial-aid/undergraduate-costs-and-aid/the-stevens-investment | r1, r2 |
| q03 | ChatGPT | https://www.stevens.edu/admission-aid/tuition-financial-aid/undergraduate-scholarships-and-aid | r1, r2, r4, r5 |
| q03 | ChatGPT | https://www.stevens.edu/office-of-student-accounts/tuition-and-fees | r2, r3, r4, r5 |
| q03 | ChatGPT | https://www.stevens.edu/page-basic/stevens-need-based-aid | r5 |
| q03 | ChatGPT | https://www.stevens.edu/page-chapter/tuition-and-fees | r1 |
| q03 | ChatGPT | https://www.stevens.edu/page-right-nav/undergraduate-costs-and-aid | r1, r2, r3, r5 |
| q03 | Gemini | https://web.stevens.edu/catalog/archive/2008-2009/aid/index.html | r4 |
| q03 | Gemini | https://web.stevens.edu/catalog/archive/2024-2025/en/catalog/academic-catalog/tuition-fees-and-other-expenses-for-undergraduate-students/tuition-and-fees.html | r2 |
| q03 | Gemini | https://www.stevens.edu/admission-aid/tuition-financial-aid | r5 |
| q03 | Gemini | https://www.stevens.edu/admission-aid/tuition-financial-aid/graduate-costs-and-funding | r1, r3, r4 |
| q03 | Gemini | https://www.stevens.edu/admission-aid/tuition-financial-aid/stevens-scholarships | r1, r2, r3 |
| q03 | Gemini | https://www.stevens.edu/admission-aid/tuition-financial-aid/undergraduate-costs-and-aid | r1, r2, r3, r4, r5 |
| q03 | Gemini | https://www.stevens.edu/admission-aid/tuition-financial-aid/undergraduate-scholarships-and-aid | r1, r2, r3, r4, r5 |
| q03 | Gemini | https://www.stevens.edu/center-for-the-advancement-of-secure-systems-and-information-assurance/scholarships | r1, r2 |
| q03 | Gemini | https://www.stevens.edu/news/stevens-announces-the-stevens-investment-a-transformative-plan-to-promote | r1 |
| q03 | Gemini | https://www.stevens.edu/news/your-financial-aid-questions-answered | r1, r2 |
| q03 | Gemini | https://www.stevens.edu/office-of-student-accounts/tuition-and-fees | r1, r2, r3, r4, r5 |
| q03 | Google AI Mode | https://www.stevens.edu/admission-aid/tuition-financial-aid/undergraduate-costs-and-aid | r1, r4, r5 |
| q03 | Google AI Mode | https://www.stevens.edu/admission-aid/tuition-financial-aid/undergraduate-scholarships-and-aid | r1, r2, r4, r5 |
| q03 | Google AI Mode | https://www.stevens.edu/office-of-student-accounts/tuition-and-fees | r1, r2, r3 |
| q04 | ChatGPT | https://assets.stevens.edu/mviowpldu823/2zUxKdJEW7cZfrwg5TSrFh/23047b8c60731ee4288b09567befe833/CDS-2025-2026-PDF_Final.pdf | r1 |
| q04 | ChatGPT | https://assets.stevens.edu/mviowpldu823/3UEOxHKHu8NfqyLxwqBmZP/86f651ed176aae469c805a50cee0d4ee/CDS-2025-2026-PDF_3.12_updated.pdf | r3 |
| q04 | ChatGPT | https://assets.stevens.edu/mviowpldu823/pR718J5DV0Apj1kXi6Asw/cae202b5e9d214d97a0f3a8c9a6094a9/Fact_sheet_2025-2026_ADA.pdf | r4 |
| q04 | ChatGPT | https://www.stevens.edu/discover-stevens/stevens-by-the-numbers/facts-statistics | r5 |
| q04 | ChatGPT | https://www.stevens.edu/page-branding-landing/facts-statistics | r1, r2, r3, r4, r5 |
| q04 | Gemini | https://www.stevens.edu/discover-stevens/stevens-by-the-numbers/facts-statistics | r2, r3 |
| q04 | Google AI Mode | https://assets.stevens.edu/mviowpldu823/3UEOxHKHu8NfqyLxwqBmZP/86f651ed176aae469c805a50cee0d4ee/CDS-2025-2026-PDF_3.12_updated.pdf | r2 |
| q04 | Google AI Mode | https://www.stevens.edu/discover-stevens/stevens-by-the-numbers/facts-statistics | r1, r2, r3, r4, r5 |
| q05 | ChatGPT | https://www.stevens.edu/ | r3 |
| q10 | ChatGPT | https://www.stevens.edu/ | r1, r4, r5 |
| q10 | ChatGPT | https://www.stevens.edu/research | r5 |
| q10 | Gemini | https://www.stevens.edu/stevens-institute-for-artificial-intelligence | r1, r2 |
| q10 | Google AI Mode | https://www.stevens.edu/stevens-institute-for-artificial-intelligence | r5 |
| q11 | ChatGPT | https://www.stevens.edu/ | r1, r3 |
| q11 | ChatGPT | https://www.stevens.edu/career-center/recruiting-events | r4 |
| q13 | ChatGPT | https://assets.stevens.edu/mviowpldu823/49NjQk5s3rDEc57zgYyiuc/08e3d413dba8b964ae676d160984e45b/Stevens_Graduate_Viewbook.pdf | r2 |
| q13 | ChatGPT | https://assets.stevens.edu/mviowpldu823/7xvlhuCGIN12s19y5Kjnvr/c3b8370e7d9a6fbdfdad804aa0d74757/Research_and_Innovation_SP_260429.pdf | r3 |
| q13 | ChatGPT | https://assets.stevens.edu/mviowpldu823/80bkDTnttxZ0C0tq1Cg42/86239486a9eb72b05102801056b2f41d/SES_2028_Strategic_Plan_EXTERNAL.pdf | r5 |
| q13 | ChatGPT | https://assets.stevens.edu/mviowpldu823/XgdGpznf1XzqyJHpx6dPg/9aec18ed0652922c684de7750bf48fce/Stevens-Grad-Component-Research-2024-WEBB-CB__1_.pdf | r1 |
| q13 | ChatGPT | https://researchwith.stevens.edu/ | r2, r4, r5 |
| q13 | ChatGPT | https://www.stevens.edu/news/stevens-innovation-rooted-in-purpose | r2 |
| q13 | ChatGPT | https://www.stevens.edu/page-branding-landing/corporate-affiliate-programs-research-centers-and-labs-corporate | r1 |
| q13 | ChatGPT | https://www.stevens.edu/page-branding-landing/research-centers-and-labs | r4, r5 |
| q13 | ChatGPT | https://www.stevens.edu/page-branding-landing/technology-with-purpose | r1, r4, r5 |
| q13 | ChatGPT | https://www.stevens.edu/page-landing/faculty-research | r2, r3, r4 |
| q13 | ChatGPT | https://www.stevens.edu/page-landing/research-centers-and-labs | r2, r4, r5 |
| q13 | ChatGPT | https://www.stevens.edu/page-minisite-landing/doctoral-research-at-stevens | r1, r2 |
| q13 | ChatGPT | https://www.stevens.edu/page-minisite-landing/research | r3 |
| q13 | ChatGPT | https://www.stevens.edu/page-right-nav/research-centers-and-facilities | r1 |
| q13 | ChatGPT | https://www.stevens.edu/page-right-nav/research-pillars | r2, r3, r4, r5 |
| q13 | ChatGPT | https://www.stevens.edu/research/faculty-research | r1, r5 |
| q13 | ChatGPT | https://www.stevens.edu/research/research-centers-and-labs | r1, r3 |
| q13 | ChatGPT | https://www.stevens.edu/research/research-pillars | r1 |
| q13 | ChatGPT | https://www.stevens.edu/research/technology-purpose/technology-with-purpose | r3 |
| q13 | ChatGPT | https://www.stevens.edu/school-computing/research | r5 |
| q13 | ChatGPT | https://www.stevens.edu/school-engineering-science/research | r2, r4 |
| q13 | ChatGPT | https://www.stevens.edu/stevens-institute-for-artificial-intelligence | r1, r5 |
| q13 | Gemini | https://www.stevens.edu/advanced-quantum-materials-lab/facilities | r1 |
| q13 | Gemini | https://www.stevens.edu/corporate-relations/corporate-affiliate-programs-research-centers-and-labs-corporate | r1 |
| q13 | Gemini | https://www.stevens.edu/discover-stevens/driven-by-innovation | r4 |
| q13 | Gemini | https://www.stevens.edu/discover-stevens/strategic-plan/strategic-plan-2017-2022/foundational-pillars-areas-of-strength-and-opportunity | r1, r2, r3, r4, r5 |
| q13 | Gemini | https://www.stevens.edu/discover-stevens/strategic-plan/strategic-plan-2017-2022/goals/research-and-scholarship | r2 |
| q13 | Gemini | https://www.stevens.edu/graduate-education/doctoral-research-at-stevens | r1, r2, r3 |
| q13 | Gemini | https://www.stevens.edu/news/schaefer-school-sets-new-record-with-usd77-3-million-in-research-funding | r2 |
| q13 | Gemini | https://www.stevens.edu/news/stevens-innovation-rooted-in-purpose | r1, r2, r3, r4, r5 |
| q13 | Gemini | https://www.stevens.edu/research-0 | r1, r2, r4 |
| q13 | Gemini | https://www.stevens.edu/research/faculty-research | r3, r5 |
| q13 | Gemini | https://www.stevens.edu/research/research-centers-and-labs | r1, r3, r4, r5 |
| q13 | Gemini | https://www.stevens.edu/research/research-centers-and-labs/research-centers-and-labs | r1, r4 |
| q13 | Gemini | https://www.stevens.edu/research/research-pillars | r3, r5 |
| q13 | Gemini | https://www.stevens.edu/school-engineering-science/research | r4 |
| q13 | Gemini | https://www.stevens.edu/school-engineering-science/research/centers-facilities | r1, r3, r4, r5 |
| q13 | Gemini | https://www.stevens.edu/school-engineering-science/research/innovation | r1, r2, r4 |
| q13 | Gemini | https://www.stevens.edu/undergraduate-research/undergraduate-research-scholarships | r2 |
| q13 | Google AI Mode | https://assets.stevens.edu/mviowpldu823/266O5yVsdB9alr2lLZ9vuR/095ede05192fb3035f3542d3070a4ef8/MSC_Homepage_Showcase.pdf | r5 |
| q13 | Google AI Mode | https://www.stevens.edu/discover-stevens/stevens-by-the-numbers/rankings-recognition | r2 |
| q13 | Google AI Mode | https://www.stevens.edu/discover-stevens/strategic-plan/strategic-plan-2017-2022/foundational-pillars-areas-of-strength-and-opportunity | r1, r2, r5 |
| q13 | Google AI Mode | https://www.stevens.edu/news/schaefer-school-sets-new-record-with-usd77-3-million-in-research-funding | r1 |
| q13 | Google AI Mode | https://www.stevens.edu/research/faculty-research | r1 |
| q13 | Google AI Mode | https://www.stevens.edu/research/research-centers-and-labs | r1, r3, r4 |
| q13 | Google AI Mode | https://www.stevens.edu/research/research-pillars | r2, r3, r4, r5 |
| q14 | ChatGPT | https://www.stevens.edu/school-engineering-science/departments/systems-engineering/research | r4 |
| q15 | ChatGPT | https://www.stevens.edu/page-basic/ses-ceoe-marsooli-research-lab | r2 |
| q15 | Gemini | https://www.stevens.edu/research/research-pillars/urban-and-coastal-resilience | r3, r4 |
| q15 | Google AI Mode | https://www.stevens.edu/research/research-pillars/urban-and-coastal-resilience | r4 |
| q16 | ChatGPT | https://stage.stevens.edu/news/dr-gabriela-ciocarlie-named-interim-director-of-the-stevens-institute-for-artificial-intelligence | r1, r2, r5 |
| q16 | ChatGPT | https://stage2.stevens.edu/news/dr-gabriela-ciocarlie-named-interim-director-of-the-stevens-institute-for-artificial-intelligence | r4 |
| q16 | ChatGPT | https://www.stevens.edu/news/stevens-launches-stevens-institute-artificial-intelligence | r2 |
| q16 | ChatGPT | https://www.stevens.edu/page-minisite-landing/stevens-institute-for-artificial-intelligence | r3, r4 |
| q16 | ChatGPT | https://www.stevens.edu/page-right-nav/academic-programs | r4 |
| q16 | ChatGPT | https://www.stevens.edu/research/research-pillars/artificial-intelligence | r1, r5 |
| q16 | ChatGPT | https://www.stevens.edu/stevens-institute-for-artificial-intelligence | r1, r2, r3, r4, r5 |
| q16 | ChatGPT | https://www.stevens.edu/stevens-institute-for-artificial-intelligence/academic-programs | r1, r2, r3, r4, r5 |
| q16 | Gemini | https://www.stevens.edu/innovation-in-ai | r2, r5 |
| q16 | Gemini | https://www.stevens.edu/it/programs-projects | r2 |
| q16 | Gemini | https://www.stevens.edu/it/programs-projects/artificial-intelligence | r1 |
| q16 | Gemini | https://www.stevens.edu/news/new-ai-degree-launches-fall-2026 | r2 |
| q16 | Gemini | https://www.stevens.edu/news/stevens-is-all-in-on-ai | r2 |
| q16 | Gemini | https://www.stevens.edu/page-graduate-admission-landing/test | r1 |
| q16 | Gemini | https://www.stevens.edu/program/bachelors-degree-in-artificial-intelligence | r2 |
| q16 | Gemini | https://www.stevens.edu/research/research-centers-and-labs | r4 |
| q16 | Gemini | https://www.stevens.edu/research/research-centers-and-labs/center-for-complex-systems-enterprises/faculty-researchers | r1 |
| q16 | Gemini | https://www.stevens.edu/research/research-centers-and-labs/research-centers-and-labs | r4 |
| q16 | Gemini | https://www.stevens.edu/research/research-pillars/artificial-intelligence | r2, r3, r4, r5 |
| q16 | Gemini | https://www.stevens.edu/school-computing/faculty | r1 |
| q16 | Gemini | https://www.stevens.edu/school-computing/research | r4 |
| q16 | Gemini | https://www.stevens.edu/school-engineering-science/popular-programs | r2, r3 |
| q16 | Gemini | https://www.stevens.edu/school-engineering-science/research/centers-facilities | r4 |
| q16 | Gemini | https://www.stevens.edu/stevens-institute-for-artificial-intelligence | r1, r2, r3, r4, r5 |
| q16 | Gemini | https://www.stevens.edu/stevens-institute-for-artificial-intelligence/academic-programs | r1, r3, r5 |
| q16 | Gemini | https://www.stevens.edu/stevens-institute-for-artificial-intelligence/affiliated-faculty | r1 |
| q16 | Gemini | https://www.stevens.edu/stevens-institute-for-artificial-intelligence/news | r1 |
| q16 | Gemini | https://www.stevens.edu/stevens-institute-for-artificial-intelligence/research-projects | r2, r3, r5 |
| q16 | Google AI Mode | https://www.stevens.edu/program/bachelors-degree-in-artificial-intelligence | r1 |
| q16 | Google AI Mode | https://www.stevens.edu/stevens-institute-for-artificial-intelligence | r1, r2, r3, r4, r5 |
| q17 | Gemini | https://assets.stevens.edu/mviowpldu823/6zPfTiAiNn0MvZRtKbLcA1/1b63b0106ec7a2bc16833f1408f8ffdc/Staff_Compensation_Program_Employee_Guide_November_2021_11.4.21.pdf | r3 |
| q17 | Gemini | https://assets.stevens.edu/mviowpldu823/73aVwLueg6kLTc2nUw8kxP/b5acf64985e918f1a951d945f980fb9e/Stevens_Employee_Manual_2022-2023.pdf | r2 |
| q17 | Gemini | https://www.stevens.edu/hr/additional-benefits | r1, r4 |
| q17 | Gemini | https://www.stevens.edu/hr/total-rewards | r1, r3, r4 |
| q17 | Gemini | https://www.stevens.edu/page-chapter/compensation | r4, r5 |
| q17 | Gemini | https://www.stevens.edu/page-chapter/time-off-and-leaves | r1, r4 |
| q17 | Google AI Mode | https://www.stevens.edu/ | r4 |
| q17 | Google AI Mode | https://www.stevens.edu/hr/additional-benefits | r3, r5 |
| q17 | Google AI Mode | https://www.stevens.edu/hr/careers-at-stevens | r1, r2, r4 |
| q17 | Google AI Mode | https://www.stevens.edu/hr/meet-the-hr-team | r3 |
| q17 | Google AI Mode | https://www.stevens.edu/hr/total-rewards | r1, r4, r5 |
| q18 | ChatGPT | https://www.stevens.edu/hr/careers-at-stevens | r5 |
| q18 | ChatGPT | https://www.stevens.edu/page-right-nav/cs-open-faculty-positions | r4, r5 |
| q18 | ChatGPT | https://www.stevens.edu/page-right-nav/me-open-faculty-positions | r4, r5 |
| q18 | ChatGPT | https://www.stevens.edu/page-right-nav/open-faculty-positions | r4, r5 |
| q18 | Gemini | https://www.stevens.edu/academics/graduate-study/graduate-career | r2 |
| q18 | Gemini | https://www.stevens.edu/advanced-quantum-materials-lab/positions | r1, r3, r5 |
| q18 | Gemini | https://www.stevens.edu/hr/careers-at-stevens | r2, r5 |
| q18 | Gemini | https://www.stevens.edu/school-computing/careers | r1, r2, r4 |
| q18 | Gemini | https://www.stevens.edu/school-engineering-science/departments/electrical-computer-engineering/careers | r4 |
| q18 | Gemini | https://www.stevens.edu/school-engineering-science/departments/mechanical-engineering/careers | r4, r5 |
| q18 | Gemini | https://www.stevens.edu/student-life/career-center | r2 |
| q18 | Google AI Mode | https://www.stevens.edu/hr/careers-at-stevens | r1, r2, r3, r4, r5 |
| q18 | Google AI Mode | https://www.stevens.edu/school-computing/careers | r1, r3, r5 |
| q19 | ChatGPT | https://assets.stevens.edu/mviowpldu823/1on7ek1R7vPusi5hSGzEGH/5fe28833190db8a131ab8dcbb2409e8d/Stevens-Graduate-Viewbook-2026-WEB.pdf | r2 |
| q19 | ChatGPT | https://assets.stevens.edu/mviowpldu823/49NjQk5s3rDEc57zgYyiuc/08e3d413dba8b964ae676d160984e45b/Stevens_Graduate_Viewbook.pdf | r2 |
| q19 | ChatGPT | https://web.stevens.edu/catalog/archive/2023-2024/en/catalog/academic-catalog/our-history-and-mission.html | r1, r2, r5 |
| q19 | ChatGPT | https://www.stevens.edu/ | r1 |
| q19 | ChatGPT | https://www.stevens.edu/academics/our-schools | r5 |
| q19 | ChatGPT | https://www.stevens.edu/choose-stevens | r1, r2, r3 |
| q19 | ChatGPT | https://www.stevens.edu/discover-stevens/our-history/stevens-history | r2, r5 |
| q19 | ChatGPT | https://www.stevens.edu/discover-stevens/stevens-by-the-numbers/rankings-recognition | r3, r4 |
| q19 | ChatGPT | https://www.stevens.edu/page-landing/academics-at-stevens | r1, r5 |
| q19 | ChatGPT | https://www.stevens.edu/page-right-nav/research-pillars | r5 |
| q19 | ChatGPT | https://www.stevens.edu/school-engineering-science/about | r1, r2, r3, r4, r5 |
| q19 | Gemini | https://www.stevens.edu/discover-stevens/stevens-by-the-numbers/rankings-recognition | r2, r3, r5 |
| q19 | Gemini | https://www.stevens.edu/news/stevens-schools-ranked-in-top-80-nationally-in-2026-u-s-news-best-graduate | r2, r3, r5 |
| q19 | Google AI Mode | https://www.stevens.edu/academics/program-finder | r5 |
| q19 | Google AI Mode | https://www.stevens.edu/discover-stevens/stevens-by-the-numbers/rankings-recognition | r1, r2, r3, r5 |
| q20 | ChatGPT | https://stage.stevens.edu/school-engineering-science | r3 |
| q20 | ChatGPT | https://www.stevens.edu/news/stevens-named-among-americas-best-colleges-in-times-inaugural-ranking | r5 |
| q20 | ChatGPT | https://www.stevens.edu/news/stevens-schools-ranked-in-top-80-nationally-in-2026-u-s-news-best-graduate | r1 |
| q20 | ChatGPT | https://www.stevens.edu/news/stevens-soars-to-no-59-in-u-s-news-and-world-reports-national-universities-rankings | r1, r2, r3, r4, r5 |
| q20 | ChatGPT | https://www.stevens.edu/page-branding-landing/rankings-recognition | r1, r2, r4, r5 |
| q20 | ChatGPT | https://www.stevens.edu/school-engineering-science | r2 |
| q20 | ChatGPT | https://www.stevens.edu/school-engineering-science/about | r1, r2, r3, r4, r5 |
| q20 | Gemini | https://online.stevens.edu/blog/stevens-time-americas-best-colleges-ranking/ | r3 |
| q20 | Gemini | https://www.stevens.edu/discover-stevens/stevens-by-the-numbers/rankings-recognition | r1, r3 |
| q20 | Gemini | https://www.stevens.edu/news/stevens-continues-to-rank-among-best-colleges-in-the-u-s | r1, r2, r4, r5 |
| q20 | Gemini | https://www.stevens.edu/news/stevens-schools-ranked-in-top-80-nationally-in-2026-u-s-news-best-graduate | r3 |
| q20 | Gemini | https://www.stevens.edu/news/stevens-soars-to-no-59-in-u-s-news-and-world-reports-national-universities-rankings | r3 |
| q20 | Google AI Mode | https://www.stevens.edu/news/stevens-named-among-americas-best-colleges-in-times-inaugural-ranking | r4 |
| q20 | Google AI Mode | https://www.stevens.edu/news/stevens-ranks-no-36-nationally-of-2024-best-colleges-in-the-u-s | r1 |
| q20 | Google AI Mode | https://www.stevens.edu/news/stevens-soars-to-no-59-in-u-s-news-and-world-reports-national-universities-rankings | r1, r4 |

## For the leadership report

- We asked ChatGPT, Gemini and Google AI Mode 20 questions, five times each, on 9 November 2026, about Stevens and seven comparable schools.
- On questions about New Jersey and New York, the answers named Stevens most of the time: in 20 of 20 ChatGPT answers, 18 of 20 Gemini answers and 15 of 19 Google AI Mode answers. NJIT was next. Most of the other peers were not named on those questions.
- On broader questions, Stevens was named in 6 of 30 answers on each platform. It was named in none of the answers about engineering for international students, online master's degrees in data science, or AI training for companies.
- Being named is not the same as being cited. Often an answer named Stevens without linking to a Stevens page. On the New Jersey and New York questions, 10 of the 12 ChatGPT answers that did cite Stevens linked only to its home page.
- When answers repeat Stevens' outcome claims, they often do not say who ranked Stevens. On the Stevens websites, the same claims usually name no source either.
- The answers do not repeat Stevens' old student figure. One answer says how many schools Stevens has, and its count of four schools and one college matches Stevens' official wording.
- A separate database of past AI answers was also checked. Many of its top entries were unrelated to the school. It cannot be compared across schools.
- This is one day's snapshot. It does not show a trend, and it does not show any effect on rankings, traffic, applications or enrolment.

## Handoff to the AI opportunities proposal

- Observed on 2026-11-09 UTC, on these queries only: how often Stevens is named on regional questions, its absence on international engineering, online data science and AI training for companies, and the difference between being named and being cited (sections 2, 4, 6).
- Questions to pursue, as proposals: which of the topics in recommendations 3 and 5 Stevens wants to be named for, and what page or claim would plainly answer each one.
- Open from other reports: C7 and the GPTBot block (section 10), the unsourced outcome claims (section 7, brand report B2), the F2 and F9 machine-readability items.
- Limits to carry forward: one run, one day, a sample; the database lookup is past answers, may not cover subdomains (section 8) and is not comparable across schools; no effect on any outcome is shown.
