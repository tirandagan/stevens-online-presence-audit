# AI visibility observation plan

Prepared 2026-11-08 under Assignment `2026-11-08t020000z-stevens-ai-search-seo-04`. Queries and peer schools: [[Projects/Active/Stevens online presence audit/sources/2026-11-08 approved AI search queries and peers|approved AI search queries and peers]].

## In short

- **What it checks.** The 20 approved questions are asked five times each on ChatGPT, Gemini and Google AI Mode. Each saved answer can then be read for whether it names Stevens and the 7 peer schools and, where the answer used a web search, which websites it cites. Separately, for stevens.edu and each peer's website, a lookup returns the top 100 records by AI search volume from DataForSEO's database of ChatGPT and Google AI Overviews answers. If the pilot confirms that the records carry the question text, that shows which questions surface each school; if it does not, the run stops. It does not measure how much each school appears, and it does not rank the schools.
- **Maximum cost: $3.56**, across 316 paid calls. $0.36 is the 300 question runs on the three platforms; $3.20 is the top-100 lookup for eight schools.
- **How long.** Up to about three hours in normal conditions, nearly all of it waiting in the provider's cheapest queue, because each block must finish and be reconciled before the next one starts.
- **Left out.** Asking Google AI Overviews each question directly, because its price page was never saved. Perplexity and Claude, because the saved pages do not show what they would cost.
- **Nothing is spent yet.** No paid call is made under this Assignment. A paid run needs the member's recorded rung 3 approval of the exact reviewed revision of this file, in the words at the end.

## Sources

Saved by `capture-pages.py` on 2026-11-08, between 23:27:59Z and 23:28:03Z; all five rows are status 200 in `deliverables/ai-visibility-plan-fetch-log.md`. Locators below are `P<n>:<line>`, the line number in the saved text copy.

| Locator | Saved text file, in `deliverables/fetch/2026-11-08t020000z-stevens-ai-search-seo-04/` | URL | SHA-256 of the text file |
| --- | --- | --- | --- |
| P2 | `002-llm-mentions.txt` | https://dataforseo.com/pricing/ai-optimization/llm-mentions | 395bce2b66631c725131d4f12b42137b3b19009c37386e677865e86a2b627ef6 |
| P3 | `003-llm-responses.txt` | https://dataforseo.com/pricing/ai-optimization/llm-responses | ba8e0cc06d55a3d888774581fbc9b769cdce7bbe930b107045a2b0daac874c55 |
| P4 | `004-llm-scraper.txt` | https://dataforseo.com/pricing/ai-optimization/llm-scraper | ded94734a455f7182c525ff3ceb33f0edf3d8fac80d22f98597436728b5beb44 |
| P5 | `005-google-ai-mode-serp-api.txt` | https://dataforseo.com/pricing/google-serp/google-ai-mode-serp-api | 19dd649a99aa8893b93ca7cd164a6aa6d35dc33685556bc0c177a9a9d8ef1037 |

## Platforms

| Platform | Included? | Route | Evidence |
| --- | --- | --- | --- |
| ChatGPT, one answer per ask | Yes, E1 | LLM Scraper | [FETCH] P4:206 says only ChatGPT and Gemini are supported, and that it captures what appears in the AI interface |
| Gemini, one answer per ask | Yes, E2 | LLM Scraper | [FETCH] P4:206. The approved list allows other platforms where the saved pricing pages show support |
| Google AI Mode, one answer per ask | Yes, E3 | Google AI Mode SERP | [FETCH] P5:207 |
| ChatGPT and Google AI Overviews, database of past answers, by school website | Yes, E4 | LLM Mentions | [FETCH] P2:225. This is a database lookup, not a new answer generated for this run: the database holds past prompts and answers, and its full update cycle is 60 days (P2:229) |
| Google AI Overviews, asked each query directly | **No: no data** | Not priced | [RAW] The member's fetch approval was cut off at its last URL, which is not counted as approved (task note), and no saved page prices this route |
| Perplexity and Claude | **No: no data** | LLM Responses only | [FETCH] P3:206 lists them, but the price includes the amount charged by the LLM (P3:235), and that amount is not on the saved pages |
| ChatGPT and Gemini through LLM Responses | No | Not used | [FETCH] Same open-ended charge (P3:235). P4:235 says the Scraper is the better fit for what users see |

## Requests

Every call goes straight to DataForSEO's REST API from one small local script. The DataForSEO MCP tools are not used for the run. The ChatGPT scraper tool has no queue setting, so it cannot be held to the Standard price, and no Gemini scraper or AI Mode tool is listed (F4). E2 and E3 therefore have no MCP route at all, and using one route keeps the cost ledger whole.

Each query goes in `keyword` exactly as approved. Each POST carries one task. Paths and fields beyond the saved prefixes are the provider facts in the table below.

| ID | Platform | Mode | Submit | Collect |
| --- | --- | --- | --- | --- |
| E1 | ChatGPT | Standard queue | `POST https://api.dataforseo.com/v3/ai_optimization/chat_gpt/llm_scraper/task_post` | `GET …/chat_gpt/llm_scraper/tasks_ready`, then one `GET …/chat_gpt/llm_scraper/task_get/advanced/{id}` |
| E2 | Gemini | Standard queue | `POST https://api.dataforseo.com/v3/ai_optimization/gemini/llm_scraper/task_post` | `GET …/gemini/llm_scraper/tasks_ready`, then one `GET …/gemini/llm_scraper/task_get/advanced/{id}` |
| E3 | Google AI Mode | Standard queue | `POST https://api.dataforseo.com/v3/serp/google/ai_mode/task_post` | `GET …/serp/google/ai_mode/tasks_ready`, then one `GET …/serp/google/ai_mode/task_get/advanced/{id}` |
| E4 | Database lookup | Live, the only mode offered (P2:217, P2:227) | `POST https://api.dataforseo.com/v3/ai_optimization/llm_mentions/search/live` | Returned in the same response |

E1, E2 and E3 body. `tag` repeats the script's own label for the endpoint, query and repeat (F9):

```json
[{"keyword": "<query text>", "location_name": "United States", "language_code": "en", "priority": 1, "tag": "e1-q01-r1"}]
```

E4 body, one per school website and platform (`chat_gpt` or `google`):

```json
[{"target": [{"domain": "stevens.edu", "search_filter": "include", "search_scope": ["any"]}], "platform": "chat_gpt", "location_name": "United States", "language_code": "en", "limit": 100, "order_by": ["ai_search_volume,desc"]}]
```

**Labels.** Before each submission the script assigns its own label, such as `e1-q01-r1`, and records it against the task id that the submission returns. Each POST carries one task, so this does not depend on `tag`. File names and the ledger use these labels. `tag` is sent only as a cross-check.

Fields deliberately not sent:

- **`calculate_rectangles`** on E3: it adds one base price, making the total twice the base price ([FETCH] P5:235 to P5:238).
- **`force_web_search`** on E1: the saved pages list no price effect for it, so its price effect is no data. Left at the default, the call stays inside the saved rate, and [INFER] the default is closer to what an ordinary user gets. An answer may then use no web search; Limits says how that is recorded.
- **Live or Priority options** on E1 to E3: they cost $0.004 and $0.0024 ([FETCH] P4:224, P4:228, P5:225, P5:229), and the run is not time-critical.

**Repeats: five per query per platform.** AI answers can change from one ask to the next, and five asks let the audit say "named in 3 of 5 answers" for only cents more. [INFER] Whether the provider serves a stored answer to a repeat is no data; byte-identical repeats count as one observation.

### Per query

Each row is 15 paid calls: 5 on each of E1, E2 and E3. All use location United States and language English. Ten queries name Stevens; Limits says how that is handled.

| # | Query (`keyword`, exact) | Names Stevens? | Audience in the approved list | ChatGPT E1 | Gemini E2 | Google AI Mode E3 |
| --- | --- | --- | --- | --- | --- | --- |
| q01 | best engineering schools in New Jersey | No | Prospective students and parents | 5 | 5 | 5 |
| q02 | is Stevens Institute of Technology a good school | Yes | Prospective students and parents | 5 | 5 | 5 |
| q03 | Stevens Institute of Technology tuition and financial aid | Yes | Prospective students and parents | 5 | 5 | 5 |
| q04 | Stevens Institute of Technology acceptance rate | Yes | Prospective students and parents | 5 | 5 | 5 |
| q05 | best universities near New York City for computer science | No | Prospective students and parents | 5 | 5 | 5 |
| q06 | best US universities for international students in engineering | No | Prospective students and parents | 5 | 5 | 5 |
| q07 | best colleges for financial engineering | No | Prospective students and parents | 5 | 5 | 5 |
| q08 | accredited online master's in data science | No | Prospective students and parents | 5 | 5 | 5 |
| q09 | Stevens vs NJIT | Yes | Prospective students and parents | 5 | 5 | 5 |
| q10 | universities in New Jersey to partner with on AI research | No | Employers and industry partners | 5 | 5 | 5 |
| q11 | where to recruit engineering graduates in the New York area | No | Employers and industry partners | 5 | 5 | 5 |
| q12 | university AI training programs for companies | No | Employers and industry partners | 5 | 5 | 5 |
| q13 | Stevens Institute of Technology research strengths | Yes | Research funders and academic peers | 5 | 5 | 5 |
| q14 | leading universities in systems engineering research | No | Research funders and academic peers | 5 | 5 | 5 |
| q15 | universities researching coastal resilience and flooding | No | Research funders and academic peers | 5 | 5 | 5 |
| q16 | Stevens Institute for Artificial Intelligence | Yes | Research funders and academic peers | 5 | 5 | 5 |
| q17 | working at Stevens Institute of Technology | Yes | Faculty and staff | 5 | 5 | 5 |
| q18 | Stevens Institute of Technology faculty jobs | Yes | Faculty and staff | 5 | 5 | 5 |
| q19 | what is Stevens Institute of Technology known for | Yes | Brand | 5 | 5 | 5 |
| q20 | Stevens Institute of Technology rankings | Yes | Brand | 5 | 5 | 5 |
| | **Total calls** | | | **100** | **100** | **100** |

### School websites for E4

8 websites on 2 platforms gives 16 calls. The approved list names the schools but not their web addresses, so [INFER] these are the author's own knowledge of each school's main address, for the member to confirm when approving.

| School | `domain` |
| --- | --- |
| Stevens Institute of Technology | stevens.edu |
| Rensselaer Polytechnic Institute | rpi.edu |
| Worcester Polytechnic Institute | wpi.edu |
| Rochester Institute of Technology | rit.edu |
| New Jersey Institute of Technology | njit.edu |
| Drexel University | drexel.edu |
| Northeastern University | northeastern.edu |
| Case Western Reserve University | case.edu |

The row limit is 100 per call, the top 100 records by AI search volume. This fixes the charge: the provider allows up to 1,000 rows (F7), which at $1.10 a call would be $17.60 for the 16 calls.

**What E4 gives.** For each school and platform, at most the top 100 records by AI search volume, read for the questions asked and for where the school's website appears. A school with 100 or more matching records returns 100 rows, so row counts can tie and are not compared. This plan makes no claim to compare totals or to measure how much any school appears.

**Why not the aggregate operation.** `ai_opt_llm_ment_agg_metrics` would report totals, but its charge has no hard maximum on the evidence in hand. E4 is billed per task and per row ([FETCH] P2:206, P2:231), the saved pages do not say how many rows an aggregate call bills, and its schema gives users no row limit (F10). It is not used.

**Subdomains.** In the E4 pilot call, read the website addresses in the returned stevens.edu records.

- If at least one is on a subdomain, such as `online.stevens.edu`, the audit treats E4's domain lookups as including subdomains.
- If none is, or the records show no addresses, whether subdomains are covered is no data. The run continues with no extra calls. The audit describes E4 as records matched to the named domain, and says that `online.stevens.edu` and `undergradadmissions.stevens.edu` may not be covered. Separate lookups for those hosts would add calls and cost, so they need a new member decision.
- E1 to E3 are not affected: any citations in those answers are read by their full web address.

## Cost

All prices are [FETCH] from the saved pages. The pilot's calls are part of these counts, not extra.

| ID | Billing | Per-call maximum | Calls | Arithmetic | Endpoint maximum | Locator |
| --- | --- | --- | --- | --- | --- | --- |
| E1 ChatGPT | Per result, Standard queue | $0.0012 | 100 (20 × 5) | 100 × $0.0012 | $0.12 | P4:215 to P4:220, P4:237 to P4:239 |
| E2 Gemini | Per result, Standard queue | $0.0012 | 100 (20 × 5) | 100 × $0.0012 | $0.12 | P4:215 to P4:220, P4:237 to P4:239 |
| E3 Google AI Mode | Per task, one results page, Standard queue | $0.0012 | 100 (20 × 5) | 100 × $0.0012 | $0.12 | P5:216 to P5:221, P5:242, P5:244 |
| E4 LLM Mentions | Per task plus per row, Live | $0.20 ($0.10 + 100 rows × $0.001) | 16 (8 × 2) | 16 × $0.20 | $3.20 | P2:215 to P2:220, P2:231 to P2:233 |
| **Total** | | | **316** | $0.12 + $0.12 + $0.12 + $3.20 | **$3.56** | |

There are no automatic retries, so 316 is a hard limit on calls. [FETCH] Turnaround: up to 45 minutes for the LLM Scraper Standard queue (P4:218); about 5 minutes on average with a 45-minute target for AI Mode, where extended processing may occur (P5:219, P5:230); up to 2 seconds on average for LLM Mentions (P2:218). [INFER] E1, E2 and E3 run in sequence, because rule 5 below requires each block to finish and reconcile before the next starts; the pilot's three queued calls are submitted together. That is four waits of up to 45 minutes each, so up to about three hours in normal conditions, and E4 adds seconds. If the provider's queue runs long, the 3-hour limit per task in rule 7 makes the outer bound about 12 hours (4 × 3 hours). The account's current balance is no data until the free balance check.

## Provider facts not on the saved pages

None of these was saved. "Docs recollection" means the author's memory of DataForSEO's API documentation: no page was opened, so those rows say read date: no data, memory. "MCP schema" means the DataForSEO tool definition in this Claude configuration, read on 2026-11-08. All are [INFER], verdict `unverified`, and each one the run depends on is checked against DataForSEO's own responses at run time as shown. If a check fails, the run stops and this plan is revised, unless the row gives a fallback.

| ID | Fact | Source | Run-time check |
| --- | --- | --- | --- |
| F1 | The API base is `https://api.dataforseo.com/v3`, with HTTP Basic login | Docs recollection; read date: no data, memory | The balance check succeeds |
| F2 | The full E1 to E3 submit, ready and collect paths. The saved pages show only `/ai_optimization/*/llm_scraper/*` and `/serp/google/ai_mode/*` (P4:216, P5:217). Each submission returns a task id | Docs recollection; read date: no data, memory | Each pilot call is accepted and its result returned |
| F3 | The E4 path. The saved page shows only `/ai_optimization/llm_mentions/*` (P2:216) | Docs recollection; read date: no data, memory. The operation is the MCP schema's `ai_opt_llm_ment_search`, read 2026-11-08 | The E4 pilot call returns rows |
| F4 | `keyword`, `location_name`, `language_code` and `force_web_search` are the ChatGPT scraper's fields; the MCP list has no Gemini scraper tool and no AI Mode tool | MCP schema `ai_optimization_chat_gpt_scraper` and the tool list, read 2026-11-08 | The pilot response echoes United States and English |
| F5 | E2 and E3 accept the same `keyword`, `location_name` and `language_code` fields. P5:207 says only that AI Mode takes a keyword, location and language | Docs recollection; read date: no data, memory | The pilot response echoes United States and English |
| F6 | `priority: 1` selects the Standard queue | Docs recollection; read date: no data, memory | The pilot's observed cost is $0.0012, not $0.0024 |
| F7 | E4 fields `target`, `domain`, `search_filter`, `search_scope`, `platform` (`chat_gpt` or `google`), `location_name`, `language_code`, `limit` (default 10, maximum 1000) and `order_by`, with `ai_search_volume` as a sort value | MCP schema `ai_opt_llm_ment_search`, read 2026-11-08 | The pilot response echoes United States and English, returns no more than 100 rows, and has them in descending `ai_search_volume`. If that value is missing or the rows are out of order, the run stops, because the set would not be the top 100 records. Whether subdomains are matched is read as set out above. The row count, order and echo checks run on all 16 E4 responses, on both `chat_gpt` and `google` |
| F8 | `GET /appendix/user_data` shows the balance at no charge; `tasks_ready` and the single result collection add no charge beyond the saved rate; responses report a `cost` value and success codes 20000 and 20100 | Docs recollection; read date: no data, memory | The pilot's balance and `cost` reconciliation below. A response with no `cost` value stops the run |
| F9 | E1 to E3 accept an optional `tag` field and echo it in the result. It is not in the ChatGPT scraper's MCP schema | Docs recollection; read date: no data, memory | The pilot response echoes each tag. If a call succeeds but the tag is not echoed, the run continues on the script's own labels. If a call is refused because of the field, the run stops under rule 6, and removing the field needs a plan revision |
| F10 | `ai_opt_llm_ment_agg_metrics` has no user-facing row limit: its one list limit, `internal_list_limit`, is described as "Not exposed to end-users." | MCP schema `ai_opt_llm_ment_agg_metrics`, read 2026-11-08 | None: the operation is not called, and this fact only explains why |
| F11 | Each E4 row holds the text of the question asked. The MCP schema describes `ai_opt_llm_ment_search` as "aggregated LLM mentions metrics grouped by the most frequently mentioned pages", which may mean rows carry pages, not questions. [FETCH] P2:225 says the database records include questions, but that describes the database, not this operation's rows. The field's name is no data | MCP schema `ai_opt_llm_ment_search`, read 2026-11-08; P2:225 | Every row of every E4 response has non-empty question text. If any row lacks it, the run stops at once. In the pilot that happens before the other 15 E4 calls, so at most $0.2036 has been spent |

[FETCH] The saved pages name no minimum commitment or subscription: searching P2, P3, P4 and P5 for "commitment", "minimum", "subscription", "top-up" and "top up" finds no match. Whether the account can use each endpoint is no data until the pilot.

## Stopping rules, in order

1. **Approval first.** No paid call before the member's recorded rung 3 approval of the exact reviewed revision. The run gets its own Assignment; nothing is paid under this one. An approval past its expiry authorizes nothing.
2. **No other use of the account.** The member confirms that no other session, script or tool is using the DataForSEO account while the run is under way. The host starts no other DataForSEO work during it.
3. **Free balance check before any paid call.** Read the balance twice, at least 60 seconds apart. Stop if a reading has a `cost` above zero, if the two readings differ, or if the balance is below $3.56.
4. **Small pilot, 4 of the 316 calls, at most $0.2036** (3 × $0.0012 + $0.20): q19 repeat 1 on E1, E2 and E3, and stevens.edu on `chat_gpt` for E4. The observed cost per call must not exceed the approved rate: $0.0012 for E1 to E3, counting the submit and the collection together, and $0.10 + rows × $0.001 for E4. The result must echo United States and English. The E4 rows must meet F7's and F11's checks, and the subdomain result is recorded.
5. **Blocks in sequence, with balance reconciliation.** The blocks run one at a time: E1, then E2, then E3, then E4. A block starts only after the previous block's tasks are collected or timed out and its reconciliation passes. After the pilot and after each block, the balance must have fallen by exactly the sum of the reported `cost` values, to the precision the balance is shown in. At the end, the total fall must equal the ledger total and be no more than $3.56.
6. **Stop at once** on any of these: an HTTP error; a status other than the provider's success or task-created codes; a cost above the approved rate; a balance mismatch; a running total that would pass $3.56; any E4 response, on either platform, that fails F7's or F11's checks; any demand for a subscription, commitment or top-up.
7. **No retries, no changes.** A failed or unfinished task is not sent again, and no field, mode, query or school is added, without a new member decision. Each task is collected once. A task not ready 3 hours after submission is recorded as no data.
8. **After a stop.** Tasks already accepted may still finish and be charged, inside the maximum. Everything saved so far is kept, and everything missing is no data.

## Login, results and what cannot be undone

- **Login.** Read at run time from the DataForSEO entry in the member's Claude configuration and held in the script's memory only. It is never displayed, logged or written to the vault. Before the manifest is written, the script confirms that the login appears in no saved file.
- **Results.** Saved under `deliverables/ai-visibility-run/<UTC run id>/`: every response exactly as received in `raw/`, named by the script's own label (for E4, by school and platform); `ledger.csv` with each call's endpoint, label, task id, reported cost and running total; the balance readings in `run-log.md`; and `manifest.sha256`, listing the SHA-256 of every other file in the folder.
- **Cannot be undone.** Money spent on accepted calls: [FETCH] the saved pages describe a refund only for the LLM Responses advance payment (P3:233), which this plan does not use. The query text goes to DataForSEO and through it to the AI platforms; the queries contain no personal data. The answers show one day, so they cannot be re-observed later.

## Exact approval words

The member gives these words, with the host filling in the 64-character SHA-256 of the exact reviewed revision and the expiry:

> I approve this action: Claude Code applies the DataForSEO AI visibility run in ai-visibility-plan.md at SHA-256 `<hash of the reviewed revision>`: at most 316 paid calls and at most $3.56 in total, using the DataForSEO login in my Claude configuration. This approval expires at `<ISO time with timezone>`.

Any change to this file changes the hash and needs new words. The expiry is at most 7 days after the member's words, because prices were read on 2026-11-08 and may change. The approval is recorded with `team-record.py approve-external`, with `--action` reading "Claude Code applies the DataForSEO AI visibility run in ai-visibility-plan.md at SHA-256 <hash>", because the record tool recognises those words as the host making the change, with `--expires` set to that time, and the run with `team-record.py executed --executor host`, because Claude Code, not the member, makes the calls. The approval covers this one run and grants nothing else.

## Limits

- Ten of the 20 queries name Stevens (q02, q03, q04, q09, q13, q16, q17, q18, q19 and q20). [INFER] Those wordings make an answer more likely to name Stevens, so "named in N of 5" is not used on them to compare Stevens with the peers. Peers are compared on the 10 queries that do not name Stevens: q01, q05, q06, q07, q08, q10, q11, q12, q14 and q15. Four of those 10 name a region: q01 and q10 New Jersey, q05 and q11 New York. [INFER] Those wordings favour schools in that region, Stevens and NJIT among them, so results are reported separately for those four and for the other six (q06, q07, q08, q12, q14 and q15).
- `force_web_search` is left unset, so an answer may use no web search and cite nothing. When a response shows no web search or no source list, its citations are recorded as no data, not as citing no one.
- [INFER] One day, one location and one language. The results are a sample of what these platforms returned to DataForSEO's collection, not a measure of how many real people see Stevens.
- Which model version or signed-in state ChatGPT and Gemini used is no data.
- [FETCH] LLM Mentions draws on DataForSEO's own database of prompts and answers (P2:225), with a 60-day update cycle (P2:229). [INFER] E4 shows each school's top 100 records by AI search volume. It is not a count of AI answers and does not compare totals between schools.
- The findings belong to the AI search visibility task, which reads these results. This plan reports no observation.
