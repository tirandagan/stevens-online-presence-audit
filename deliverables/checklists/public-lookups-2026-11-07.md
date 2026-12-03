# Checklist public lookups: Stevens

Task: [[Projects/Active/Stevens online presence audit/_tasks/checklist-public-lookups|Checklist public lookups]]
Assignment: [[AI Team/Sessions/assignments/2026-11-08t023105z-stevens-checklist-lookups-strategy-01|2026-11-08t023105z-stevens-checklist-lookups-strategy-01]]
Follows: [[Projects/Active/Stevens online presence audit/deliverables/checklists/b2b-lead-gen-top-25|B2B Lead Gen top 25]] and [[Projects/Active/Stevens online presence audit/deliverables/checklists/publisher-top-25|Publisher top 25]], accepted on 2026-11-07. Those two reports show the runs as they stood when you accepted them; this page records what changed after.

## What was looked up

On your approval of 2026-11-07, three free public lookups were run on 2026-11-08 from 02:32 to 02:33 UTC (21:32 to 21:33 on 2026-11-07 local time). Nothing was submitted and no account or paid tool was used. Raw outputs, each with its exact command and time, are in `deliverables/fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/`.

1. **The security header on the home page.** One request for the headers of https://www.stevens.edu/ (`deliverables/fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/001-www-headers.txt`). On your second approval, one more request for the headers of the news article https://www.stevens.edu/news/stevens-research-enterprise-sets-new-records (`deliverables/fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/009-article-headers.txt`, 02:46 UTC).
2. **Whether stevens.edu without www forwards.** Requests to http://stevens.edu/ and https://stevens.edu/, following each forward (`deliverables/fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/002-bare-http.txt`, `deliverables/fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/003-bare-https.txt`).
3. **The email security records.** Public DNS records for stevens.edu: SPF, DMARC and DKIM for nine common selector names, plus two reads beyond the list written in the task: the mail server record (`deliverables/fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/006-dns-mx.txt`) and spf.stevens.edu, the record Stevens' SPF points to (`deliverables/fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/008-dns-spf-include.txt`). You ratified those two reads on 2026-11-07, after they were run, as part of "the email DNS records" you approved: "Decision 1: Option A, I ratify the MX and spf.stevens.edu lookups as part of the email DNS records I approved." The DKIM file keeps each query's status line and answers, not dig's full printout, and records one time for all nine queries (`deliverables/fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/004-dns-spf.txt` to `deliverables/fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/008-dns-spf-include.txt`).

## What they found, in plain words

- **The security header (HSTS) is on.** The home page and the news article checked both tell browsers to use only the secure https version for 180 days. It does not yet cover subdomains. [FETCH]
- **Other security headers are partly there.** Present: protection against file-type tricks, a sensible referrer setting, and a basic anti-framing setting. Missing: a Content Security Policy and a Permissions Policy. The site also announces the software it runs on ("Next.js"), which is better hidden. [FETCH]
- **stevens.edu without www does forward to www, but not cleanly.** It uses a temporary forward (302) instead of a permanent one (301), and from http it takes two steps instead of one. Search engines usually cope with this [INFER], but a single permanent forward is what the checklist asks for. [FETCH]
- **The email records are in place for stevens.edu.** SPF lists the services allowed to send Stevens email and rejects all others. DMARC is set to "quarantine", which under the DMARC standard sends failing mail to spam [INFER], and to report to Stevens. DKIM signing keys exist under the selector names google, selector1 (pointing to a Microsoft 365 name [INFER]), s1 and s2 (pointing through technolutions.net to SendGrid; Technolutions makes the Slate admissions system [INFER]) and mail. [FETCH]
- **Still not known:** whether real Stevens emails and newsletters actually pass these checks, which address the newsletters are sent from, and the spam rate. That needs a delivered email and Stevens' own tools. [no data]

## Changed checklist items

| Run | Item | Before | After | Why |
|---|---|---|---|---|
| B2B Lead Gen | [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/consolidate-to-one-canonical-host-https-www-or-non-www-with-301-redirect|TS-01]] One main web address | In progress / Can be improved | In progress / Can be improved | Same rating; the open question about stevens.edu without www is now answered: it forwards with a temporary 302, in two steps from http |
| B2B Lead Gen | [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/set-the-baseline-security-headers-hsts-content-security-policy-with-fram|TL-01]] Security headers | To do / Not checked | In progress / Can be improved | HSTS, nosniff and referrer policy present; Content Security Policy and Permissions Policy missing; Next.js announced |
| B2B Lead Gen | [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/authenticate-the-email-domain-with-spf-dkim-and-dmarc-start-at-p-none-an|TL-05]] Email authentication | To do / Not checked | To do / Not checked | Still no data: the pass test needs a delivered email and the spam rate; the DNS setup is noted as context |
| Publisher | [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/consolidate-to-one-canonical-host-https-www-or-non-www-with-301-redirect|TS-01]] One main web address | To do / Not checked | In progress / Can be improved | stevens.edu forwards to www, but with a temporary 302 and two steps from http |
| Publisher | [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/serve-every-page-over-https-with-a-valid-certificate-redirect-http-to-ht-2|TL-01]] HSTS header | To do / Not checked | Done / Good | The home page, a news article and the stevens.edu forward all send HSTS for 180 days; there is no checkout page, because Subscriptions & Paywall is Not relevant in this run [INFER] |
| Publisher | [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/set-the-baseline-security-headers-hsts-content-security-policy-with-fram|TL-02]] Security headers against a plan | To do / Not checked | To do / Not checked | Still no data: this item checks against Stevens' written header plan, which is not available; the observed headers are noted |
| Publisher | [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/authenticate-your-sending-domain-spf-dkim-and-dmarc-aligned-with-the-fro|NL-01]] Newsletter email authentication | To do / Not checked | To do / Not checked | Still no data: needs a delivered newsletter and its sending domain; the stevens.edu DNS setup is noted |

B2B TS-01 (row 4), Publisher TL-01 (row 3), Publisher TS-01 (row 4) and Publisher NL-01 (row 20) were in their top 25s; B2B TL-01, B2B TL-05 and Publisher TL-02 were not.

## Progress now (from the runs, after the last refresh)

- B2B Lead Gen run page: 1 of 287 items done (0%), 56 open Essentials, 30 open legal-risk items.
- B2B Lead Gen dashboard total: 287 items, 1 done, 4 in progress, 0% done, 56 open Essentials, 30 open legal-risk items, top open priority 185.
- Publisher run page: 1 of 304 items done (0%), 38 open Essentials, 26 open legal-risk items.
- Publisher dashboard total: 304 items, 1 done, 6 in progress, 0% done, 38 open Essentials, 26 open legal-risk items, top open priority 185.
