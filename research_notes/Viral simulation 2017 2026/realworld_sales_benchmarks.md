# Real-world sales benchmarks for a one-person AI automation agency simulation

Compiled 2026-12-03. Scope: a solo, fully online B2B service selling done-for-you AI systems to small professional firms (e.g. law firms) at about $1,000–2,000/month plus a setup fee, with clients found through cold email and LinkedIn.

**How to read this file**
- Every number has a date and a source link. "Data" means a measured dataset. "Vendor" means a company that sells outreach tools or services and benefits from the numbers looking good. "Assumption" means a planning figure or a judgement call, not a measurement.
- **Method limitation:** this session's network blocked direct page fetches from instantly.ai, belkins.io, hunter.io and smartlead.ai. Figures from those sources come from search-engine excerpts of their pages and from secondary write-ups, not from reading the full reports. Check the primary pages before using any figure outside the simulation.
- Rates are **per prospect contacted** (one prospect gets a 3–5 step sequence) unless marked "per email". The gap between "per email sent" (Belkins) and "per sequence or campaign" (Instantly, Hunter) explains most of the 10x spread between sources.

---

## 1. Summary table of simulation parameters

| # | Parameter | Low | Typical | High | Basis (see sections) |
|---|---|---|---|---|---|
| **Cold email** | | | | | |
| 1a | Open rate (do not drive the model with it) | 15% | 28–30% | 44% | Instantly 2026 report (2025 data), Hunter 2025. Apple Mail pixel preloading makes opens unreliable. |
| 1b | Reply rate, all replies, per prospect | 0.5% | 1.5% | 4.5% | Belkins 0.45%/email (2025); Smartlead median 0.74% (2026); Woodpecker median 1.5%; Instantly mean 3.43%; Hunter mean 4.5% (2025) |
| 1c | Share of replies that are positive | 12% | 20% | 40% | LeadGrow 12.5%, RevSculpt 15.3% (vendor); Apollo "40%+" is a target |
| 1d | Positive replies per 100 prospects | 0.15 | 0.4 | 1.5 | RevSculpt 4.9 per 1,000 emails (range 3.3–22.4); Saleshandy 3–5% is an outlier |
| 1e | Positive reply → meeting booked | 30% | 50% | 60% | Cleverly 40–60% (vendor target) |
| 1f | Meetings booked per 100 prospects | 0.1 | 0.25 | 1.0 | Derived from 1d × 1e; vendor claims of 1–3 per 100 are treated as the high end |
| 1g | Legal-industry adjustment to reply rate | ×0.8 | ×1.0–1.2 | ×1.5 | Belkins 2025: legal about 0.56% vs 0.45% overall; no good legal-specific meeting data |
| 1h | Bounce rate | 1% | 3.6% | 8% | Hunter 2025 (secondary) |
| 1i | Spam-complaint ceiling (hard constraint) | — | <0.1% target | 0.3% never exceed | Google/Yahoo rules since 2024-02-01 |
| **LinkedIn** | | | | | |
| 2a | Connection acceptance | 20% | 26–28% | 40% | HeyReach ~21%; Belkins ~26%; Expandi 28.5% (May 2025–Apr 2026); best industry 40.1% |
| 2b | Reply rate among accepted connections | 10% | 18% | 32% | Expandi 10.4% of messages; HeyReach 18% median; Reachium 32.2% (2025) → 22.0% (2026) |
| 2c | Meetings per 100 connection requests | 0.2 | 0.35 | 1.0 | SmartReach 2026: 3–4 per 1,000 invites; vendor 257K-send sample about 1 per 100 sends |
| 2d | Connection requests per week (platform cap) | 80 | 100 | 200 | Not official; about 100/week is the common estimate, Sales Navigator possibly higher |
| 2e | Reply-rate trend | −37%/yr | −15%/yr | flat | Expandi: note replies 3.5% (May 2025) → 2.2% (Apr 2026) |
| **Sales funnel** | | | | | |
| 3a | Booked meeting show rate | 60% | 75% | 90% | 20–35% no-show for cold-booked meetings (vendor sources) |
| 3b | Held discovery call → proposal sent | 30% | 50% | 70% | **Assumption** (no credible public data) |
| 3c | Proposal → signed | 20% | 33% | 50% | Proposify all-industry 20%; Proposify platform 34–36% (2025–26); agency claims 43–48% |
| 3d | Held discovery call → client (3b × 3c) | 7% | 17% | 35% | Revenueflow planning model 20–35% (assumption) |
| 3e | Sales cycle, first touch → signature (days) | 14 | 35–50 | 120 | SMB deals 14–40 days median; professional services 51 days (secondary); law-firm committees lengthen it |
| **Retainer economics** | | | | | |
| 4a | Monthly client churn | 2.5% | 5–7% | 11.6% | Focus Digital: retainer 2.47%/mo, SEO 6.84%/mo, 1–10-person agencies 44.3%/yr; FirstPage Sage: 88.4% monthly retention for 1–10-person agencies |
| 4b | Average client lifetime (months) | 8.6 | 14–20 | 40 | FirstPage Sage 8.6; Focus Digital SEO 14.6; Focus Digital retainer 40.4 |
| 4c | Monthly retainer, small business AI automation | $500 | $1,000–1,500 | $2,500 | Vendor pricing guides (2026), no survey exists |
| 4d | Setup fee | $1,500 | $3,000 | $10,000 | Vendor pricing guides (2026) |
| 4e | Small law firm annual software budget (affordability ceiling) | <$3,000 (solo) | $10–20K (2–9 lawyers) | $14K avg all firms | ABA TechReport 2024 |
| **Outcomes** | | | | | |
| 5a | Share of new solo agencies reaching $5K MRR within 12 months | 5% | 15–25% | 40% | **Assumption.** No study measures this; see §5 |
| 5b | Share reaching $10K MRR within 12 months | 2% | 5–10% | 20% | **Assumption** anchored to Admin Bar 2025 (6.3% of WordPress pros above $20K MRR) |
| 5c | Months to first paying client, if it happens | 1 | 3–4 | 9+ | Anecdotes only (§5) |
| 5d | First-year business survival (all US businesses) | 75% | 78–80% | 85% | BLS; LendingTree 22.1% first-year failure (Mar 2024–Mar 2025) |
| **Capacity** | | | | | |
| 6a | Maintenance hours per client per month | 4 | 8 | 15 | One vendor blog (2026) |
| 6b | Retainer clients one person can carry | 5 | 8–10 | 15 | Vendor blog 8–12; Databox: about 70% of agency account managers handle under 10 clients |
| 6c | Share of solo time spent selling while growing | 30% | 40% | 60% | **Assumption** |

**Rough end-to-end conversion implied by the typical column (cold email only):**
1,000 prospects → about 15 replies → about 3–4 positive → about 2 meetings booked → about 1.5 held → about 0.25 clients.
That is about **4,000 prospects contacted per new client** at typical rates. At high rates it is about 300–500, and at low rates 15,000 or more.
For comparison, Focus Digital's widely repeated claim is "1 deal per 500 emails" (0.2%). That fits the **high** column only, and it is not specific to $12K+/year service retainers.

---

## 2. Cold email (2024–2026)

### 2.1 Reply rates: sources disagree mainly on what they divide by

| Source (type) | Period of data | Sample | Reply rate | Notes |
|---|---|---|---|---|
| Belkins (agency/vendor) — [belkins.io/blog/cold-email-response-rates](https://belkins.io/blog/cold-email-response-rates) | 2025 campaigns, published 2026 | 7,530,489 emails, 34,393 replies | **0.45% per email sent** | Strictest denominator: every email, auto-replies and bounces excluded. Industry range: banking 0.18% to food & beverage 3.47%. **Legal about 0.56%**, grouped with construction, financial services and healthcare at 0.56–0.60% ([somethinginc.com summary](https://somethinginc.com/blog/cold-email-response-rates-2026-data/), [modernleads.io](https://modernleads.io/blog/cold-email-reply-rate-by-industry-2026)) |
| Smartlead (vendor) — [smartlead.ai/benchmarks](https://www.smartlead.ai/benchmarks) | "State of Cold Email 2026" | 850M+ emails | **Median 0.74%** (135 contacts per reply); bottom 25% 0.37%; top 10% 2.63%; top 5% 3.85% | Reply rate per step falls from 1.18% (email 1) to 0.33% (email 7) |
| Woodpecker (vendor) — [woodpecker.co/cold-email-benchmark](https://woodpecker.co/cold-email-benchmark/) | undated tool, cited 2025 | 56,614 campaigns | **Median 1.5%** | Its blog also repeats the 3.43% Instantly mean ([woodpecker.co/blog/sales-email-statistics](https://woodpecker.co/blog/sales-email-statistics/)) |
| Instantly (vendor) — [instantly.ai/cold-email-benchmark-report-2026](https://instantly.ai/cold-email-benchmark-report-2026) | 2025 sending, published 2026 | "billions of interactions" (no sampling method published) | **Mean 3.43%**; top quartile 5.5%; top 10% ≥10.7% | 58% of replies come from email 1, 42% from follow-ups. A **mean** pulled up by a small number of high performers. Lemlist repeats these figures rather than publishing its own ([lemlist.com/blog/cold-email-benchmarks](https://www.lemlist.com/blog/cold-email-benchmarks)) |
| Hunter (vendor) — [hunter.io/the-state-of-cold-email-2025](https://hunter.io/the-state-of-cold-email-2025) | 2025 | ~31M emails | **4.5% per sequence/recipient** (2024: 4.1%) | Campaigns sent to 21–50 recipients: 6.2%. Campaigns to 500+: 2.4% ([reply.io summary](https://reply.io/blog/how-to-improve-your-email-response-rate/)) |
| Mailshake survey — [PDF](https://assets.mailshake.com/wp-content/uploads/2025/04/16091740/Cold-Email-Report-2025-Mailshake.pdf) | survey, Apr 2025 | 508 senders | Most common range 1–4%; most below 5% | Self-reported |
| SmartReach (vendor) — [PDF](https://smartreach.io/reports/state-of-cold-email/the-state-of-cold-email-2026.pdf) | 2026 report | 40M+ emails | about 3.4%, down from about 5% (2025) | Positive reply: average 1–3%, good 3–5%, elite 5%+ |

**Skeptical read:** the defensible "typical" figure for a new sender to a cold, net-new list is **about 0.7–1.5% of prospects reply at all**. The 3.4–4.5% means come from tool platforms whose users include warm lists, small hand-picked lists and re-engagement sends. Hunter's own data shows reply rates fall as list size grows (6.2% at 21–50 recipients, 2.4% at 500+). A volume-driven solo operator will land near the large-list figures.

### 2.2 Positive replies and meetings

- **Positive share of replies:** LeadGrow reports 12.53% of its own replies are positive ([leadgrow.ai](https://www.leadgrow.ai/blog/cold-email-response-rate-benchmarks), 2026, vendor). RevSculpt reports 15.3% ([revsculpt.com](https://revsculpt.com/articles/cold-email-benchmarks-2026), 2026, vendor). Apollo sets "40%+ of replies" as an average-tier target, but gives no dataset ([apollo.io](https://www.apollo.io/insights/what-is-a-good-benchmark-for-reply-rates-in-cold-outreach)). Many replies are "not interested", "remove me" or referrals to someone else.
- **Positive replies per 1,000 emails:** RevSculpt reports 4.9 across its campaigns, ranging 3.3–22.4 (2026, vendor). This is the only stated per-volume figure found.
- **Positive reply → meeting:** Cleverly's target is 40–60% ([cleverly.co](https://www.cleverly.co/blog/cold-email-statistics), Apr 2026, vendor target, not measured).
- **Meetings per 100 emails:** Cleverly claims 1–3 for well-targeted campaigns and 5–8 for "elite" campaigns. These are lead-generation agency marketing figures, and they are inconsistent with Belkins' 0.45% total reply rate. Other vendor pages give about 0.8–1% ([search summary of thedigitalbloom.com, levelupleads.io](https://thedigitalbloom.com/learn/cold-outbound-reply-rate-benchmarks/)). Martal cites Focus Digital's figure of a 0.2% email-to-deal conversion, about 1 deal per 500 emails ([martal.ca](https://martal.ca/blog/b2b-cold-email-statistics/), 2026).
- **Lead-generation agencies' own claims:** Martal says agencies like it reach 6–10% positive response ([martal.ca/cold-email-metrics](https://martal.ca/cold-email-metrics)). That is self-promotion. Ignore it for a beginner.
- **Gong Labs** ([gong.io](https://www.gong.io/resources/labs/does-cold-email-even-work-any-more-heres-what-the-data-says/), vendor with a large dataset of 28M–85M emails across articles):
  - C-level executives are about 30% less likely to reply (Jan 2026).
  - Top reps get 4.2x the replies and book 8x the meetings of the average rep.
  - Calls alongside email nearly double email replies, 3.44% vs 1.81% (Jul 2024).
  - Asking for "thoughts" raises replies but cuts meetings by about 20%.
  - Implication for the simulation: **variance between operators is large**, so model operator skill as a multiplier of about ×0.5 to ×4.

### 2.3 Deliverability rule changes (hard constraints, primary sources)

- **Google and Yahoo, enforced from 2024-02-01:**
  - SPF and DKIM required, plus DMARC (at least p=none) for bulk senders.
  - One-click unsubscribe required for bulk senders.
  - Spam complaints kept below 0.10% in Postmaster Tools and never at 0.30% or above.
  - The bulk threshold is about 5,000 messages/day to Gmail. Yahoo gives no number.
  - Sources: [martech.org](https://martech.org/new-rules-for-bulk-email-senders-from-google-yahoo-what-you-need-to-know/), [Mailgun](https://mailgun.com/resources/research/yahoogle-bulk-senders), [Close help](https://help.close.com/technical-support/email-deliverability/requirements-for-bulk-email-senders).
  - Google considers mitigation only after 7 consecutive days below 0.3%. Non-compliant mail gets temporary errors or filtering.
- **Microsoft Outlook (consumer domains), from 2025-05-05:**
  - Domains sending more than 5,000/day must pass SPF and DKIM and have DMARC p=none or stricter, aligned.
  - Non-compliant mail goes to Junk first, with possible rejection later ([Microsoft Tech Community](https://techcommunity.microsoft.com/blog/outlook/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730), updated Apr 2025).
- **Practical effect on the simulation:**
  - A solo sender stays far below 5,000/day, but the authentication and complaint-rate norms still drive inbox placement.
  - Volume is capped per mailbox in practice. Sending capacity is roughly (number of warmed secondary-domain inboxes) × (daily cap per inbox).
  - The industry convention of about 30–50/day per inbox is unverified (see Not verified list).
  - Inbox placement: one vendor claims about 89% for compliant senders ([PowerDMARC](https://powerdmarc.com/ko/bulk-email-sender-requirements), no methodology). No independent 2025–26 cold-email inbox-placement study was found.
- **Mailgun survey:** only 23% of senders reported deliverability problems after Google and Yahoo enforcement began. That figure is not about cold email.

### 2.4 Legal / professional services specifics

- Belkins 2025 puts legal at roughly 0.56% per email, which is slightly **above** the 0.45% all-industry figure ([secondary](https://somethinginc.com/blog/cold-email-response-rates-2026-data/)).
- Snov.io claims legal services have the highest response rate, "up to 10%", attributed to Belkins ([snov.io](https://snov.io/blog/cold-email-statistics/)). This conflicts with Belkins' own 2025 numbers. **Treat it as an outdated or mis-cited figure.**
- Apollo Technical lists 2–4% for legal and professional services, with no source ([apollotechnical.com](https://apollotechnical.com/51-cold-email-statistics-that-matter/)).
- Vendor targets for law-firm outreach: 1–3% positive reply in the first 60 days, 3–5% for firms with 5–50 lawyers ([moderninbound.com](https://moderninbound.com/blog/cold-email-for-law-firms), vendor, unverified).
- Personal-injury and DUI niches: a vendor page states that no published study measures cold email to these practice areas ([webtonic.io](https://www.webtonic.io/blog/personal-injury-law-cold-email-outbound-statistics)).
- **Buyer readiness (Clio 2025 Legal Trends for Solo and Small Firms, [clio.com](https://www.clio.com/about/press/legal-trends-solo-small-law-firms-2025/)):**
  - 71–72% of solos and 67–75% of small firms use AI "in some capacity". Figures differ across Clio pages.
  - Only **8% of solos and 4% of small firms** have adopted AI widely or universally.
  - Solos spend about 1% of expenses on software, small firms about 2% ([clio.com highlights](https://www.clio.com/blog/solo-small-law-firms-highlights-2025-legal-trends/)).
- **Budget ceiling (ABA 2024 Solo & Small Firm TechReport, [americanbar.org](https://www.americanbar.org/groups/law_practice/resources/tech-report/2024/2024-solo-and-small-firm-techreport/)):**
  - Solos report spending under $3,000/yr on software. Firms of 2–9 lawyers report $10,000–20,000/yr.
  - Only 41% of solos and 55% of small firms budget for technology at all.
  - Average firm technology spend is $13,991 (2024).
  - **Implication:** a $12–24K/yr retainer is several times a solo's entire software spend and comparable to a 2–9-lawyer firm's whole budget. Realistic buyers are firms with about 5 or more lawyers, or practices where clear revenue gains justify the cost. This should cut the addressable list and the close rate in the model.

---

## 3. LinkedIn outreach (2025–2026)

| Source (type) | Data period | Sample | Acceptance | Reply | Meetings |
|---|---|---|---|---|---|
| Expandi (vendor) — [expandi.io](https://expandi.io/blog/linkedin-outreach-benchmarks-2026/) | May 2025–Apr 2026 | 13.2M requests | **28.5%** (by industry: 17.5% to 40.1%) | 10.4% of messages; 3.0% reply to the connection note; note replies fell from 3.5% to 2.2% over the year | — |
| Belkins + Expandi (vendor) — [belkins.io](https://belkins.io/blog/linkedin-outreach-study) | Jan–Dec 2025 | 14,077 own records + 15.1M Expandi contacts | about 26% overall. With a note: 25.3%; without: 27.6% | With a note: 8.2%; without: 5.3%. C-level 7.0%, HR 10.9%. All InMail replies came from the first message (6.38%) | not found |
| HeyReach (vendor) — [heyreach.io](https://www.heyreach.io/blog/linkedin-outreach-benchmark-report-2026) | 2026 report | 96,051 campaigns | about **21%** typical | 18% median among accepted connections | — |
| Reachium (vendor) — [reachium.io](https://www.reachium.io/research/the-reply-rate-collapse) | 2025 vs 2026 sends | n/a | stable | Accepted connections who reply: 32.2% → 22.0% | — |
| SmartReach (vendor) — [PDF](https://smartreach.io/reports/state-of-linkedin-outreach/the-state-of-linkedin-outreach-2026.pdf) | 2026 | n/a | — | about 12 positive replies per 1,000 invites | **about 3–4 per 1,000 invites** (1.3% of accepted). Stated as a floor because many meetings are booked off-platform |
| PhantomBuster survey — [PDF](https://phantombuster.com/blog/wp-content/uploads/2025/11/The-State-of-Sales-on-LinkedIn-for-2026-PhantomBuster-Report-December-2025.pdf) | Dec 2025 | sellers survey | — | — | about 5 meetings/month per seller via LinkedIn; 30% send 100+ requests/week |

- **Weekly cap:** about 100 connection requests/week is the consensus, but it is not an official LinkedIn figure ([phantombuster.com](https://phantombuster.com/blog/social-selling/linkedin-connection-request-limit/)). Some vendors say the cap is dynamic and depends on acceptance rate.
  - At 100/week and the typical 0.35 meetings per 100 requests, LinkedIn produces about **1.5 meetings/month per account**.
  - That makes LinkedIn **supply-capped**, not effort-capped.
- **InMail:** vendor figures say 10–25%, while Belkins measured 6.38% (2025). Sales Navigator includes 50 InMail credits/month.
- **Trend:** reply rates are falling year on year (Expandi −37% relative on note replies; Reachium −32% relative on post-accept replies) while acceptance holds. Model a **declining channel yield** over 2025–2027.
- **Automation risk:** tools that automate LinkedIn breach its user agreement. Account restrictions are a real tail risk with no published rates.

---

## 4. Sales funnel and cycle length

- **Show rate for cold-booked meetings:**
  - The most-cited figure is about 80% show / 20% no-show. It traces to a single data lineage (Operatix, repeated by Chili Piper) and covers outbound SDR meetings generally ([moderninbound.com](https://moderninbound.com/blog/cold-email-meeting-show-rate-2026)).
  - SalesHive puts cold-booked demo no-shows at 25–35% ([saleshive.com](https://saleshive.com/blog/how-to-reduce-b2b-meeting-no-shows), 2025). Focus Digital puts it at 35–45% ([focus-digital.co](https://focus-digital.co/average-no-show-rate-for-booked-sales-meetings-by-booking-channel/)).
- **Proposal close rates:**
  - Proposify State of Proposals 2025: 36% across 902,305 proposals on its platform, against a cited all-industry average of 20% ([PDF](https://www.proposify.com/hubfs/State%20of%20Proposals%202025/The%20State%20of%20Proposals%202025.pdf)).
  - Proposify 2026: 34% across 742,137 proposals ([proposify.com](https://www.proposify.com/state-of-proposals-2026)).
  - Proposify's legal-services proposals close in about 1.2 days from first open. That measures the end of the cycle, not the whole cycle.
  - Survivorship bias: these are proposals sent by paying users of a proposal tool, after qualification.
  - Agency-specific: Pitchsite claims a 43% average agency win rate with no source ([pitchsite.io](https://pitchsite.io/guides/agency-proposal-benchmarks-2026)). AgencyAnalytics' survey of 494 agency staff found 47% report pitch win rates of 50% or lower (self-reported).
- **Discovery → proposal:** no credible public data. The 30/50/70% in the table is an assumption.
- **Meeting → client, planning model:** Revenueflow models 1,000 emails → 2% meetings → about 20 calls → 4–7 clients at "typical agency close rates of 20–35%" ([revenueflow.com](https://www.revenueflow.com/blog/agency-cold-email-benchmarks)). This is a **planning assumption**, and the 2% meeting rate is about 8x this file's typical figure.
- **Win rates (secondary, HubSpot-attributed, 2024):** average B2B about 20–21%; deals under $25K about 30%; professional services 28% win rate with a 51-day cycle ([zeliq.com](https://www.zeliq.com/blog/sales-cycle), [prospeo.io](https://prospeo.io/s/sales-cycle-length), unverified against the primary report).
- **Cycle length:**
  - SMB deals under $15K ACV: 14–30 days; one dataset median about 22 days; another, with a $5K threshold, about 40 days ([optif.ai](https://optif.ai/learn/questions/deal-cycle-length-by-industry/), vendor).
  - Ebsta/Pavilion 2025: about 91 days for new business, mostly larger deals (secondary).
- **Law firms:**
  - No dataset on small-firm cycle length was found.
  - Big Law cycles run 6–18 months (vendor), with one founder reporting 12 months ([saashero.net](https://saashero.net/strategy/how-to-market-legaltech-lawfirms/), [artificiallawyer.com](https://www.artificiallawyer.com/2022/12/08/how-to-sell-legal-tech-to-big-law-in-30-days/)).
  - Buying is spread across partners and staff. In ABA 2020 data, 41% of lawyers said staff feedback is "very influential" ([law.com](https://www.law.com/2020/10/22/law-firm-staffers-can-make-or-break-legal-tech-deals/)).
  - Small firms tend to buy self-serve, subscription software rather than high-touch services ([Sacra on Lexroom/Clio](https://sacra.com/chat/h/9cff1226-184b-4c96-af39-1ca46821e965/)). That model competes directly with done-for-you services.
  - **Assumption:** 30–60 days from first call to signature for a 2–20-lawyer firm, with a long tail to 120+ days.
- **Where agencies actually get clients:**
  - SparkToro State of Digital Agencies 2024: about 66% name client referrals as their top source, about 13% partner referrals and **about 6% outbound** ([sparktoro.com](https://sparktoro.com/blog/the-state-of-digital-agencies-in-2024-client-referrals-drive-agency-new-business-but-is-it-enough-and-are-sales-pipelines-a-cause-for-concern)). Referrals were again the top driver in 2025 ([sparktoro.com](https://sparktoro.com/blog/digital-agency-new-business-still-a-concern-referrals-still-rule-for-lead-gen-and-are-sales-pipelines-finally-recovering/)).
  - 2025 pipeline health (secondary): only 14% of agencies call their pipeline "very healthy" and 32% "not good".
  - **Implication:** a business that depends entirely on cold outreach is working against what most agencies find works best.

---

## 5. Retainer economics

### 5.1 Churn and client lifetime (wide disagreement)

| Source | Date | Measure | Value |
|---|---|---|---|
| Focus Digital — [focus-digital.co](https://focus-digital.co/average-marketing-agency-churn/) | 2026 update (figures revised from an earlier version) | Retainer agencies | 2.47%/mo; 25.9%/yr; 40.4-month lifetime |
| Focus Digital | 2026 | SEO services | 6.84%/mo; 57.3%/yr; 14.6-month lifetime |
| Focus Digital | 2026 | Agencies with 1–10 employees | 44.3%/yr churn (about 4.8%/mo) |
| Focus Digital | 2026 | Full-service vs PPC | about 25%/yr vs 49%/yr |
| Focus Digital (earlier version) | 2025 | Retainer vs project lifetime | 56 vs 24 months, later revised to 40.4 vs 14.9 |
| FirstPage Sage — [firstpagesage.com](https://firstpagesage.com/seo-blog/average-customer-retention-rate-for-marketing-agencies/) | about Sep 2026 | 1–10-employee agencies | 88.4% monthly retention (11.6% churn); 22.8% of clients kept after 12 months; 8.6-month lifetime |
| Shout Digital (agency blog) | n/a | "Typical" relationship | 12–18 months, no data |

- Both main sources sell marketing services and do not publish their methods. **The small-agency figures (FirstPage Sage 8.6 months; Focus Digital 1–10 employees about 4.8%/mo) fit a solo operator better than the all-agency 40-month figure.**
- SMB SaaS monthly churn of 3–7% is widely quoted ([stealthagents.com](https://stealthagents.com/research/saas-churn-rate-statistics-2026)) but **not verified** against ChartMogul or Recurly primaries. ChartMogul's 2025 data does show sub-$50/mo products retain 20+ points worse ([chartmogul.com](https://chartmogul.com/saas-metrics/customer-churn/)).
- Churn drivers specific to AI automation: once built, workflows can look "done", so clients question paying monthly. One community post describes a client paying for "maintenance" on a workflow untouched for 11 months, then moving to a cheaper provider ([Skool post](https://chat.skool.com/ai-automation-society/found-a-client-paying-12kmonth-to-an-agency-for-ongoing-maintenance-the-workflow-hadnt-been-touched-in-11-months-took-over-for-600month), anecdote). Expect **price pressure toward $150–900/mo maintenance tiers**: Upwork and Contra listings for n8n monitoring are priced at $150/$450/$900 ([upwork.com](https://www.upwork.com/services/product/development-it-monthly-monitoring-and-maintenance-for-your-n8n-automations-2072877761663413016)).

### 5.2 Prices and setup fees (vendor guides only; no survey exists)

- One 2026 guide explicitly states that no credible primary source splits AI agency pricing into retainer and project figures ([frenchydigital.com](https://frenchydigital.com/blog/ai-automation-agency-pricing-2026)).
- **Small-business retainers:** $500–1,500/mo. Mid-market $1,500–4,000/mo. Enterprise $3,000–8,000+/mo ([taskip.net](https://taskip.net/ai-automation-agency-pricing/), [cloudmotiv.ai](https://cloudmotiv.ai/ai-automation-agency-pricing-usa), 2026).
- **Setup:** $1,500–5,000 is typical for small businesses. Guides also give $2,000–12,000 and $2,500–15,000 per workflow ([digitalagencynetwork.com](https://digitalagencynetwork.com/ai-automation-pricing/)).
- **Marketing agency comparison:** $5,000–9,000 per client per month for mostly larger clients (secondary, [shno.co](https://www.shno.co/marketing-statistics/agency-growth-statistics)).
- **Margins (Promethean Research 2026, survey of 2025):** average after-tax net margin about 13%; firms under 10 people about 19%; revenue growth about 7.5% ([secondary via swydo.com](https://swydo.com/blog/agency-profitability/)).

---

## 6. Outcomes for new solo agencies and freelancers

No study tracks a cohort of new AI automation agencies. The closest data:

- **MBO Partners, State of Independence 2025:** about 5.6M of about 72.9M US independents earned over $100K in 2025 (about 7.5%). The count is up about 19% from 2024 ([secondary summaries](https://colorlib.com/wp/freelance-statistics/), primary not opened).
  - About $8.3K/month gross is roughly the "$10K MRR" level of this simulation.
  - The base includes occasional and part-time independents. For full-time freelancers the share is higher: an unverified Upwork-attributed figure says about 15%.
- **Upwork Future Workforce Index 2025:** median $85,000 for full-time skilled freelancers and $40,000 for side freelancers ([upwork.com](https://www.upwork.com/resources/how-much-do-freelancers-make)). This counts **survivors** who identify as full-time, not people who started and quit.
- **The Admin Bar WordPress Professionals Survey, Apr 2025** (1,233 respondents, mostly established freelancers and small agencies; [rocket.net summary](https://rocket.net/blog/expand-agency-services-to-retain-clients-with-admin-bar-insights/)):
  - **21.8% have under $500 in monthly recurring revenue.**
  - **Only 6.3% have over $20,000/month recurring.**
  - Its 2022 edition: 40.7% had under $50K total annual revenue ([theadminbar.com/2022-survey](https://theadminbar.com/2022-survey/)).
- **AI automation agency communities (flag: hype):**
  - No published income survey exists. One creator (Nate Herk's AI Automation Society) was collecting self-reported revenue with a $50 prize draw, and no results were found ([aifunnelinsider.com](https://aifunnelinsider.com/ai-automation-society-plus-skool-review/)).
  - A reviewer notes most members are "still learning, not yet closing". A cited Reddit critique says many AAA owners moved to selling courses because that pays better.
  - One analysis estimates a leading educator earns about $330K/month from the course versus about $160K/month from agencies (unaudited) ([meikuio.com / aifunnelinsider.com](https://aifunnelinsider.com/ai-automation-society-plus-skool-review/)).
  - A July 2026 opinion piece is titled "AI automation agencies charge $5K a client; few get five" ([medium.com](https://medium.com/@automation.labs/ai-automation-agencies-charge-5k-a-client-few-get-five-f0e9ad0b5dde)).
  - **Income screenshots and "$10K/month in 90 days" claims in these communities come from people selling courses and are survivor-selected. Do not use them as base rates.**
- **Regulatory signal:** the FTC's "Operation AI Comply" (2024-09-25) brought actions against AI "business opportunity" schemes that promised $10K/month from AI-powered stores. One of them, FBA Machine, is alleged to have cost consumers over $15.9M ([ftc.gov](https://www.ftc.gov/news-events/news/press-releases/2024/09/ftc-announces-crackdown-deceptive-ai-claims-schemes)). This is evidence that income claims in this space are a known source of deception.
- **Anecdotes on time to $10K/month** ([indiehackers.com](https://www.indiehackers.com/post/0-to-10k-mrr-in-12-months-3-things-that-actually-moved-the-needle-for-my-design-agency-7a98c3577f), [skool.com](https://www.skool.com/synthesizers/how-i-survived-and-achieved-my-first-10k-month)): from 11–12 months to 9 years. A selected sample of successes.
- **Base survival:** BLS shows the largest drop in survival happens in year 1. The 2013 cohort lost 20.4 percentage points in its first year ([bls.gov](https://www.bls.gov/opub/ted/2024/34-7-percent-of-business-establishments-born-in-2013-were-still-operating-in-2023.htm)). LendingTree reports 22.1% of new businesses failed within a year for Mar 2024–Mar 2025 ([lendingtree.com](https://www.lendingtree.com/business/small/failure-rate/)). These counts cover registered establishments. Solo agencies that quietly stop are not counted, so true attrition is likely higher.
- **How the outcome rows (5a–5c) were set:** no source measures them directly. They were set so that the typical funnel above, run at a feasible solo outreach volume, lands in a range consistent with Admin Bar's 6.3% above $20K MRR and MBO's 7.5% above $100K/yr. Validate them by running the simulation, not by citing them.

---

## 7. Capacity

- **Databox agency survey:** almost 70% of agencies say account managers handle fewer than 10 clients each, and more than 10% handle 15+ ([databox.com/how-many-accounts](https://databox.com/how-many-accounts), undated, about 2023).
- **AI automation, vendor blog (Ciela, 2026-03-27):** 4–8 hours/month per retainer client for maintenance, reporting and communication, and 12–15 for complex multi-system clients. Most solo owners can sustainably handle 8–12 retainer clients ([ciela.ai](https://www.ciela.ai/blogs/how-to-manage-multiple-ai-automation-clients-without-burnout)). This is a single vendor source.
- **Heavier marketing-style retainers** run about 40+ hours/month per client, giving a cap of 2–3 clients ([shopify.com partners](https://www.shopify.com/partners/blog/working-on-retainer-for-web-designers), [copyblogger.com](https://copyblogger.com/freelance-retainer/)).
- **Client reporting** alone takes 3–5 hours per client per month (vendor).
- **Model guidance:**
  - Capacity = (available hours − selling hours − setup-build hours for new clients) ÷ maintenance hours per client.
  - Each new client's setup work (assumption: 20–60 hours) competes with outreach in the same month. This creates a natural growth limit even before the client cap is reached.

---

## 8. Not verified (do not treat as data)

1. Instantly's 3.43% / 5.5% / 10.7% reply-rate tiers: no sampling method, period or "reply" definition published. Read only through search excerpts.
2. Hunter's 30% open rate and 3.6% bounce rate: from secondary write-ups. Only the 4.5% reply rate was seen attributed to Hunter's own page.
3. Belkins' legal-industry reply rate of about 0.56%: from secondary summaries. The exact legal-only number was not seen.
4. Snov.io's claim that legal services have the highest reply rate, "up to 10%": conflicts with Belkins 2025.
5. Cleverly's "1–3 meetings per 100 emails" and "40–60% positive-to-meeting": vendor targets.
6. Focus Digital's "1 deal per 500 emails" (0.2%): method not published, not specific to service retainers.
7. Focus Digital and FirstPage Sage churn and lifetime figures: undisclosed methods, and Focus Digital revised its numbers between versions.
8. The "3–7% monthly churn for SMB SaaS" range: secondary sites only.
9. The LinkedIn ~100 requests/week cap: not published by LinkedIn.
10. The 30–50 cold emails/day per inbox sending norm: practitioner convention with no measured basis found.
11. The 89% inbox placement for compliant senders (PowerDMARC): no method.
12. HubSpot-attributed win rates (20–21% overall, 30% for deals under $25K, professional services 28% / 51 days): secondary only.
13. The Ebsta/Pavilion 91-day new-business cycle: secondary chart only.
14. The 15% share of US full-time freelancers above $100K (attributed to Upwork Freelance Forward): unconfirmed.
15. AI automation agency pricing ($500–1,500/mo small-business retainers, $1,500–5,000 setup): vendor guides, no survey.
16. The "8–12 clients per solo AAA operator" and "4–8 hours/month maintenance" figures: one vendor blog.
17. Nick Saraev course vs agency revenue (~$330K vs ~$160K/month), Nate Herk's "$1M/yr agency": self-reported or estimated, unaudited.
18. Discovery-call → proposal conversion: no source found. The table value is an assumption.
19. Small law firm sales-cycle length: no source found. The table value is an assumption.
20. Share of new solo agencies reaching $5K / $10K / $15K MRR, and how fast: no source found. The table values are assumptions.
21. The SparkToro "6% outbound as top source" figure is from 2024. The 2025 outbound share was not found.
22. Clio AI-adoption percentages differ across Clio's own pages (71–75%), so the exact value is uncertain.
