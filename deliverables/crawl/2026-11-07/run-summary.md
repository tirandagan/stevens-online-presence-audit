# Crawl run summary, 2026-11-07

Plan: [[Projects/Active/Stevens online presence audit/deliverables/crawl-plan|crawl-plan]] (SHA-256 62a4ed077197769f44deb637f5512dcd0d0ca7da7affc500ea2a6ac5b24e16c0)
Approval: [[AI Team/Approvals/queue/2026-11-07-stevens-dataforseo-crawl|2026-11-07-stevens-dataforseo-crawl]]
Files: `manifest.json` lists every saved response with its SHA-256, endpoint, time, HTTP status and reported cost. `run-log.txt` is the script's log. `run-summary.json` and the `run-summary-*-attempt.json` files are the script's own summaries. The separately approved supplement is in `www-supplement/` with its own [[Projects/Active/Stevens online presence audit/deliverables/crawl/2026-11-07/www-supplement/run-summary|run summary]].

## Outcome

All four crawl tasks finished, and their free results were downloaded. The run ended at 2026-11-08T00:41:01Z with no open stop.

| Task | DataForSEO task id | Page cap | Pages crawled | Stop reason | Reported cost |
| --- | --- | --- | --- | --- | --- |
| Pilot, www | `11071334-2176-0216-0000-c44e3235cbb6` | 10 | 10 | limit_exceeded | $0.006 |
| www.stevens.edu | `11071345-2176-0216-0000-ea32135ab6c8` | 6,000 | 6,000 | limit_exceeded: cap reached, pages beyond it no data | $3.60 |
| undergradadmissions.stevens.edu | `11071751-2176-0216-0000-fddeb64c64d2` | 100 | 2 | empty_queue | $0.06 |
| online.stevens.edu | `11071752-2176-0216-0000-4c467c92d231` | 300 | 122 | empty_queue | $0.18 |

| Money | Value |
| --- | --- |
| Starting balance | $41.498546 (2026-11-07T13:34:08Z) |
| Member's own dashboard use, left out by member decision | $0.024 |
| Reported cost of the four crawl tasks | $3.846 |
| Balance drop attributable to this run | $3.6804 |
| Difference | $0.1656 less than reported. [INFER] It matches $0.0006 × the 276 pages not crawled under the admissions (98) and online (178) caps, so DataForSEO appears to refund unused page caps |
| Spending cap | $5.00, not exceeded |

Free downloads per task: summary, page records, duplicate titles and descriptions, redirect chains, non-indexable pages, broken links, and task-based content parsing for every HTML page answering 200: 10 pilot, 5,763 www, 1 admissions, 120 online.

## Sequence, stops and member decisions

1. 13:34:08Z. Balance check passed. Pilot posted. The first status call returned 40602 "Task In Queue", and the script, which had no case for a queued task, applied the general stop (script defect).
2. Member, in chat: "Resume the crawl from the existing pilot task under my approval." The script was changed to wait on queued tasks and to resume the posted pilot without posting another.
3. 13:39:58Z. Balance reconciliation stopped the run: the drop was $0.030 against $0.006 reported.
4. Member, in chat: "the 0.024 was domain analytics i ran in the dataforseo dashboard while you were getting started. ignore it". With that charge left out, the pilot's observed rate was $0.0006 per page.
5. The pilot's user agent check stayed unmet: no response reported a user agent. Member answer: "Waive it, continue (Recommended)".
6. 13:45:40Z to 17:57:31Z. The three main crawls ran one at a time; each passed its cap projection and balance reconciliation.
7. 17:57:41Z. Downloads stopped because DataForSEO limits balance checks to 6 a minute (status 40202). Member answer: "Resume free downloads (Recommended)". Balance checks were spaced 11 seconds apart from then on.
8. 20:56:16Z. The host stopped the download job so the separately approved supplement could run alone, as its plan requires, and reran it afterwards.
9. 2026-11-08T00:24:29Z. The rerun's first balance check stopped because its baseline did not yet leave out the supplement's separately approved $0.29265. The baseline was corrected and the rerun completed at 00:41:01Z without a stop.

Each stop above is recorded in `run-log.txt`. No paid call was made after any stop without the member's decision.
