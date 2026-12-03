---
type: checklist-run-page
status: in-progress
run: "[[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Run|Run]]"
page: "Automations & AI Ops"
edition_id: publisher
catalog_version: "452ec59c6636b0afbaa5a79dbeb1d81e2f88497db5616e415d87a0d33dbb8a57"
created: 2026-11-07
tags: []
---

# Automations &amp; AI Ops

Assign owners and checks to editorial and reader automations.

Dashboard group: Operations
Progress: 0%  ░░░░░░░░░░░░░░░░░░░░   0 of 7 done
Open Essentials: 1
Open legal: 2

## Approved AI assistance  (2)

| ID | Status | Task | Level | Evaluation | Impact | Effort | Priority | Priority bar | Why it matters | How to check | Markets | Risk | Source | Who does it | Notes | Item | Run item |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AO-01 | To do | Limit the reader support chatbot to approved account and editorial facts, disclose that it is a bot, and route correction requests to an editor. | Growth | Not checked | 70 | 30 | 140 | ███████ | California's bot law makes it unlawful to use a bot online with people in California to mislead them about its artificial identity to incentivize a sale, unless it discloses that it is a bot, and the EU AI Act requires providers to design AI systems that interact with people so they are informed they are interacting with an AI system, unless that is obvious. | Open the chatbot as a reader, ask an account question and report a factual error; pass when the bot says it is automated, answers only from the approved facts, and the error report reaches the corrections editor's queue. | All | Legal | [leginfo.legislature.ca.gov +1](<https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=BPC&sectionNum=17941>) |  | Risk: California Business and Professions Code section 17941 and EU AI Act Article 50(1). Article 50(1) is a provider duty, so confirm whoever provides the chatbot, you or the chat vendor, builds in the disclosure. As of Sept 2026, the EU AI Act Service Desk notes that Article 50 has been amended by the Digital Omnibus on AI and its displayed text is not yet updated, so check the current text. Applicability: the California rule covers bots talking with people in California online; the EU rule applies in the EU; elsewhere, disclosing the bot is a rule of thumb. | [[Workspaces/AI Marketing Hub/Checklists/Items/publisher/add-a-website-chat-agent-trained-only-on-approved-facts-services-areas-h\|open]] | [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/add-a-website-chat-agent-trained-only-on-approved-facts-services-areas-h\|open]] |
| AO-02 | To do | Record data processing terms and retention settings for editorial and reader vendors. | Growth | Not checked | 70 | 20 | 150 | ████████ | Under UK GDPR, every time a controller uses a processor there must be a written contract binding the processor, so each vendor that processes reader or source data on your behalf needs written processing terms. | Open the vendor register and the processing terms; pass when every active vendor that processes reader or source data on your behalf has a written processing contract and a recorded retention setting. | All | Legal | [ico.org.uk](<https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/contracts-and-liabilities-between-controllers-and-processors-multi/when-is-a-contract-needed-and-why-is-it-important/>) |  | Risk: UK GDPR Article 28 (ICO guidance). Rule of thumb: recording each vendor's retention setting is good practice beyond the contract duty. Applicability: the written contract duty is stated here for the UK; check processor contract rules in each other market you serve. | [[Workspaces/AI Marketing Hub/Checklists/Items/publisher/sign-data-processing-terms-with-every-ai-crm-and-telephony-vendor-set-re\|open]] | [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/sign-data-processing-terms-with-every-ai-crm-and-telephony-vendor-set-re\|open]] |

## Editorial workflow  (4)

| ID | Status | Task | Level | Evaluation | Impact | Effort | Priority | Priority bar | Why it matters | How to check | Markets | Risk | Source | Who does it | Notes | Item | Run item |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AO-03 | To do | Maintain an editorial calendar with story owner, deadline and evidence status. | Growth | Not checked | 70 | 40 | 130 | ███████ | An assignment calendar gives editors a shared view of story ownership and readiness. | Open the editorial calendar for the next two weeks; pass when every scheduled story shows an owner, a deadline and an evidence status. | All |  |  |  | Rule of thumb. | [[Workspaces/AI Marketing Hub/Checklists/Items/publisher/create-a-content-calendar-for-scheduled-and-recurring-posts\|open]] | [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/create-a-content-calendar-for-scheduled-and-recurring-posts\|open]] |
| AO-04 | To do | Use an analytics tool that can distinguish article, newsletter and paid access events. | Essential | Not checked | 90 | 10 | 180 | █████████ | Google's GA4 help gives a news website example with separate article_read and newsletter_signup events, so the chosen tool must record each reader action as its own event. | In a test session, read an article, sign up to a newsletter and open paid content; pass when the analytics debug view shows three distinct events for these actions. | All |  | [support.google.com](<https://support.google.com/analytics/answer/9322688?hl=en>) |  | Rule of thumb: the paid access event is advice; the GA4 example names article and newsletter events. | [[Workspaces/AI Marketing Hub/Checklists/Items/publisher/use-analytics-tools-google-analytics-looker-studio-power-bi\|open]] | [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/use-analytics-tools-google-analytics-looker-studio-power-bi\|open]] |
| AO-05 | To do | Create reports by beat, reader access and revenue stream. | Growth | Not checked | 50 | 20 | 130 | ███████ | A beat can grow traffic while earning little, so traffic figures alone mislead staffing and commissioning decisions. | Open the latest beat report; pass when each beat shows reader, access and revenue figures, each labelled with its data source or marked no data. | All |  |  |  | Rule of thumb. | [[Workspaces/AI Marketing Hub/Checklists/Items/publisher/set-up-automated-reports-and-kpi-tracking\|open]] | [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/set-up-automated-reports-and-kpi-tracking\|open]] |
| AO-06 | To do | Require an editor to approve scheduled article publication. | Growth | Not checked | 74 | 20 | 154 | ████████ | An auto-published story that skipped final review can publish an unchecked error or legal risk under the publication's name. | Open the CMS schedule log for the last month; pass when every auto-published story records a named editor approval dated before its publish time. | All |  |  |  | Rule of thumb. | [[Workspaces/AI Marketing Hub/Checklists/Items/publisher/publisher-ao-08-require-an-editor-to-approve-scheduled-article-publi\|open]] | [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/publisher-ao-08-require-an-editor-to-approve-scheduled-article-publi\|open]] |

## Monitoring  (1)

| ID | Status | Task | Level | Evaluation | Impact | Effort | Priority | Priority bar | Why it matters | How to check | Markets | Risk | Source | Who does it | Notes | Item | Run item |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AO-07 | To do | Alert the editor when scheduled publication fails. | Growth | Not checked | 58 | 25 | 133 | ███████ | A scheduled story that fails silently stays unpublished until someone is told to recover it. | Force a scheduled test post to fail; pass when the assigned editor receives an alert naming the story. | All |  |  |  | Rule of thumb. | [[Workspaces/AI Marketing Hub/Checklists/Items/publisher/publisher-ao-11-alert-the-editor-when-scheduled-publication-fails\|open]] | [[Projects/Active/Stevens online presence audit/Checklists/publisher-2026-11-07-01/Items/publisher-ao-11-alert-the-editor-when-scheduled-publication-fails\|open]] |

---
Generated by checklist-run.py from this run's item notes and the pinned Business Master Checklist catalog. Update this run with checklist-run.py set or refresh; do not edit by hand.
