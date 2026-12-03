# AI visibility observation plan: addendum 01

This addendum amends [[Projects/Active/Stevens online presence audit/deliverables/ai-visibility-plan|the accepted plan]] at SHA-256 b1160137badaa484dde7db7a4a22cda3f72a994c106aaf9ab9d8cb89429f94e2. That plan stays as it is. Where the two differ, this addendum applies. Anything not named here is unchanged, including the queries, the school websites, the request settings and the stopping rules.

## In short

- **New maximum: $3.68**, up from $3.56, across the same 316 paid calls. This includes the $0.0048 already spent.
- **Why.** Google AI Mode charged $0.0012 to submit a question and another $0.0012 to collect the answer, so $0.0024 per question. The saved price page shows $0.0012.
- **What continues.** The three questions already answered are kept and not asked again. The other 313 paid calls run under the plan's stopping rules.

## What happened on the first attempt

- [RAW] The run started on 2026-11-09 and stopped itself under stopping rule 6, after 3 paid calls and a ledger total of $0.0048. Locator: `ai-visibility-run/20261109T0040Z/run-log.md`, the line beginning "STOP: e3-q19-r1".
- [RAW] E3 was charged $0.0012 on `task_post` and $0.0012 on `task_get/advanced`. E1 and E2 were each charged $0.0012 on `task_post` and $0 on collection. Locator: `ai-visibility-run/20261109T0040Z/ledger.csv`, submit rows labelled `e1-q19-r1.post`, `e2-q19-r1.post` and `e3-q19-r1.post`, and collection rows labelled `e1-q19-r1`, `e2-q19-r1` and `e3-q19-r1`.
- [FETCH] The saved page gives $0.0012 per task for one results page in the Standard queue (P5:221, P5:242, P5:244). Why the collection was charged is no data. This corrects two provider facts of the plan for E3. F8: collection does add a charge there. F6: the check that `priority: 1` selected the Standard queue is, for E3, that the submission is charged no more than $0.0012 and the response echoes priority 1, not the $0.0012 total. [RAW] Both held on the first attempt (ledger row `e3-q19-r1.post`; `raw/e3-q19-r1.json`, `data.priority`). $0.0024 is also the page's Priority queue price (P5:225), so the two should not be confused.
- [RAW] Each of the three answers was collected and saved, and each echoed United States and English. Locator: `ai-visibility-run/20261109T0040Z/raw/`.

## Amended figures

| Item | Accepted plan | This addendum | Arithmetic |
| --- | --- | --- | --- |
| E3 per-call maximum, submit and collection together | $0.0012 | $0.0024 | $0.0012 + $0.0012, as charged |
| E3 endpoint maximum | $0.12 | $0.24 | 100 × $0.0024 |
| E1, E2 and E3 together, the 300 question runs | $0.36 | $0.48 | $0.12 + $0.12 + $0.24 |
| E4 endpoint maximum | $3.20 | $3.20, unchanged | 16 × $0.20 |
| **Total maximum** | **$3.56** | **$3.68** | $0.48 + $3.20 |
| Paid calls | 316 | 316, unchanged | 3 made, 313 remaining |

Spent so far and still allowed: $0.0048 spent, at most $3.6752 to come (E1 99 × $0.0012 = $0.1188; E2 $0.1188; E3 99 × $0.0024 = $0.2376; E4 $3.20).

## How the run continues

- **Same folder, separate files.** The first attempt's files stay as they are in `ai-visibility-run/20261109T0040Z/`. The continuation adds `run-2.py`, `run-log-2.md`, `ledger-2.csv` and `manifest-2.sha256` there, and its responses go in the same `raw/` folder. `manifest-2.sha256` lists the SHA-256 of every other file in the folder, including the first attempt's.
- **Starting balance.** Rule 3 applies as written, with two changes: the balance must be at least the $3.6752 still allowed, and it must equal $37.496696, which is the $37.501496 read before the first paid call less the $0.0048 reported. If it does not, the run stops. This reconciles the first attempt.
- **The running total starts at $0.0048** and may not pass $3.68. Rule 6 applies with that figure. Rule 5's final check becomes: the balance has fallen from $37.501496 by exactly the ledger total across both attempts, and by no more than $3.68.
- **Pilot.** The E1, E2 and E3 pilot calls are done and are not repeated. The pilot is now the E4 call for stevens.edu on `chat_gpt`, with the checks in rule 4, and then a balance reconciliation. Its maximum is $0.20, so a stop there leaves at most $0.2048 spent across both attempts; that figure replaces the $0.2036 in provider fact F11.
- **Rate check.** Rule 4's approved rate for E3 becomes $0.0024, counting the submit and the collection together, with the submit alone no more than $0.0012. E1 and E2 stay at $0.0012.
- **Time.** Rules 5 and 7 apply unchanged. [RAW] The first attempt's three questions were all collected within about five minutes of being submitted (`ledger.csv`, 00:34:15Z to 00:39:21Z). [INFER] The plan's limit of up to about three hours still stands, because a full block may take longer.

## Approval

The member, in chat on 2026-11-09: "Yes to $3.68. Update the Google AI Mode price in ai-visibility-plan.md, run the quick check, and finish the paid DataForSEO run." The approval is recorded with `team-record.py approve-external` for this addendum at its own SHA-256, with `--action` naming both files and `--expires` at most 7 days after the member's words. The member gave these words before this addendum existed and before its check, as an instruction to run the check and then finish, so the approval is recorded as given in advance and conditional on that check passing. The earlier approval of the plan alone does not cover the amended maximum.
