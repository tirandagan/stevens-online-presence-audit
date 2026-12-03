# AI visibility observation plan: addendum 02

This addendum corrects [[Projects/Active/Stevens online presence audit/deliverables/ai-visibility-plan-addendum-01|addendum 01]] at SHA-256 9c95b115cce909b182ca92e59755d470cafefe76cef34d954235d03fc16c34e7, which amends the accepted plan at SHA-256 b1160137badaa484dde7db7a4a22cda3f72a994c106aaf9ab9d8cb89429f94e2. Both stay as they are. Where they differ from this addendum, this addendum applies. Anything not named here is unchanged, including the $3.68 maximum and the 316 paid calls.

## In short

- **The extra Google AI Mode charge was reported but not taken.** The balance fell by $0.0036 on the first attempt, not the $0.0048 the responses reported.
- **No money moved on the second start.** Its balance check stopped it before any paid call.
- **The approved maximum stays at $3.68.** If the collection charge is never taken, the real maximum is the plan's original $3.56.

## What the balance shows

- [RAW] The balance read $37.501496 before the first paid call. Locator: `ai-visibility-run/20261109T0040Z/run-log.md`, balance readings 1 and 2.
- [RAW] It read $37.497896 at 01:17:40Z and 01:18:46Z on 2026-11-09, and the second start stopped on addendum 01's starting-balance check, after no paid call. Locator: `ai-visibility-run/20261109T0040Z/run-log-2.md`.
- [RAW] The fall is $0.0036, which equals the three `task_post` charges of $0.0012 (`ledger.csv`, rows `e1-q19-r1.post`, `e2-q19-r1.post` and `e3-q19-r1.post`). The responses also reported $0.0012 on the E3 collection (`ledger.csv`, row `e3-q19-r1`), for four reported charges in all.
- [INFER] The balance shows only a total, so which reported charge was not taken is not directly visible. The fall equals the three submissions, so the reading here is that the E3 collection was not charged: DataForSEO's collection response for E3 repeats the task's price in its `cost` field and does not charge it again. Why it does so is no data. One observation supports this, so the block reconciliation below tests it on every E3 collection.

This corrects addendum 01's statements that collection adds a charge and that $0.0024 is what E3 costs per question. [FETCH] The saved page's $0.0012 per task (P5:221) matches the balance.

## What changes in the run

- **Cost counted for E3 collections.** The cost reported on an E3 `task_get/advanced` response stays in the ledger's `reported_cost` column but is not added to the running total or the balance reconciliation. A new `counted_cost` column shows what was counted. Every other response is counted as before, including any cost reported on an E1 or E2 collection.
- **Running total.** It still starts at $0.0048, as addendum 01 says, and may not pass $3.68. It therefore overstates the money spent by $0.0012, the first attempt's E3 collection, which was counted in that attempt's ledger but not charged.
- **Starting balance.** Addendum 01's required $37.496696 becomes $37.497896. If the balance differs, the run stops.
- **Block reconciliation.** Rule 5 applies to counted costs: after the E4 pilot and each block, the balance must have fallen by exactly the sum of the counted costs. If E3 collections are charged after all, the E3 block fails this check and the run stops, with at most $0.1188 charged beyond what was counted.
- **Final check.** The balance must have fallen from $37.501496 by exactly the ledger total less $0.0012, and by no more than $3.68.
- **Rate check.** Unchanged from addendum 01: the E3 submit alone may not pass $0.0012, and the reported submit and collection together may not pass $0.0024.
- **Files.** `run-log-2.md` keeps the stopped start and adds the restart below it. `ledger-2.csv` held only its header and is rewritten. `manifest-2.sha256` is rewritten at the end.

## Approval

The member's words remain those recorded for addendum 01: "Yes to $3.68. Update the Google AI Mode price in ai-visibility-plan.md, run the quick check, and finish the paid DataForSEO run." This addendum does not raise the maximum, add a call or change any query. A separate approval record names this addendum at its own SHA-256, and records that the words were given before this addendum existed.
