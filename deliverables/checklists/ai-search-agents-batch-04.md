# AI Search & Agents checklist batch 04: Stevens

Task: [[Projects/Active/Stevens online presence audit/_tasks/checklist-website-batch-04-ai-search-agents|Checklist website batch 04 AI Search Agents]]
Assignment: [[AI Team/Sessions/assignments/2026-11-08t205155z-stevens-checklist-ai-search-seo-01|2026-11-08t205155z-stevens-checklist-ai-search-seo-01]]
Follows: [[Projects/Active/Stevens online presence audit/deliverables/checklists/performance-cwv-batch-03|Performance & CWV checklist batch 03]], accepted on 2026-11-08. You asked on 2026-11-08 to start this batch from saved evidence only, with the same process as batches 01 to 03. It covers AI Search & Agents in the B2B Lead Gen run (16 items) and the Publisher run (12 items).

## What this batch used

Nothing was fetched. No paid or free call went out. No form was filled or submitted. Every answer reads files already saved in this Project:

- the [[Projects/Active/Stevens online presence audit/deliverables/agent-readiness-review|agent readiness review]], which you accepted on 2026-11-08, and the files it rests on under `deliverables/agent-readiness/`:
  - the 22 PageSpeed Insights responses (Lighthouse 13.6.0) in `raw/psi-key/`;
  - the 22 local Lighthouse 13.4.1 Agentic Browsing runs in `raw/lighthouse/`;
  - the robots.txt files of www, online and admissions in `raw/robots/`;
  - the served HTML and response headers of the campus-visit page and the two offer pages in `raw/markdown/`;
- the llms.txt and robots.txt files fetched on 2026-11-08 by session `2026-11-08t020000z-stevens-ai-search`, under `deliverables/fetch/2026-11-08t020000z-stevens-ai-search-website-0{1,2,3}/`, with their fetch logs. That fetch was approved by you, but you have not yet accepted its fetch log; this batch only reads the saved files;
- two response-header captures of 2026-11-08, the www home page and one news article, under `deliverables/fetch/2026-11-08t023105z-stevens-checklist-lookups-website-01/`;
- the www and online home page source of 2026-11-07, the earlier robots.txt captures, and the 2026-11-07 crawl's online page records.

Every citation below is [RAW] under GL-007, because it is read from a saved file. Conclusions drawn from it are marked [INFER]. The earlier text kept on B2B AI-01 keeps its own [FETCH] and [RAW] labels.

Locator: **Q** is `deliverables/checklists/ai-search-agents-batch-04-data/metrics.json`. `analyze.py` in the same folder computes it from the saved files with no network access. Rerun it from the vault root with `python3 -I -B "Projects/Active/Stevens online presence audit/deliverables/checklists/ai-search-agents-batch-04-data/analyze.py"`. Q lists every file it read, with its SHA-256, under `sources`. The script also writes `screens/09-desktop.webp`, `10-desktop.webp` and `11-desktop.webp`: the full-page screenshots that PageSpeed saved inside the request-form runs, copied out so they can be viewed. "Review row N" means section 4, row N, of the accepted agent readiness review.

Five kinds of evidence are kept apart:

- **robots.txt**: the rules each host publishes. They show what a crawler is asked to do, not what the CDN lets through.
- **Served HTML and headers**: one plain request per page, without JavaScript. Saved for the two home pages, the two offer pages and the campus-visit page, plus headers for the www home page and one news article.
- **Lighthouse lab audits**: one load per page and strategy. PageSpeed ran the accessibility and SEO audits; the local run did Agentic Browsing.
- **Screenshots**: what a form looked like as loaded, before any choice was made.
- **Fetched llms.txt**: the file as served on 2026-11-08, checked against the 2026-11-07 crawl and the offer page.

Limits of the saved evidence:

- Search Console, Bing Webmaster Tools, GA4, the CRM, server, CDN or WAF settings and logs, Stevens' written crawler and snippet policies, AI visibility proposals and discovery-call notes are not available. They are no data.
- No case-study, use-case or news article page was saved as HTML, and no article was run through Lighthouse. Most Publisher items test articles or need those internal sources.

## Which saved URLs stood for each page type

Each mapping is [INFER]:

- **Offer**: https://www.stevens.edu/program/computer-science-masters (URL 5) and https://online.stevens.edu/online-masters-computer-science-mscs/ (URL 7).
- **Inquiry**: the request-information forms https://www.stevens.edu/admission-aid/undergraduate-admissions/request-undergraduate-info (9), https://www.stevens.edu/admission-aid/graduate-admissions/request-graduate-info (10) and https://online.stevens.edu/request-information/ (11), and the lead form on the online MSCS offer page (7), and the admissions campus-visit sign-up page (3). https://www.stevens.edu/admission-aid/request-information (8) links to the forms but has no form field of its own.
- **Demo or booking**: none tested. The online pages offer "Schedule a Call" and "Schedule a Consultation" links (Q `booking_links`), which were not followed; that path is no data.
- **Use case, case study**: none saved.
- **Article**: one news article, https://www.stevens.edu/news/stevens-research-enterprise-sets-new-records, but only its response headers.

## What the saved evidence shows, in plain words

- **AI search crawlers are let in.**
  - No robots.txt rule on www, online or admissions blocks Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, PerplexityBot or Applebot. [RAW] Q `robots_search_blocked`.
  - All 11 tested pages pass Lighthouse's "not blocked from indexing" check on mobile and desktop. [RAW] Q `psi_rollup.is_crawlable_all_pass`.
  - No page saved as HTML limits its search snippet, and no saved header sends an X-Robots-Tag. [RAW] Q `served_html_snippet_directives`, `headers`. The campus-visit page's HTML is a JavaScript shell, so it shows little; the other four pages carry their content.
- **The training-crawler rules differ between hosts.**
  - GPTBot, OpenAI's training crawler, is blocked on undergradadmissions.stevens.edu and allowed on www and online. ClaudeBot, Google-Extended and Applebot-Extended are allowed everywhere. [RAW] Q `robots_training_blocked`.
  - Whether a written Stevens policy calls for that block is no data.
- **www and online sit behind Cloudflare.** The offer pages, the www home page and a news article all answer with Cloudflare headers in front of Vercel. [RAW] Q `headers`. What Cloudflare's bot settings let through is no data.
- **Only online.stevens.edu has an llms.txt.**
  - It passes Lighthouse's llms.txt audit. 25 of its 26 links answered 200 in the 2026-11-07 crawl; the program recommender page was not in the crawl. [RAW] Q `agentic_rollup.llms_txt_pass_urls`, `llms_links_summary`.
  - Its price, credit and admission facts for the online computer science master's match that program's page.
  - It says the program is "ranked No. 1 in New Jersey among online master's in information technology programs (U.S. News)". The program page instead shows "#22 in Best Online Master's in Information Technology Programs (tie) — U.S. News & World Report". Its only New Jersey rank is "No. 2 of 'Best New Jersey Schools'" from Best Value Schools, not U.S. News. [RAW] Q `llms_mscs_facts_on_url7`, `url7_ranking_claims`. [INFER] The two may both be true, but the site does not back the llms.txt wording.
- **The two offer pages read very differently.**
  - The online computer science master's page names five faculty members, specific methods and tools, and real limits such as "A bachelor's degree is required".
  - The www computer science master's page names students but no faculty member, and lists areas of focus without naming specific methods or tools.
  - It also carries a cybersecurity block: the validation of the Bachelor of Science in Cybersecurity, Stevens' institution-wide cyber defense designation and a list of cybersecurity student outcomes. [INFER] The outcomes belong to the bachelor's program, not this master's.

  [RAW] Q `offer_pages.05`, `offer_pages.07`; `raw/markdown/05-accept-markdown.body` for the outcomes list. [INFER] To an AI system choosing what to quote, the online page offers first-hand detail and the www page mostly generic text.
- **The inquiry forms are mostly usable by people and agents.**
  - The three request-information forms have a label on every field and a name on every button and link. [RAW] Q `psi_rollup.name_or_label_failures`.
  - The admissions campus-visit page has three buttons and six links with no accessible name. [RAW] Q `psi.03-mobile.audits`.
  - The undergraduate form has a text box with an ARIA role that does not fit it. [RAW] Q `agentic.09-mobile`; review row 2.
- **Agentic Browsing results.**
  - Seven of the 11 URLs pass every counted audit.
  - Four fail:
    - the www home page on the accessibility tree;
    - the campus-visit page on the accessibility tree and layout shift;
    - the undergraduate request form on the accessibility tree and layout shift;
    - the graduate request form on layout shift.

  [RAW] Q `agentic_rollup`. These are the same results as the accepted review.
- **No "how did you hear about us" question was seen.**
  - Neither www request form shows one as loaded. [RAW] Q `form_screens`.
  - The online request form shows only its first step, but the lead form saved in the online MSCS offer page's HTML lists all its fields, and none asks it. [RAW] Q `url7_form`. [INFER] Without it, a lead who first met Stevens in an AI answer cannot say so.

## How the answers are recorded

Every recorded item was set with `checklist-run.py set`. The checker is the SEO role, `seo`, and the checked date is 2026-11-08.

- **Done** means saved evidence covered every part of the item's "How to check". No item reached Done in this batch.
- **In progress** means part of the check was answered from saved evidence. The rest is no data, and each item's evidence names it.
- **To do** with evidence means the saved files add context but answer no part of the check itself. B2B AI-04 and Publisher AI-02 are such items: they now record that www and online run behind Cloudflare, but the bot settings are what the check asks about.
- **Good** means the saved evidence shows no break of the rule on the pages it covers: B2B AI-06, on the four pages saved as HTML with their content, plus the campus-visit page's shell.
- **Can be improved** means part of the item breaks the rule:
  - B2B AI-08: one llms.txt ranking claim the linked page does not state;
  - B2B AI-09: the www offer page;
  - B2B AI-11: the campus-visit page fails the label and name check;
  - B2B AI-15: the question was not seen on the loaded forms or in the online form's field list.

  No item is Bad: none fails on most of the pages it covers.
- **Not checked** stays on an In progress item when its pass condition depends on a record that is no data, so the answered part cannot show whether the rule is met:
  - B2B AI-03: each training token must be allowed or blocked only where Stevens' written policy says so. Every token is allowed on www and online, and the policy behind the GPTBot block on admissions is no data;
  - B2B AI-12: the Agentic Browsing results are saved, but the item passes only if Stevens has a fix or a written reason for each failed audit, which is no data. The failed audits themselves are listed in AI-12's evidence and in the accepted review;
  - Publisher AI-06: the fetch half is answered, but the access logs are no data.
- **B2B AI-11 is In progress / Can be improved.** Lighthouse Accessibility and Agentic Browsing ran on every inquiry page tested, and the campus-visit page fails. The "Schedule a Call" and "Schedule a Consultation" booking path on the online pages, the nearest thing to a demo page, was not tested.

On B2B AI-01, answered on 2026-11-07, the earlier evidence text is kept word for word. The new evidence follows it, starting "The text above was recorded by the strategy role on 2026-11-07. Added on 2026-11-08 UTC". Its status and evaluation are unchanged. Its checker now reads `seo`. Whether Google has stored the key pages still needs Search Console.

Totals: 11 of the 28 items were recorded, 9 in B2B Lead Gen and 2 in Publisher. 17 were left as they were.

## B2B Lead Gen run: all 16 AI Search & Agents items

Status / evaluation before and after this batch. "Left as it is" means this batch recorded nothing on the item.

| Item | Level | Before | After | Evidence locator | Still no data |
|---|---|---|---|---|---|
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/confirm-key-service-and-location-pages-are-indexed-and-snippet-eligible\|AI-01]] Key pages indexed and snippet-eligible | Essential | To do / Can be improved | To do / Can be improved | earlier crawl evidence kept; Q psi.<run>.is_crawlable, served_html_snippet_directives, headers | Search Console URL Inspection; case-study and use-case pages |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/audit-robots-txt-so-search-type-ai-crawlers-are-allowed-googlebot-bingbo\|AI-02]] robots.txt lets search AI crawlers in | Essential | Done / Good | Done / Good | left as it is | Search Console robots.txt report |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/decide-and-document-a-policy-for-training-only-tokens-gptbot-claudebot-g\|AI-03]] Policy for training crawlers | Growth | To do / Not checked | In progress / Not checked | Q robots_training_blocked, robots.<host>.training_bots; review row 5 | Stevens' written policy; other hosts |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/check-cdn-waf-and-hosting-bot-settings-cloudflare-ai-crawl-control-bot-f\|AI-04]] CDN or firewall bot settings | Essential | To do / Not checked | To do / Not checked | Q headers; review row 6 | Cloudflare bot settings and logs |
| AI-05 Logs show 200 to AI crawlers | Growth | To do / Not checked | To do / Not checked | left as it is | server or CDN logs |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/use-nosnippet-max-snippet-or-data-nosnippet-only-deliberately-knowing-no\|AI-06]] Snippet limits only on purpose | Growth | To do / Not checked | In progress / Good | Q served_html_snippet_directives, headers | site-wide directives crawl; case-study pages; written decision |
| AI-07 Search Console generative AI setting | Growth | To do / Not checked | To do / Not checked | left as it is | Search Console settings |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/treat-llms-txt-as-optional-and-experimental-add-one-only-if-it-is-cheap\|AI-08]] llms.txt optional and accurate | Advanced | To do / Not checked | In progress / Can be improved | Q llms_fetch_status, llms_links_summary, llms_mscs_facts_on_url7, url7_ranking_claims | facts on other program pages; one link |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/write-service-pages-from-first-hand-experience-real-jobs-methods-local-c\|AI-09]] First-hand offer content | Growth | To do / Not checked | In progress / Can be improved | Q offer_pages.05, offer_pages.07; 05-accept-markdown.body | other offer and use-case pages |
| AI-10 No paid AI-only optimisation | Growth | To do / Not checked | To do / Not checked | left as it is | SEO and AI visibility proposals |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/build-booking-quote-and-contact-forms-with-native-elements-real-button-a\|AI-11]] Native, labelled inquiry forms | Growth | To do / Not checked | In progress / Can be improved | Q psi.<run>.audits, psi_rollup.name_or_label_failures, agentic.<run>, booking_links | the Schedule a Call / Consultation booking path; other forms |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/run-lighthouse-s-agentic-browsing-category-once-per-quarter-as-a-diagnos\|AI-12]] Agentic Browsing each quarter | Advanced | To do / Not checked | In progress / Not checked | Q agentic, agentic_rollup; review section 4 | Stevens' fix or reason per failure; quarterly runs |
| AI-13 Bing Webmaster Tools AI Performance | Growth | To do / Not checked | To do / Not checked | left as it is | Bing Webmaster Tools |
| AI-14 GA4 AI Assistants channel | Growth | To do / Not checked | To do / Not checked | left as it is | GA4 |
| [[Projects/Active/Stevens online presence audit/Checklists/b2b-lead-gen-2026-11-07-01/Items/ask-how-did-you-hear-about-us-at-booking-with-an-ai-assistant-chatgpt-ge\|AI-15]] 'How did you hear' with an AI option | Growth | To do / Not checked | In progress / Can be improved | Q form_screens, url7_form; screens/ | test inquiry; later steps of the www forms; discovery notes |
| AI-16 Assistant referrals against accepted leads | Growth | To do / Not checked | To do / Not checked | left as it is | GA4 and CRM |

## Publisher run: all 12 AI Search & Agents items

| Item | Level | Before | After | Evidence locator | Still no data |
|---|---|---|---|---|---|
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/audit-robots-txt-so-search-type-ai-crawlers-are-allowed-googlebot-bingbo\|AI-01]] robots.txt matches the approved bot policy | Essential | To do / Not checked | To do / Not checked | left as it is | approved policy matrix |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/check-cdn-waf-and-hosting-bot-settings-cloudflare-ai-crawl-control-bot-f\|AI-02]] CDN and WAF bot settings match the policy | Essential | To do / Not checked | To do / Not checked | Q headers | Cloudflare settings; policy matrix |
| AI-03 Responses to each crawler logged | Growth | To do / Not checked | To do / Not checked | left as it is | CDN, WAF and origin logs |
| AI-04 Snippet limits only where approved | Growth | To do / Not checked | To do / Not checked | left as it is | a saved article page; editor's approved list |
| AI-05 Search Console generative AI choice recorded | Growth | To do / Not checked | To do / Not checked | left as it is | Search Console settings |
| [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/treat-llms-txt-as-optional-and-experimental-add-one-only-if-it-is-cheap\|AI-06]] llms.txt as an experiment, use recorded | Advanced | To do / Not checked | In progress / Not checked | Q llms_fetch_status, llms_links_summary | access logs |
| AI-07 No unsupported AI visibility promises | Growth | To do / Not checked | To do / Not checked | left as it is | AI visibility proposals |
| AI-08 Agentic Browsing on an article | Advanced | To do / Not checked | To do / Not checked | left as it is | a Lighthouse run on an article |
| AI-09 Bing Webmaster Tools AI reports | Growth | To do / Not checked | To do / Not checked | left as it is | Bing Webmaster Tools |
| AI-10 GA4 AI Assistants channel | Growth | To do / Not checked | To do / Not checked | left as it is | GA4 |
| AI-11 Observed AI referrals kept apart from estimates | Advanced | To do / Not checked | To do / Not checked | left as it is | GA4 report and citation log |
| AI-12 Observed AI citations logged | Advanced | To do / Not checked | To do / Not checked | left as it is | citation log |

## Left as they were: 17 items

This batch answered no part of these, so they keep their earlier state:

- **B2B Lead Gen:**
  - AI-02 stays Done / Good. The 2026-11-08 robots.txt files it would be checked against are byte-identical to the 2026-11-07 captures it cites. [RAW] Q `robots.<host>.captures_identical`.
  - AI-05 needs server or CDN logs; AI-07 needs Search Console; AI-10 needs Stevens' SEO and AI visibility proposals; AI-13 needs Bing Webmaster Tools; AI-14 needs GA4; AI-16 needs GA4 and the CRM.
- **Publisher:**
  - AI-01 needs Stevens' approved bot policy matrix. Its earlier note already records the robots.txt rules.
  - AI-03 needs CDN, WAF and origin logs; AI-05 needs Search Console; AI-07 needs AI visibility proposals; AI-09 needs Bing Webmaster Tools; AI-10 needs GA4; AI-11 and AI-12 need a referral report and a citation log.
  - AI-04 needs a crawl or saved HTML of articles and the editor's approved list. Only one article's headers were saved, and they carry no X-Robots-Tag.
  - AI-08 needs Agentic Browsing on an article, and no article was run.

## Progress now, from the runs after the last refresh

- **B2B Lead Gen run page:** 4 of 287 items done (1%), 56 open Essentials, 30 open legal-risk items.
- **B2B Lead Gen dashboard:**
  - total: 287 items, 4 done, 45 in progress, 1% done, 56 open Essentials, 30 open legal-risk items, top open priority 185;
  - AI Search & Agents: 16 items, 1 done, 7 in progress, 6% done, 2 open Essentials. The one done item is AI-02, answered before this batch.
- **Publisher run page:** 4 of 304 items done (1%), 38 open Essentials, 26 open legal-risk items.
- **Publisher dashboard:**
  - total: 304 items, 4 done, 30 in progress, 1% done, 38 open Essentials, 26 open legal-risk items, top open priority 185;
  - AI Search & Agents: 12 items, 0 done, 1 in progress, 0% done, 2 open Essentials.

Before this batch, the totals were 4 done and 38 in progress for B2B Lead Gen, and 4 done and 29 in progress for Publisher, as reported at the close of batch 03.

## What would answer the rest

- **Stevens' Cloudflare AI Crawl Control settings and a month of its crawler metrics** would answer B2B AI-04 and AI-05 and Publisher AI-02 and AI-03.
- **A one-line written crawler policy from Stevens**, covering search and training crawlers on every host, would finish B2B AI-03 and Publisher AI-01. Stevens could then decide whether the GPTBot block on admissions stays.
- **Search Console, Bing Webmaster Tools and GA4 access** would answer B2B AI-01 (index status), AI-07, AI-13 and AI-14, and Publisher AI-05, AI-09 and AI-10.
- **Lighthouse with Agentic Browsing on one news article** would answer Publisher AI-08. It would be a new run, so it needs your approval.
- **A test inquiry on a staging copy of the request forms**, or Stevens' form field list, would finish B2B AI-15. No live form may be submitted under this task.
- **Stevens' marketing team** would need to say whether the "No. 1 in New Jersey" wording in llms.txt is a current U.S. News claim, and whether the cybersecurity section on the www computer science master's page belongs there.
