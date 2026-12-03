# AI visibility observation plan

Prepared 2026-11-08 under Assignment `2026-11-08t020000z-stevens-ai-search-seo-04`. Queries and peer schools: [[Projects/Active/Stevens online presence audit/sources/2026-11-08 approved AI search queries and peers|approved AI search queries and peers]].

## In short

- **What it checks.** The 20 approved questions are asked five times each on ChatGPT, Gemini and Google AI Mode. Each saved answer can then be read for whether it names Stevens and the 7 peer schools, and which websites it cites. A separate lookup compares how often stevens.edu and the 7 peers' websites appear in DataForSEO's database of ChatGPT and Google AI Overviews answers.
- **Maximum cost: $3.56**, across 316 paid calls. $0.36 is the 300 live questions; $3.20 is the database comparison of eight schools.
- **How long.** About two hours at most in normal conditions, nearly all of it waiting in the provider's cheapest queue.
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
| ChatGPT and Google AI Overviews, database of past answers, by school website | Yes, E4 | LLM Mentions | [FETCH] P2:225. This is a database lookup, not a live answer: the database holds past prompts and answers, and its full update cycle is 60 days (P2:229) |
| Google AI Overviews, asked each query directly | **No: no data** | Not priced | [RAW] The member's fetch approval was cut off at its last URL, which is not counted as approved (task note), and no saved page prices this route |
| Perplexity and Claude | **No: no data** | LLM Responses only | [FETCH] P3:206 lists them, but the price includes the amount charged by the LLM (P3:235), and that amount is not on the saved pages |
| ChatGPT and Gemini through LLM Responses | No | Not used | [FETCH] Same open-ended charge (P3:235). P4:235 says the Scraper is the better fit for what users see |

## Requests

Every call goes straight to DataForSEO's REST API from one small local script. The DataForSEO MCP tools are not used for the run. The ChatGPT scraper tool has no queue setting, so it cannot be held to the Standard price, and no Gemini scraper or AI Mode tool is listed (F4). E2 and E3 therefore have no MCP route at all, and using one route keeps the cost ledger whole.

Each query goes in `keyword` exactly as approved. Each POST carries one task. Paths and fields beyond the saved prefixes are provider facts F1 to F8 below.

| ID | Platform | Mode | Submit | Collect |
| --- | --- | --- | --- | --- |
| E1 | ChatGPT | Standard queue | `POST https://api.dataforseo.com/v3/ai_optimization/chat_gpt/llm_scraper/task_post` | `GET …/chat_gpt/llm_scraper/tasks_ready`, then one `GET …/chat_gpt/llm_scraper/task_get/advanced/{id}` |
| E2 | Gemini | Standard queue | `POST https://api.dataforseo.com/v3/ai_optimization/gemini/llm_scraper/task_post` | `GET …/gemini/llm_scraper/tasks_ready`, then one `GET …/gemini/llm_scraper/task_get/advanced/{id}` |
| E3 | Google AI Mode | Standard queue | `POST https://api.dataforseo.com/v3/serp/google/ai_mode/task_post` | `GET …/serp/google/ai_mode/tasks_ready`, then one `GET …/serp/google/ai_mode/task_get/advanced/{id}` |
| E4 | Database lookup | Live, the only mode offered (P2:217, P2:227) | `POST https://api.dataforseo.com/v3/ai_optimization/llm_mentions/search/live` | Returned in the same response |

E1, E2 and E3 body, with `tag` naming the endpoint, query and repeat:

```json
[{"keyword": "<query text>", "location_name": "United States", "language_code": "en", "priority": 1, "tag": "e1-q01-r1"}]
```

E4 body, one per school website and platform (`chat_gpt` or `google`):

```json
[{"target": [{"domain": "stevens.edu", "search_filter": "include", "search_scope": ["any"]}], "platform": "chat_gpt", "location_name": "United States", "language_code": "en", "limit": 100, "order_by": ["ai_search_volume,desc"]}]
```

Fields deliberately not sent:

- **`calculate_rectangles`** on E3: it adds one base price, making the total twice the base price ([FETCH] P5:235 to P5:238).
- **`force_web_search`** on E1: the saved pages list no price effect for it, so its price effect is no data. Left at the default, the call stays inside the saved rate, and [INFER] the default is closer to what an ordinary user gets.
- **Live or Priority options** on E1 to E3: they cost $0.004 and $0.0024 ([FETCH] P4:224, P4:228, P5:225, P5:229), and the run is not time-critical.

**Repeats: five per query per platform.** AI answers can change from one ask to the next, and five asks let the audit say "named in 3 of 5 answers" for only cents more. [INFER] Whether the provider serves a stored answer to a repeat is no data; byte-identical repeats count as one observation.

### Per query

Each row is 15 paid calls: 5 on each of E1, E2 and E3. All use location United States and language English.

| # | Query (`keyword`, exact) | Audience in the approved list | ChatGPT E1 | Gemini E2 | Google AI Mode E3 |
| --- | --- | --- | --- | --- | --- |
| q01 | best engineering schools in New Jersey | Prospective students and parents | 5 | 5 | 5 |
| q02 | is Stevens Institute of Technology a good school | Prospective students and parents | 5 | 5 | 5 |
| q03 | Stevens Institute of Technology tuition and financial aid | Prospective students and parents | 5 | 5 | 5 |
| q04 | Stevens Institute of Technology acceptance rate | Prospective students and parents | 5 | 5 | 5 |
| q05 | best universities near New York City for computer science | Prospective students and parents | 5 | 5 | 5 |
| q06 | best US universities for international students in engineering | Prospective students and parents | 5 | 5 | 5 |
| q07 | best colleges for financial engineering | Prospective students and parents | 5 | 5 | 5 |
| q08 | accredited online master's in data science | Prospective students and parents | 5 | 5 | 5 |
| q09 | Stevens vs NJIT | Prospective students and parents | 5 | 5 | 5 |
| q10 | universities in New Jersey to partner with on AI research | Employers and industry partners | 5 | 5 | 5 |
| q11 | where to recruit engineering graduates in the New York area | Employers and industry partners | 5 | 5 | 5 |
| q12 | university AI training programs for companies | Employers and industry partners | 5 | 5 | 5 |
| q13 | Stevens Institute of Technology research strengths | Research funders and academic peers | 5 | 5 | 5 |
| q14 | leading universities in systems engineering research | Research funders and academic peers | 5 | 5 | 5 |
| q15 | universities researching coastal resilience and flooding | Research funders and academic peers | 5 | 5 | 5 |
| q16 | Stevens Institute for Artificial Intelligence | Research funders and academic peers | 5 | 5 | 5 |
| q17 | working at Stevens Institute of Technology | Faculty and staff | 5 | 5 | 5 |
| q18 | Stevens Institute of Technology faculty jobs | Faculty and staff | 5 | 5 | 5 |
| q19 | what is Stevens Institute of Technology known for | Brand | 5 | 5 | 5 |
| q20 | Stevens Institute of Technology rankings | Brand | 5 | 5 | 5 |
| | **Total calls** | | **100** | **100** | **100** |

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

## Cost

All prices are [FETCH] from the saved pages. The pilot's calls are part of these counts, not extra.

| ID | Billing | Per-call maximum | Calls | Arithmetic | Endpoint maximum | Locator |
| --- | --- | --- | --- | --- | --- | --- |
| E1 ChatGPT | Per result, Standard queue | $0.0012 | 100 (20 × 5) | 100 × $0.0012 | $0.12 | P4:215 to P4:220, P4:237 to P4:239 |
| E2 Gemini | Per result, Standard queue | $0.0012 | 100 (20 × 5) | 100 × $0.0012 | $0.12 | P4:215 to P4:220, P4:237 to P4:239 |
| E3 Google AI Mode | Per task, one results page, Standard queue | $0.0012 | 100 (20 × 5) | 100 × $0.0012 | $0.12 | P5:216 to P5:221, P5:242, P5:244 |
| E4 LLM Mentions | Per task plus per row, Live | $0.20 ($0.10 + 100 rows × $0.001) | 16 (8 × 2) | 16 × $0.20 | $3.20 | P2:215 to P2:220, P2:231 to P2:233 |
| **Total** | | | **316** | $0.12 + $0.12 + $0.12 + $3.20 | **$3.56** | |

There are no automatic retries, so 316 is a hard limit on calls. [FETCH] Turnaround: up to 45 minutes for the LLM Scraper Standard queue (P4:218); about 5 minutes on average with a 45-minute target for AI Mode, where extended processing may occur (P5:219, P5:230); up to 2 seconds on average for LLM Mentions (P2:218). [INFER] The pilot and main batch are each up to about 45 minutes of queue time, hence about two hours in all. The account's current balance is no data until the free balance check.

## Provider facts not on the saved pages

None of these was saved. "Docs recollection" means the author's memory of DataForSEO's API documentation, written down on 2026-11-08 with no page opened. "MCP schema" means the DataForSEO tool definition in this Claude configuration, read on 2026-11-08. All are [INFER], verdict `unverified`, and each is checked against DataForSEO's own responses at run time as shown. If a check fails, the run stops and this plan is revised.

| ID | Fact | Source | Run-time check |
| --- | --- | --- | --- |
| F1 | The API base is `https://api.dataforseo.com/v3`, with HTTP Basic login | Docs recollection | The balance check succeeds |
| F2 | The full E1 to E3 submit, ready and collect paths. The saved pages show only `/ai_optimization/*/llm_scraper/*` and `/serp/google/ai_mode/*` (P4:216, P5:217) | Docs recollection | Each pilot call is accepted and its result returned |
| F3 | The E4 path. The saved page shows only `/ai_optimization/llm_mentions/*` (P2:216) | Docs recollection; the operation is the MCP schema's `ai_opt_llm_ment_search` | The E4 pilot call returns rows |
| F4 | `keyword`, `location_name`, `language_code` and `force_web_search` are the ChatGPT scraper's fields; the MCP list has no Gemini scraper tool and no AI Mode tool | MCP schema `ai_optimization_chat_gpt_scraper` and the tool list | The pilot response echoes United States and English |
| F5 | E2 and E3 accept the same `keyword`, `location_name` and `language_code` fields. P5:207 says only that AI Mode takes a keyword, location and language | Docs recollection | The pilot response echoes United States and English |
| F6 | `priority: 1` selects the Standard queue | Docs recollection | The pilot's observed cost is $0.0012, not $0.0024 |
| F7 | E4 fields `target`, `domain`, `search_filter`, `search_scope`, `platform` (`chat_gpt` or `google`), `limit` (default 10, maximum 1000) and `order_by` | MCP schema `ai_opt_llm_ment_search` | The pilot returns no more than 100 rows. Whether subdomains are matched is no data until it is read in the pilot response |
| F8 | `GET /appendix/user_data` shows the balance at no charge; `tasks_ready` and the single result collection add no charge beyond the saved rate; responses report a `cost` value and success codes 20000 and 20100 | Docs recollection | The pilot's balance and `cost` reconciliation below. A response with no `cost` value stops the run |

The saved pages name no minimum commitment or subscription; whether the account can use each endpoint is no data until the pilot.

## Stopping rules, in order

1. **Approval first.** No paid call before the member's recorded rung 3 approval of the exact reviewed revision. The run gets its own Assignment; nothing is paid under this one.
2. **No other use of the account.** The member confirms that no other session, script or tool is using the DataForSEO account while the run is under way. The host starts no other DataForSEO work during it.
3. **Free balance check before any paid call.** Read the balance twice, at least 60 seconds apart. Stop if a reading has a `cost` above zero, if the two readings differ, or if the balance is below $3.56.
4. **Small pilot, 4 of the 316 calls, at most $0.2036** (3 × $0.0012 + $0.20): q19 repeat 1 on E1, E2 and E3, and stevens.edu on `chat_gpt` for E4. The observed cost per call must not exceed the approved rate: $0.0012 for E1 to E3, counting the submit and the collection together, and $0.10 + rows × $0.001 for E4. The result must echo United States and English.
5. **Balance reconciliation.** After the pilot and after each of the blocks E1, E2, E3 and E4, the balance must have fallen by exactly the sum of the reported `cost` values, to the precision the balance is shown in. At the end, the total fall must equal the ledger total and be no more than $3.56.
6. **Stop at once** on any of these: an HTTP error; a status other than the provider's success or task-created codes; a cost above the approved rate; a balance mismatch; a running total that would pass $3.56; any demand for a subscription, commitment or top-up.
7. **No retries, no changes.** A failed or unfinished task is not sent again, and no field, mode, query or school is added, without a new member decision. Each task is collected once. A task not ready 3 hours after submission is recorded as no data.
8. **After a stop.** Tasks already accepted may still finish and be charged, inside the maximum. Everything saved so far is kept, and everything missing is no data.

## Login, results and what cannot be undone

- **Login.** Read at run time from the DataForSEO entry in the member's Claude configuration and held in the script's memory only. It is never displayed, logged or written to the vault. Before the manifest is written, the script confirms that the login appears in no saved file.
- **Results.** Saved under `deliverables/ai-visibility-run/<UTC run id>/`: every response exactly as received in `raw/`, named by its tag (for E4, by school and platform); `ledger.csv` with each call's endpoint, tag, task id, reported cost and running total; the balance readings in `run-log.md`; and `manifest.sha256`, listing the SHA-256 of every other file in the folder.
- **Cannot be undone.** Money spent on accepted calls: the saved pages describe a refund only for the LLM Responses advance payment (P3:233), which this plan does not use. The query text goes to DataForSEO and through it to the AI platforms; the queries contain no personal data. The answers show one day, so they cannot be re-observed later.

## Exact approval words

The member gives these words, with the host filling in the 64-character SHA-256 of the exact reviewed revision:

> I approve the DataForSEO AI visibility run in ai-visibility-plan.md at SHA-256 `<hash of the reviewed revision>`: at most 316 paid calls and at most $3.56 in total, using the DataForSEO login in my Claude configuration.

Any change to this file changes the hash and needs new words. The approval and the run are recorded with `team-record.py approve-external` and `executed`. The approval covers this one run and grants nothing else.

## Limits

- [INFER] One day, one location and one language. The results are a sample of what these platforms returned to DataForSEO's collection, not a measure of how many real people see Stevens.
- Which model version or signed-in state ChatGPT and Gemini used is no data.
- [FETCH] LLM Mentions draws on DataForSEO's own database of prompts and answers (P2:225), with a 60-day update cycle (P2:229). [INFER] It can be used for comparing schools, not as a count of all AI answers.
- The findings belong to the AI search visibility task, which reads these results. This plan reports no observation.
