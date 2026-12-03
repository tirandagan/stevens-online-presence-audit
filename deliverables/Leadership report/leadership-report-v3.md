# Stevens Website: Technical and AI Readiness Audit

For Michael Parente, Vice President for Information Technology and Chief Information Officer, Stevens Institute of Technology.

By Tiran Dagan and William Eiers. November 2026.

This audit was done on our own initiative. Stevens did not commission it. Tiran Dagan is a PhD candidate at Stevens. William Eiers is Assistant Professor, Department of Computer Science, at Stevens.

It comes to you for two reasons. Stevens' Policy for Web Governance names the Vice President for Information Technology as one of the website's two responsible officers, and the partnership proposed here would involve your office.

In this report: Executive summary. What works. AI readiness. Speed. Site issues and SEO. Areas needing dramatic improvement. The proposed partnership. Punch list in priority order.

### How this analysis was done

This is an extensive, automated, AI-based analysis of how Stevens' websites are built and how software reads them. A crawling service, directed by AI, collected the pages in an automated read of each website, called a crawl. AI software then measured the pages, ran the tests and drafted the findings. Separate AI reviewers checked each underlying report, and one of us, Tiran Dagan, accepted each one before we used it here. Where we say we read, counted or asked, AI software did that at the direction of Tiran Dagan. Collecting and testing took three days, 7 to 9 November 2026. We read two Chrome status pages again on 10 November 2026.

| Figure | What it counts |
| --- | --- |
| 7,090 | web addresses read across Stevens' main, online and admissions sites, including dead addresses and redirects, which forward a visitor to another address; about 5,900 pages with text |
| 701,774 | links counted in the crawl, with repeats on every page: 615,682 staying on the same site and 86,092 leaving it |
| 9,680 | saved files of crawl data |
| 22 | runs of Google PageSpeed, Google's page-testing service, on 11 pages, by phone and desktop |
| 6 | key pages tested with Google's new AI checks |
| 15 | requests for the standard files that announce AI services, five on each of three sites |
| 300 | questions put to three AI tools: the same 20 questions, five times each, on ChatGPT, Gemini and Google AI Mode |

**What we covered.** Stevens' main site (www.stevens.edu), online programs site (online.stevens.edu) and undergraduate admissions site (undergradadmissions.stevens.edu). The AI questions also counted how often seven peer schools were named and linked: Rensselaer (RPI), Worcester Polytechnic (WPI), Rochester Institute of Technology (RIT), NJIT, Drexel, Northeastern and Case Western Reserve. We did not run our tests for AI agents, the software described below, on those schools. So we cannot say whether Stevens is ahead of them or behind them on readiness for agents.

**What the scale does not do.** Reading this much shows how the sites are built. It does not show how many people visit, what they do, or what happens inside Stevens' systems. We had no traffic data and no internal access. Each finding below gives its date and its limits.

## Executive summary

**The short answer.** At its core, the Stevens website is sound. The pages it lists for search engines load, there are no server errors, and every page has a title. In one day's sample against seven chosen schools, AI tools named Stevens most often. In our judgment, the main gap is readiness for AI agents. An AI agent is software that can read web pages and take steps for a person. Agents could read the program pages tested but not the campus visit page, and no page tested offers them a tool. Upkeep and speed on phones also need work.

**What we propose.** We propose a partnership between your office, the Computer Science department and the two of us. It would use AI to analyze and improve the website's performance. It would also bring in the new AI checks Google has added to its testing tools. The work has three stages: repair the faults, make the sites readable to AI tools, then let agents act.

We read the sites on 7 November 2026 and ran more tests on 8 and 9 November. We had no traffic data, so we cannot say how many visitors each problem touches. Nothing here predicts rankings, traffic or enrollment.

**What we found**

- **The six key pages tested offer agents no tools.** The five standard files that announce AI services were not found on any of the three sites. Standards are new, so we see a chance to get ready, not a fault.
- **Google's new AI checks give mixed results.** They are experimental. Four of the six pages passed every check that counted, and two request forms did not. The tool checks did not count, because those pages offer no tools.
- **On regional questions, ChatGPT named Stevens but rarely linked past its home page.** It named Stevens in 20 of 20 answers. It linked to Stevens in 12, and ten of those went only to the home page. This is one day's sample.
- **Phones are slow in Google's lab test.** It scored 11 pages from 12 to 62 out of 100. Real visitors' taps get a slow response, though loading passes.
- **The campus visit page is nearly blank to software that skips scripts,** the small programs a page runs in the browser.
- **Many links are broken.** We found 1,480 links on 816 pages that lead to dead addresses. Most are in news stories.

**What we ask of you**

1. Tell us if your office wants this partnership, and who the contact should be. Nothing has been agreed, and we do not yet know the budget.
2. For the first stage, we ask only for that contact and read access to traffic reports, Google's search reporting tool and AI-visitor logs and settings. We name no price.
3. Separately, with the website's other responsible officer, name one person to coordinate the punch list.

These are proposals. We changed nothing on any Stevens site.

## What works

Much of the technical base is in good order. These are the strengths the rest of this report builds on.

- **The main site is technically sound at its core.** Every page in its sitemap, the list of pages a site gives to search engines, loaded when the crawl reached it on 7 November 2026. There are no server errors, and every page has a title.
- **Google's own search check is strong.** In the PageSpeed reports of 8 November 2026, ten of the 11 pages tested scored 100 out of 100 for search basics, and the campus visit page scored 92. These checks cover the basics only and do not predict rank.
- **Real visitors see pages load in good time.** Google's real-visitor loading figures, read on 8 November 2026, pass on every site. They are described as covering a rolling 28 days, and the saved reports do not give the start and end dates of that period.
- **Most pages tested pass automated accessibility checks.** Scores ran from 0.77 to 1 on 11 pages, where 1 is best, and all four request-information pages had no failing check in that test. An automated scan cannot show that a site meets the standard.
- **The rule files on two of the three sites let AI tools in.** Rule files tell automated visitors what they may read. Those on the main and online sites let all such visitors in, as read on 8 November 2026. We do not know how the service that screens Stevens' web traffic treats AI visitors.
- **AI tools named Stevens more than any peer on broader questions.** On 9 November 2026, each of three AI tools named Stevens in 6 of 30 answers. No peer had more than 3 of 30. This is one day's sample, against seven chosen schools.

## AI readiness

An AI agent is software that can read web pages and take steps for a person. MCP, the Model Context Protocol, connects AI software to separate servers. WebMCP is a proposed standard that would let a web page offer named tools to an agent in the browser. Our work kept four questions apart.

### Can AI tools reach the sites?

Tests on 8 November 2026 found that the rule files on the main and online sites, which tell automated visitors what they may read, let all such visitors in. The admissions site turned away OpenAI's training crawler, a program that collects pages to train AI. We do not know whether Stevens meant to do that, or how the service that screens Stevens' web traffic treats AI visitors.

### Can they read the sites?

On 8 November 2026, two program pages showed their content without running scripts, the small programs a page runs in the browser. The campus visit page did not. It showed a loading message and no event details. Only the online site publishes llms.txt, a plain summary of a site written for AI tools.

### Can they act on the sites?

Six key pages were tested on 8 November 2026 in a browser with WebMCP turned on. None offered an agent a tool to call. Three of the six pages hold a request form, and none of those forms carries the labels that would let an agent use it. The test found no form on the main site's general request page. The five standard files that announce AI services were not found at their standard addresses on any of the three sites, in 15 of 15 requests. These are files at fixed addresses where a site can list an AI catalog, an MCP server, an API catalog (a list of its programming interfaces), an agent and a set of agent skills. So on those six pages an agent can only read the content and work the page the way a person would. Separate tests of 11 pages found faults in the page structure that software reads on three of them: the home page, the campus visit page and the undergraduate request form. In our judgment, those faults make an agent's work harder.

These tests do not show that Stevens has no AI services anywhere. Only the standard locations on three sites were checked, and internal systems were not. They do not show that no page anywhere offers a tool, because six pages were tested once each, on mobile.

### Google's new AI checks

Google has added a category called Agentic Browsing to Lighthouse, its page testing tool. Google's own page says the category and WebMCP support are experimental and based on proposed standards. It gives no score out of 100. It shows how many checks a page passes, and Google says the aim for now is to gather data and give useful signals, not a definitive ranking. The checks look at WebMCP tools, discoverability files such as llms.txt, how well software can read the page's structure, and whether the page jumps as it loads.

| Page tested on 8 November 2026 | Checks passed | Tools offered to an agent |
| --- | --- | --- |
| Program finder (main site) | 2 of 2 | None |
| Program search (online site) | 3 of 3 | None |
| Request information (main site) | 2 of 2 | None |
| Undergraduate request form (main site) | 0 of 2 | None |
| Graduate request form (main site) | 1 of 2 | None |
| Request information (online site) | 3 of 3 | None |

A full pass here can mislead. In these runs the tool checks did not count, because the pages offer no tools and no form carries the labels. The two forms that fell short failed on page jumping, and the undergraduate form also failed on page structure. Only the online site's pages had a third check to pass, for llms.txt. Google's page says the category needs Chrome version 150 or later and that the WebMCP checks need registration for Chrome's trial. We ran them with Chrome's testing switch instead, with no trial.

An earlier report, which carries no date and which Tiran Dagan cited in an email to you, gave a speed score of 48 out of 100 and 1 of 2 on AI agent checks. We do not have its page or date, so we do not use it as a measurement here.

### How AI tools name and link Stevens and its peers

On 9 November 2026 we asked ChatGPT, Gemini and Google AI Mode 20 questions, five times each. This is one day's sample, from one location and in one language. It shows no trend. It does not show any effect on rankings, traffic, applications or enrollment. Ten of the 20 questions name Stevens and are not used to compare schools. The table covers the other ten.

| School | Named: ChatGPT | Named: Gemini | Named: Google AI Mode |
| --- | --- | --- | --- |
| **Questions naming New Jersey or New York (4 questions)** | | | |
| Stevens | 20 of 20 | 18 of 20 | 15 of 19 |
| NJIT | 18 of 20 | 12 of 20 | 13 of 19 |
| RPI | 3 of 20 | 2 of 20 | 1 of 19 |
| WPI, RIT, Drexel, Northeastern, Case Western Reserve | none | none | none |
| **Broader questions naming no place and no school (6 questions)** | | | |
| Stevens | 6 of 30 | 6 of 30 | 6 of 30 |
| Northeastern | 2 of 30 | 0 of 30 | 3 of 30 |
| RPI | 1 of 30 | 0 of 30 | 0 of 30 |
| WPI, RIT, NJIT, Drexel, Case Western Reserve | none | none | none |

In our judgment, questions that name a region favor schools in that region.

- **Being named is not the same as being linked.** On the regional questions, a Stevens page was linked in 12 of 20 ChatGPT answers, 2 of 19 Gemini answers and 1 of 19 Google AI Mode answers. These counts use the answers that have link data. Ten of those 12 ChatGPT answers link only to the Stevens home page. For NJIT, 4 of 12 do. The Gemini and Google AI Mode answers that linked to Stevens all went past the home page. On the ten questions that name Stevens, a Stevens page was cited in 37 of 41 ChatGPT answers, 40 of 47 Gemini answers and 41 of 50 Google AI Mode answers.
- **Stevens was absent on some topics.** It was named in none of the 15 answers each on engineering for international students, online master's degrees in data science, and AI training for companies. It was named in 1 of 15 on financial engineering. Whether Stevens has pages that plainly answer these questions was not tested.
- **A separate database of past AI answers could not be compared across schools.** Many of its top entries had nothing to do with the school, so we do not rank schools on it.

### Possible test copies of the site in AI answers

On 9 November 2026, AI answers linked to stage.stevens.edu in 5 answers, stage2.stevens.edu in 1 and web.stevens.edu in 5. These look like test or archive sites, and one link went to a 2008-2009 catalog page. We do not know whether these sites are meant to be public.

### Where WebMCP stands

We read Chrome's own status pages on 10 November 2026. Chrome's status page describes WebMCP as a proposal, with its specification being incubated in a Community Group, an open group that develops an idea before any formal standard. It estimates a developer trial from Chrome version 146, for developers to switch the feature on for themselves, and an origin trial from version 149 to 162. An origin trial lets websites test a new browser feature early. Chrome's trials page lists WebMCP under active trials. The status page lists a rollout plan, "Will ship enabled for all users". It shows no shipping version and no link to a formal notice of intent to ship, and a standards review is listed as pending. We did not open the trial's own page, so we do not know its end date or terms.

Other browsers are less clear. Chrome's status page shows "No signal" from Firefox and WebKit, the engine behind Apple's Safari browser. Public discussion pages saved on 9 November 2026 carry the label "position: oppose" at WebKit and "position: neutral" at Mozilla, which makes Firefox. Those labels show what the pages said. They are not promises about what those browsers will do. OpenAI's page, saved the same day, says its own version runs only in the built-in browser of the ChatGPT desktop app.

In our judgment, Stevens should test WebMCP now, on a small scale, and should not depend on it. Chrome lists the trial as active, so a test appears possible, subject to terms we have not read. But no shipping version is listed, and the signals from other browsers are unclear. That is why the first two stages of the partnership below do not rely on WebMCP.

### What this does not show

Whether any of this affects search rank was not tested, and no effect is claimed. These tests did not measure any effect on rankings, traffic, links in AI answers, sign-ups or enrollment.

## Speed

We read Google's PageSpeed reports on 8 November 2026. They hold two kinds of figure. Lab figures come from one simulated load and show what blocks a page, not what visitors feel. Real-visitor figures are described as covering a rolling 28 days, and the saved reports do not give the start and end dates of that period.

### Lab scores

Google's performance score runs from 0 to 100, where 100 is best. Each score below is one simulated load, so a repeat run can differ.

| Page | Phone | Desktop |
| --- | --- | --- |
| Main site home page | 39 | 68 |
| Online site home page | 30 | 38 |
| Campus visit page | 62 | 89 |
| Program finder | 28 | 46 |
| Computer science master's (main site) | 37 | 77 |
| Program search (online site) | 29 | 69 |
| Computer science master's (online site) | 29 | 60 |
| Request information (main site) | 41 | 68 |
| Undergraduate request form | 35 | 57 |
| Graduate request form | 12 | 65 |
| Request information (online site) | 28 | 60 |

On phones the middle score is 30, and ten of the 11 pages score below 50. On desktop the middle score is 65.

### What real visitors get

- **Real visitors wait too long after tapping.** The target for the response to a tap is 200 milliseconds. On phones, the main site is at 302 and the online site at 238. These are 75th percentile figures, meaning about three in four real visits stayed at or under that time. Three of the 11 pages tested have their own real-visitor figures. Of those, the program finder is the slowest, at 572 on phones and 405 on desktop. In the crawl it is also the largest main site page, at about 14 MB of page code. In our judgment that is likely to slow it on phones, but we did not trace the cause.
- **Loading itself passes.** Real-visitor loading speed passes on every site.
- **Some pages jump while loading.** Google scores this as layout shift, where lower is better and 0.1 is the target. The campus visit page scores 0.42 on phones and 0.32 on desktop. In lab tests on phones, the undergraduate and graduate request forms score 0.343 and 0.519. No real-visitor figure exists for those two forms. Page jumping also counts in Google's AI checks, because an agent can lose its place when a page moves.

## Site issues and SEO

SEO means search engine optimization: making pages easy for search engines to find, understand and show. Unless we say otherwise, the findings here describe the sites as crawled on 7 November 2026. The crawl read 6,000 www.stevens.edu pages, then every further www page those pages link to. It left out links with "?" in them and files such as PDFs. It also read the online programs site and the undergraduate visit page.

### Broken links

We found 1,480 internal links on 816 pages leading to 623 addresses that return errors. Of those addresses, 622 are missing and 1 refuses the request. Almost all the links, 1,383 of the 1,480, are in news articles. Another 36 redirects, which forward a visitor from one address to another, send people to pages that are themselves gone. We rate this high. We cannot speak to links on pages beyond the crawl, or to the age of the news stories that carry them.

### How Stevens appears in search results

- **Missing search descriptions.** On the main site, 1,307 of 5,763 pages (22.7%) have none. The online site has none missing. When a description is missing, search engines write their own, in our judgment.
- **Shared descriptions.** Faculty profiles share descriptions such as "Assistant Professor", on 75 pages. In all, 464 pages share 83 descriptions.
- **Long or repeated titles.** The typical main site title is 80 characters long, and 4,317 titles run past 60. Search engines cut long titles off at a length that varies. In all, 146 groups covering 356 pages share a title, the largest being 23 School of Business pages. A repeated ending that carries the institution's name uses much of the visible length.
- **No chosen picture when a program page is shared.** None of the 215 main site program pages has a preview image tag, the hidden label that picks the picture shown when a page is shared on social media. All 12 online program pages and 2,379 of the 2,441 pages under /news/ have one. We read the tag. We did not test how any service displays these pages.

### Housekeeping

- **Test pages and placeholder text are public.** At least three form test pages are live, and five pages carry placeholder text, including the alumni news page.
- **Internal names show in addresses.** On 485 pages the address carries the name of a page template rather than the subject.
- **Insecure links.** On 891 pages, secure https pages link to plain http addresses, which are not encrypted.
- **Sitemap dates.** All 5,711 main site sitemap dates fall within two minutes on one day. They show when the file was made, not when the pages changed. The online site's dates vary, so real dates are possible.
- **Temporary redirects.** Of the 163 redirects the crawl found on the main site, 47 are marked temporary rather than permanent. Nine take two or three steps, and none loops. On 8 November 2026, stevens.edu without the "www" also forwarded with a temporary redirect. In our judgment, permanent redirects tell search engines more clearly which address to keep.
- **Unlinked pages.** Up to 1,884 main site pages appear in the sitemap but are not linked from any crawled page. Our confidence is low to medium, because some may be linked from pages past the crawl's limit.
- **Protected contact emails.** Stevens appears to protect contact emails from spam software in a way that also stops software which does not run scripts from reading them. We inferred this from the crawl and did not see it in a browser. Google runs scripts, so search results may not be affected.
- **A smaller indexing question.** One page is in the sitemap but asks search engines not to list it. Another 100 are flagged by our crawling software for a reason it does not explain. These need checking in Google Search Console, Google's reporting tool for site owners.

### News stories in the sitemap

The crawl of 7 November 2026 holds 2,441 pages under /news/, nearly all of them stories. A news sitemap is a list some publishers give search engines so they can find recent stories. The main sitemap is set up for that format but holds no news entries. Whether Stevens wants its stories treated as news by Google is a choice for Stevens.

### The admissions site

The crawl found only 2 pages on undergradadmissions.stevens.edu. The visit page has no search description and no main heading, and it links to a broken address. The site's own home address shows no admissions page. On 7 November 2026 it sent visitors to an address on the main site, and that address uses plain http. One of us saw it still forwarding to stevens.edu on 8 November. We do not know where a visitor finally lands, or whether Stevens intends this. We rate the site medium overall and high for prospective undergraduates.

Stevens' visit page shows almost no readable text to tools that do not run scripts. That page is where prospective undergraduates book a visit. In our judgment, this limits what search engines and AI tools can read there. We did not check what a person sees in a normal browser.

The same site's rule file, called robots.txt, tells automated visitors what they may read. It blocks GPTBot, OpenAI's crawler, while Stevens' main and online sites allow all crawlers. We do not know whether the block is deliberate.

### Accessibility

Accessibility means people with disabilities can use the site. Automated tests on 8 November 2026 covered 11 pages, with scores from 0.77 to 1, where 1 is best. Failures were on the main site's home page, the campus visit portal, the program finder and one color-contrast result on an online program page. All four request-information pages had no failing check in that test. A separate test of the page's underlying structure did find one failing item on the undergraduate request form. We report both results. An automated scan cannot show that a site meets the standard, and we did no manual testing. This is general information, not legal advice.

### Advertising tags and privacy

Advertising tags are small pieces of code that report a visit to ad companies. In 20 of 22 saved test loads on 8 November 2026, these tags were requested on a fresh visit with no choice made on any banner. Those loads include all four request-information pages. Google Ads and LinkedIn appear in all 20. No common consent tool, the software that asks a visitor's permission, appears in the requests. These tests do not show what a visitor in the EU or UK gets. They show tags requested, not cookies, the small files a site stores in a browser. Stevens' privacy notice covers web inquiry forms, analytics and Google remarketing, which shows ads to past visitors. A separate page on GDPR, the European Union's data protection law, also exists. The notice does not mention sharing inquiry details with customer record systems or adding data about people from outside sources. This is general information, not legal advice.

### A hidden page label

On 15 of the 19 Stevens web pages we could check, a hidden label that describes the page, called structured data, gives an internal address instead of the page's public one. Those 19 pages were chosen for other reasons, so they are not a random sample. The affected pages include the main admissions, tuition and visit pages, and the problem probably affects more pages. On those 19 pages the main address tag, which tells search engines a page's preferred address, is correct, and we cannot say whether the wrong label affects search results. We rate this as a low-severity fix, as a matter of judgment. Stevens' web team would need to confirm the cause and the effort.

### A master's page with bachelor's content

The main site's computer science master's page, as saved on 8 November 2026, includes a cybersecurity block. It says the Bachelor of Science in Cybersecurity is validated through academic year 2027 by the National Centers of Academic Excellence in Cybersecurity. A section that opens on click lists cybersecurity student outcomes. In our judgment, those outcomes belong to the bachelor's program, not this master's, and the block may be on the wrong page. Stevens would need to say whether it belongs there.

## Areas needing dramatic improvement

We mark an area this way only if its finding is rated high, or if we state the specific reason here. There are three.

1. **Broken links.** Rated high. Dead addresses are reachable from 816 pages.
2. **The campus visit site.** Rated medium overall. We include it for a specific reason: it is rated high for prospective undergraduates, it is the step where they book a visit, and software that skips scripts can read almost nothing on it.
3. **Readiness for AI agents.** Not rated in our findings. We include it for a specific reason: none of the six pages tested offers an agent a tool, and none of the five standard files was found on any of the three sites. In our judgment, the gap is large, though it is not an error, because the standards are new.

## The proposed partnership

### What we propose

We propose a partnership between your office, the Computer Science department and the two of us. Its purpose is to use AI to analyze and improve the website's performance, and to bring in the new AI checks Google has added to its testing tools. In plain terms, the aim is a Stevens website that is fast, in good repair and ready for AI agents.

Nothing has been agreed. Budget, staffing and timeline are not yet known.

The first decision is simple. Does your office want this partnership, and who at Stevens should be the contact?

The work would run in three stages. Each stage stands on its own, so Stevens can stop after any of them.

### Stage one: repair the faults

This stage needs no new standard. Some repairs may depend on outside vendors, such as the company behind the campus visit portal, whose name we do not know.

- **Fix the broken links.** There are 1,480 links on 816 pages leading to dead addresses. See Broken links.
- **Repair the campus visit page.** Software that skips scripts can read almost nothing on it. See The admissions site.
- **Give every button and link a name that software can read.** The campus visit page failed this test on 8 November 2026. See Accessibility.
- **Correct errors in page structure that confuse software and screen readers.** The home page, the campus visit page and the undergraduate request form had these errors. Screen readers read a page aloud for people who cannot see it. See Can they act on the sites?
- **Stop pages jumping, and speed up the response to taps.** See Speed.

What each side would bring:

- **Your office:** a named contact, and read access to the site's traffic reports, Google Search Console and the settings and logs for AI visitors from the service that screens web traffic. That is the whole request for this stage. We name no price for it.
- **Computer Science, and the two of us:** repeat runs of the AI-based crawl and tests, a fix list by page, and a test after each change. These are proposals. Nobody has agreed to them.

Stevens' web team would make any change to a live site. That is staff time, so Stevens would choose which fixes to make and when. We do not know which office the web team reports to.

### Stage two: make the sites readable to AI tools

This stage does not need WebMCP.

- **Write down which automated visitors each site should allow.** The admissions site turns away OpenAI's training crawler, and we do not know if that is deliberate. See Can AI tools reach the sites?
- **Put the campus visit dates and names in the page itself,** so software that does not run scripts can read them. See Can they read the sites?
- **Correct the hidden page label.** See A hidden page label.
- **Decide whether the test and archive sites should be public.** AI answers link to them. See Possible test copies of the site in AI answers.
- **Decide whether each site should publish llms.txt.** Only the online site does today. See Can they read the sites?
- **Add Google's AI checks to regular testing, without the WebMCP checks.** See Google's new AI checks.

What each side would bring:

- **Your office:** a written decision on the automated visitors each site should allow, a decision on the test and archive sites, and word on whether Stevens runs any public AI service.
- **Computer Science, and the two of us:** a method for reading the site's logs, with a plain account of what logs cannot show, and a repeatable way to run the AI questions again. These are requests. Nobody has agreed to them.

### Stage three: let agents act

This stage rests on the test in Can they act on the sites? It starts with a decision: which tools, if any, Stevens wants agents to use. It would use Chrome's WebMCP trial, so it depends on that trial still being open, and it would add the WebMCP checks to testing. All four ideas below are proposals. None was built or tested.

1. **Program search for AI agents.** An agent could ask for programs by level, format and subject and get links back. It would only read, and it would change nothing. We would start here.
2. **Campus visit lookup.** An agent could list visit events by date. This idea is our own judgment, drawn from the campus visit page test.
3. **Request for information, with the visitor's approval.** An agent could fill in the form, and nothing would be sent until the visitor confirmed it. These forms appear to come from an outside company. We do not know whether that company allows this.
4. **An on-site helper.** It would answer only from Stevens pages and show which page it used. The online request page appears to have a chat tool already. We do not know how the two would fit together. This idea is also our own judgment.

For each idea, the data source, the owner at Stevens and the visitor consent terms are still unknown. The site's own logs could count how often each tool is used and how often a request is confirmed or dropped.

What each side would bring:

- **Your office:** the decision on which tools to try, the vendor contacts for the request forms and chat tool, and a staging copy for authorized tests of the forms. A staging copy is a private test version of the site.
- **Computer Science, and the two of us:** a technical lead to review each tool against its security and confirmation needs, and a method for testing and evaluating it. These are requests. Nobody has agreed to them.

### How the punch list fits

Stage one covers items 1, 2, 3 and 12 on the punch list. Stage two covers items 11, 16 and 19. Stage three covers item 18. The other items are upkeep that Stevens can take up separately, whether or not it wants this partnership.

### What could be measured before and after

Each line below can be checked by running the same test again. Today's figures are the baseline. The aim is to improve them, and we promise no particular figure.

| Measure | Today | Test to run again |
| --- | --- | --- |
| Dead links | 1,480 links on 816 pages | A new crawl of those pages |
| Campus visit details readable by software | A loading message and no event details | A read of the page without scripts |
| Google's AI checks | 0 of 2 and 1 of 2 on two request forms | Lighthouse Agentic Browsing on the same six pages |
| Tools an agent can call | None on six pages tested | The same six pages, with WebMCP turned on |
| Standard files that announce AI services | None of 5 on each of three sites | The same 15 requests, if Stevens chooses to offer a service |
| Response to taps on phones | 302 milliseconds on the main site and 238 on the online site, against a target of 200 | Later PageSpeed reports |
| Phone scores in Google's lab test | 12 to 62 out of 100 on 11 pages | The same 11 pages |
| Page jumping | 0.42 on phones on the campus visit page, against a target of 0.1 | Later PageSpeed reports |
| Each site's rule file against a written decision | The admissions site blocks one crawler the other two allow. We do not know whether a written policy exists | Compare each rule file with the written decision |

Two further counts are worth watching. The work may not change them, because Stevens does not control what AI tools link to.

| Count to watch | Today | Test to run again |
| --- | --- | --- |
| ChatGPT answers linking only to the home page, on the four regional questions | 10 of 12 linking answers | The same four questions, asked five times each |
| Answers linking to addresses that look like test or archive sites | 11 answers | The same 20 questions |

In our judgment, the work would also give your office a repeatable way to test the website, in place of one-off audits. It would also give the department a real website on which to test these methods.

### What we do not claim

This work did not measure whether adding MCP or WebMCP tools makes Stevens easier for chatbots and AI models to find. Chrome's documentation, as saved on 9 November 2026, says: "Clients and browsers must visit a site directly to know if it has callable tools." In our judgment, then, WebMCP helps an agent already on a page and does not help it find the page. Google groups some of its checks under discoverability, but that describes what they look at. It does not show that passing them changes how often an AI tool names or links a site. Repeat tests could show whether those counts change. They could not show why, and they would not show any effect on enrollment.

### What is still missing

We do not yet know the budget, staffing, timeline or owners. We also do not know the vendors' answers, the visitor consent terms or how the service that screens Stevens' web traffic treats AI visitors. Nobody at Stevens has agreed to anything.

The next step is the first decision above: whether your office wants this partnership, and who the contact should be.

## Punch list in priority order

**How we ranked this list.** Items run from high to low severity. Severity is our judgment of how much harm a problem does and how widely it reaches. Our checklists use a different scale, so we treat "bad" as medium and "can be improved" as low to medium. That mapping is also our judgment. Within a level, items that affect what AI tools and agents can reach, read or act on come first. Remaining ties follow the order of the findings in this report. Items with no severity rating come last, whatever their importance.

We have no cost figure for any item. Effort is our findings' estimate, and "no data" means they gave none. Owners are offices, not people, and "no data" means no finding names one. Each "why it matters" line is our judgment unless it gives a measured fact. Fixes for checklist items are our own proposals. Every check would be a new test, run with Stevens' agreement.

| # | Action | Owner | Severity |
| --- | --- | --- | --- |
| 1 | Fix broken internal links | Web team with communications | High (needs dramatic improvement) |
| 2 | Repair the campus visit site | Admissions operations with the web team | Medium (needs dramatic improvement) |
| 3 | Speed up the response to taps, and stop pages jumping | No data, except the web team for page size | Medium |
| 4 | Make contact emails readable where they should be | IT and the web team | Medium |
| 5 | Improve search descriptions | Web team for profiles, communications for key pages | Medium |
| 6 | Shorten and separate page titles | Web team and communications | Medium |
| 7 | Add a preview image to program pages | No data | Medium |
| 8 | Remove test pages and placeholder text | Web team | Medium |
| 9 | Use real dates in the sitemap | Web team | Medium |
| 10 | Link or retire unlinked pages | Web team with content owners | Medium |
| 11 | Decide the AI crawler policy for each site | One possible owner is the admissions web team with your office. This is not settled | Low to medium |
| 12 | Fix automated accessibility failures, then test by hand | No data | Low to medium |
| 13 | Replace insecure links and make redirects permanent | Web team for the links. No data for the redirects | Low to medium |
| 14 | Decide on news sitemap entries | No data | Low to medium |
| 15 | Review advertising tags and the privacy notice | No data | Low to medium |
| 16 | Correct the hidden page label | Web team, to confirm the cause and the effort | Low |
| 17 | Confirm indexing signals | Web team | Low |
| 18 | Decide what Stevens wants to offer AI agents | No data | Not rated (needs dramatic improvement) |
| 19 | Decide whether test and archive sites should be public | No data | Not rated |
| 20 | Confirm whether the cybersecurity block belongs on the master's page | The program's owner | Not rated |

#### Severity: high

### 1. Fix broken internal links. Needs dramatic improvement.

- **Problem:** 1,480 links on 816 pages lead to dead addresses.
- **Why it matters:** Visitors land on error pages, and search engines spend their visits on dead addresses.
- **Fix:** Repair the links or redirect them to live pages.
- **Owner:** Web team with communications.
- **Effort:** Medium.
- **How to check:** A new crawl of those 816 pages finds no links to missing pages.
- **From:** Site issues and SEO, Broken links.

#### Severity: medium

### 2. Repair the campus visit site. Needs dramatic improvement.

- **Problem:** The visit page shows almost no readable text without scripts, and it has no search description or heading. The site's home address shows no admissions page.
- **Why it matters:** This is the step where prospective undergraduates book a visit.
- **Fix:** Add a short introduction in the page itself, add a description and main heading, fix the broken link, and forward the home address over https.
- **Owner:** Admissions operations with the web team.
- **Effort:** Rated between low and low to medium. It depends on the portal software, whose vendor we do not know.
- **How to check:** A new read of the page without scripts shows text describing the visit, and the home address forwards over https.
- **From:** Site issues and SEO, The admissions site.

### 3. Speed up the response to taps, and stop pages jumping.

- **Problem:** The response to a tap on phones is 302 milliseconds on the main site at the 75th percentile, against a target of 200. The campus visit page jumps, and the program finder is about 14 MB of page code.
- **Why it matters:** Slow and shifting pages are harder to use, and the pages affected include pages aimed at prospective students.
- **Fix:** Reduce the scripts that delay a response, reserve space for items that load late, and review the size of the program finder. Page size alone was rated low.
- **Owner:** No data, except the web team for page size.
- **Effort:** No data.
- **How to check:** Later PageSpeed reports show real-visitor figures within target.
- **From:** Speed. Our checklist scored these "bad".

### 4. Make contact emails readable where they should be.

- **Problem:** Hidden emails appear unreadable by software that does not run scripts.
- **Why it matters:** Search and AI tools that skip scripts miss a way to reach Stevens' offices.
- **Fix:** Decide by page type whether emails should be readable, and turn off the hiding on those pages.
- **Owner:** IT and the web team.
- **Effort:** Low.
- **How to check:** A new crawl of those pages finds no hidden email links.
- **From:** Site issues and SEO, Housekeeping.

### 5. Improve search descriptions.

- **Problem:** 22.7% of main site pages have no search description, and profiles share bare job titles.
- **Why it matters:** Search engines write their own summary when none is given.
- **Fix:** Build profile descriptions from name, title, department and research area, then write descriptions for priority pages.
- **Owner:** Web team for profiles, communications for key pages.
- **Effort:** Low for profiles, medium for hand-written pages.
- **How to check:** A new crawl shows fewer missing and shared descriptions.
- **From:** Site issues and SEO, How Stevens appears in search results.

### 6. Shorten and separate page titles.

- **Problem:** 4,317 titles run past 60 characters, and 146 groups of pages share a title.
- **Why it matters:** Long titles get cut off in results, and shared titles make pages hard to tell apart.
- **Fix:** Shorten the repeated ending and give each School of Business page its own title.
- **Owner:** Web team and communications.
- **Effort:** Low for the ending, medium for the duplicates.
- **How to check:** A new crawl of title lengths and duplicate groups.
- **From:** Site issues and SEO, How Stevens appears in search results.

### 7. Add a preview image to program pages.

- **Problem:** None of the 215 main site program pages has a preview image tag.
- **Why it matters:** A program page shared on social media may show no picture Stevens chose.
- **Fix:** Add a preview image to the program page template.
- **Owner:** No data.
- **Effort:** No data.
- **How to check:** A new crawl finds the tag on the program pages, and a page is tested in a social media sharing tool.
- **From:** Site issues and SEO, How Stevens appears in search results. Our checklist scored this "bad".

### 8. Remove test pages and placeholder text.

- **Problem:** Test pages and placeholder text are public, and 485 addresses carry template names.
- **Why it matters:** Test pages look unfinished.
- **Fix:** Remove or block test pages, replace placeholder text, and plan subject-based addresses with redirects.
- **Owner:** Web team.
- **Effort:** Low for test pages and placeholders, high for moving addresses.
- **How to check:** A new crawl finds no placeholder text and no live test address.
- **From:** Site issues and SEO, Housekeeping.

### 9. Use real dates in the sitemap.

- **Problem:** Every main site sitemap date falls within two minutes.
- **Why it matters:** Search engines get no signal of which pages changed.
- **Fix:** Publish each page's real last-changed date.
- **Owner:** Web team.
- **Effort:** Low to medium.
- **How to check:** A new read of the sitemap shows varied dates.
- **From:** Site issues and SEO, Housekeeping.

### 10. Link or retire unlinked pages.

- **Problem:** Up to 1,884 pages are not linked from any crawled page.
- **Why it matters:** Visitors may not be able to browse to them.
- **Fix:** Link them from section pages, or retire them.
- **Owner:** Web team with content owners.
- **Effort:** Medium.
- **How to check:** Recount after a crawl with no page limit.
- **From:** Site issues and SEO, Housekeeping.

#### Severity: low to medium

Items 12 and 15 rest on automated tests and a reading of one notice. Stevens' counsel could rate them higher.

### 11. Decide the AI crawler policy for each site.

- **Problem:** The admissions site blocks one AI crawler while the other sites allow all, and we do not know whether a written policy exists.
- **Why it matters:** If the block is not deliberate, an AI crawler is being turned away by accident.
- **Fix:** Record a one-line policy for search and training crawlers on each site, then decide the block.
- **Owner:** One possible owner is the admissions web team with your office. This is not settled.
- **Effort:** No data.
- **How to check:** A new read of each site's rule file matches the policy.
- **From:** AI readiness, Can AI tools reach the sites?

### 12. Fix automated accessibility failures, then test by hand.

- **Problem:** Automated checks failed on four pages, and the two tests differ on one form.
- **Why it matters:** People with disabilities may be unable to use those pages, and agents rely on the same page structure.
- **Fix:** Correct the failing items, then test by hand with a keyboard and with screen readers, which read a page aloud.
- **Owner:** No data.
- **Effort:** No data.
- **How to check:** Repeat the automated tests and record the manual results.
- **From:** Site issues and SEO, Accessibility. Our checklist scored this as "can be improved".

### 13. Replace insecure links and make redirects permanent.

- **Problem:** 891 pages link from secure to plain http addresses, and 47 of 163 main site redirects are temporary, as is the forward from stevens.edu without the "www".
- **Why it matters:** Insecure links can cost an extra redirect, and temporary redirects leave search engines less sure which address to keep.
- **Fix:** Rewrite the links to https, point chained redirects at the final address, and make permanent moves permanent.
- **Owner:** Web team for the links. No data for the redirects.
- **Effort:** Low for the links. No data for the redirects.
- **How to check:** A new crawl finds no such links and no temporary redirect for a permanent move.
- **From:** Site issues and SEO, Housekeeping.

### 14. Decide on news sitemap entries.

- **Problem:** The sitemap is set up for news entries but holds none.
- **Why it matters:** Search engines have less to go on when finding recent stories.
- **Fix:** Decide whether Google should treat the stories as news, then add the entries or remove the setting.
- **Owner:** No data.
- **Effort:** No data.
- **How to check:** A new read of the sitemap.
- **From:** Site issues and SEO, News stories in the sitemap. Our checklist scored this as "can be improved".

### 15. Review advertising tags and the privacy notice.

- **Problem:** Advertising tags load on a fresh visit with no consent tool seen, and the privacy notice leaves out parts of how inquiry details are handled.
- **Why it matters:** Prospective students fill in forms on these pages, so Stevens' counsel should decide what applies.
- **Fix:** Have counsel review the tags, consent and notice for each market Stevens serves.
- **Owner:** No data.
- **Effort:** No data.
- **How to check:** A test from each market after any change, with a choice made on the banner.
- **From:** Site issues and SEO, Advertising tags and privacy. Our checklist scored these as "can be improved".

#### Severity: low

### 16. Correct the hidden page label.

- **Problem:** On 15 of 19 pages checked, a hidden label gives an internal address.
- **Why it matters:** The label gives software the wrong address for the page, though we do not know the effect on search results.
- **Fix:** Confirm the cause and correct the label.
- **Owner:** Web team, to confirm the cause and the effort.
- **Effort:** No data.
- **How to check:** Check the label on the same pages and on a wider sample.
- **From:** Site issues and SEO, A hidden page label.

### 17. Confirm indexing signals.

- **Problem:** One page is in the sitemap but asks not to be listed, and 100 others are marked for an undefined reason.
- **Why it matters:** One of the two signals on that page is wrong.
- **Fix:** Check those pages in Google Search Console, and resolve the conflict.
- **Owner:** Web team.
- **Effort:** Low.
- **How to check:** Google Search Console's indexing report and the sitemap agree.
- **From:** Site issues and SEO, Housekeeping.

#### Severity: not rated

These three items have no severity rating. Last place does not mean least important.

### 18. Decide what Stevens wants to offer AI agents. Needs dramatic improvement.

- **Problem:** None of the six pages tested offers an agent a tool to call, and the five standard files that announce AI services were not found on any of the three sites.
- **Why it matters:** Agents can only read these pages and work them the way a person would.
- **Fix:** Decide which tools, if any, Stevens wants agents to use, and start with a read-only program search in Chrome's WebMCP trial.
- **Owner:** No data.
- **Effort:** No data.
- **How to check:** The same six pages and the same 15 requests, run again.
- **From:** AI readiness, Can they act on the sites?

### 19. Decide whether test and archive sites should be public.

- **Problem:** AI answers link to addresses that look like test or archive sites.
- **Why it matters:** Readers could be sent to old or unfinished pages.
- **Fix:** Confirm which sites should be reachable, and act on that decision.
- **Owner:** No data.
- **Effort:** No data.
- **How to check:** A repeat test of the links in AI answers.
- **From:** AI readiness, Possible test copies of the site in AI answers.

### 20. Confirm whether the cybersecurity block belongs on the master's page.

- **Problem:** The main site's computer science master's page lists cybersecurity outcomes in a section that opens on click. In our judgment, those outcomes belong to the bachelor's program.
- **Why it matters:** A prospective student could read those outcomes as promises of this master's.
- **Fix:** Have the program's owner confirm, then keep or move the block.
- **Owner:** The program's owner.
- **Effort:** No data.
- **How to check:** A new read of the page.
- **From:** Site issues and SEO, A master's page with bachelor's content.

### What would make this list sharper

Stevens' website traffic data, which was not available to us.
