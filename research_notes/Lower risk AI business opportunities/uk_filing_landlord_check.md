# Deep competitor and demand check: UK software-only accounts filing (A) and England landlord register / compliance (B)

Research date: 30 November 2026. Method note: page fetching was blocked in this session for non-allowlisted hosts (lanop.co.uk and insights.devonshires.com failed DNS), so every finding below comes from search-result summaries, not full-page reads. Many sources are vendor marketing pages; these are flagged. GOV.UK pages appeared in results but were not opened in full. Every date in brackets is either the event date or the date the source reports.

## A1. Rules, dates and number of companies affected (Candidate A)

### Takeaway
Software-only accounts filing at Companies House starts 1 April 2028 (date pushed back from April 2027, confirmed 9 June 2026); HMRC's free joint CATO service already closed on 31 March 2026. The planned abolition of abridged accounts and the mandatory micro/small P&L filing were paused on 23 October 2026, so the reform is now mainly about filing channel, not extra disclosure. The register holds 5.48M companies (31 March 2026); roughly 0.56M are dormant and about a third of active companies file micro-entity accounts.

### Cited Findings
- All accounts filed on or after 1 April 2028 must go through commercial software in iXBRL; web and paper routes close for accounts; date moved from April 2027, confirmed 9 June 2026; reported as no transition period, including revised accounts — [SPA](https://spa.org.uk/companies-house-accounts-filing-changes-april-2028/); [Taxley](https://taxley.co.uk/guides/companies-house-software-only-accounts-filing-2028); [Lanop](https://lanop.co.uk/news/companies-house-software-only-accounts-filing-2028/) (vendor/adviser summaries; GOV.UK not opened)
- Xero says Companies House confirmed the April 2028 timetable applies to self-filers and agents alike, and that one measure was paused — [Xero guide](https://www.xero.com/uk/accountant-bookkeeper-guides/company-accounts-filing-requirement-changes/)
- 23 October 2026: Companies House paused the requirement for small and micro companies to file a P&L from April 2028; abridged and filleted accounts remain available, but must still be filed by software — [Cherry Money](https://cherrymoney.co.uk/en-gb/blog/accounting-bookkeeping/companies-house-2028-profit-loss-filing-pause); [Innate Audit](https://innateaudit.com/guides/directors/abridged-accounts); [TinyTax](https://tinytax.co.uk/guides/companies-house-software-filing). Conflict: older pages (about 90 to 160 days old at time of search) still say abridged accounts end in 2028, e.g. [Golden Tree](https://www.goldentreeconsulting.co.uk/blog/companies-house-accounts-changes-2028-guide/). Treat the 23 Oct 2026 pause as the current position, pending a GOV.UK check.
- Dormant companies are included in software-only filing — [Taxley](https://taxley.co.uk/guides/companies-house-software-only-accounts-filing-2028); [DormantFile](https://dormantfile.co.uk/guides/webfiling-closing-for-accounts-2028). One guide claims dormant companies can keep a simple online form (conflict, likely outdated) — [tinytax search summary](https://tinytax.co.uk/guides/companies-house-software-filing)
- Confirmation statements and director changes stay on WebFiling; only accounts move to software — [TinyTax](https://tinytax.co.uk/guides/companies-house-webfiling-closure-timeline)
- HMRC/Companies House joint Company Accounts and Tax Online (CATO) closed 31 March 2026; from 1 April 2026 commercial software is required for CT600 returns (paper only with a reasonable excuse or for Welsh-language filing) — [GOV.UK closure guidance](https://www.gov.uk/guidance/closure-of-the-service-to-file-your-company-accounts-and-tax-return); [GOV.UK news](https://www.gov.uk/government/news/the-online-accounts-and-company-tax-return-service-is-closing); [ATT](https://www.att.org.uk/technical/news/online-company-accounts-and-tax-filing-service-close)
- Register size 5.48M at 31 March 2026 (5.43M a year earlier) — [Companies House annual report 2025-26](https://www.gov.uk/government/publications/companies-house-annual-report-and-accounts-2025-to-2026/companies-house-annual-report-and-accounts-2025-to-2026)
- At 1 Oct 2026, 32.4% of active companies last filed micro-entity accounts; 559,853 (10.8%) last filed dormant accounts; 26.0% had not filed yet (third-party data site, unverified) — [Global Mindset data](https://data.globalmindsetmarketing.co.uk/glossary/accounts-categories)
- 7 to 24 Oct 2026 sample: 149,407 accounts filings, of which 71,068 micro-entity, 53,847 FRS 102, 23,813 dormant (scraper, 18-day window, not annualisable) — [Apify](https://apify.com/j0401/uk-company-accounts)
- Micro-entity thresholds (2 of 3) for years from 6 April 2025: turnover up to £1M, balance sheet up to £500k, up to 10 employees — [Rapid Formations / search summary](https://www.rapidformations.co.uk/blog/micro-entity-accounts/)
- Electronic filing share: 88.4% of annual accounts were filed electronically in 2020/21 — [ICAEW](https://icaew.com/insights/viewpoints-on-the-news/2021/sep-2021/annual-accounts-filing-companies-house-pushes-for-digital-delivery); Companies House said in Feb 2023 that most accounts are filed by software, with only a small number on paper — [Companies House blog](https://companieshouse.blog.gov.uk/2023/02/10/changes-to-accounts-part-1-moving-to-software-only-filing/)

### Inferences
- The truly "forced to change" population is companies that today self-file via WebFiling or paper, not the whole 5.48M register. Most filings already go through software (largely accountants). A plausible order of magnitude is several hundred thousand to around 1M self-filers per year (mostly dormant and very small micro companies), but this is my estimate, not a sourced figure.
- The 23 Oct 2026 pause removes the biggest "new work" driver (preparing a P&L for filing). What remains is a channel switch plus iXBRL tagging, which is a commodity task.
- The CT600 part of the pain has already landed (April 2026), so early movers have had 8+ months to capture it.

### Gaps
- No primary figure for how many accounts are filed via WebFiling or paper today. The Companies House management information dataset (Apr 2025 to Mar 2026) tracks "percentage of documents filed electronically" but the figure was not reachable — [GOV.UK dataset](https://www.gov.uk/government/statistical-data-sets/companies-house-management-information-april-2025-to-march-2026)
- GOV.UK text of the 9 June 2026 and 23 October 2026 announcements was not read directly.
- The Companies House identity verification and other ECCTA filing changes were not researched here.

## A2. Competitors and prices (Candidate A)

### Takeaway
The space is already crowded and price-collapsed: at least 20 low-cost, many apparently new, self-file tools charge about £5 to £49 for dormant filings and about £10 to £45 for micro-entity accounts (often with CT600), while incumbents (Xero, FreeAgent, Inform Direct, TaxCalc, Clear Books) bundle it cheaply. At least two products already market themselves as AI-native for exactly this job. Well-funded AI accounting startups (Sumary $25M, Ravical $17M) target accounting firms, not self-filers.

### Cited Findings
Incumbents and established tools
- Xero: "company accounts and tax" add-on, file to Companies House and HMRC from inside Xero, £120 excl. VAT per year; base Ignite plan about £16/month; prices rising from 1 Sep 2026 — [Xero pricing](https://www.xero.com/uk/pricing); [Xero add-on page](https://www.xero.com/uk/accounting-software/company-accounts-and-tax/)
- FreeAgent: End of Year tool produces FRS 105 micro-entity final accounts plus CT600 and files to both Companies House and HMRC; not for companies limited by guarantee — [FreeAgent support](https://support.freeagent.com/hc/en-gb/articles/360021036779); [FreeAgent press](https://www.freeagent.com/company/press-room/corporation-tax-end-of-year-accounts/)
- Inform Direct: micro-entity accounts £45 + VAT (free for subscribers), dormant accounts £25, iXBRL tagged — [Inform Direct micro](https://www.informdirect.co.uk/features/company-accounts/micro-entity-accounts); [Inform Direct pricing](https://www.informdirect.co.uk/business-overview/pricing-updates/)
- Zoho Books advertises direct CT600 and Companies House filing on paid plans — [Zoho](https://www.zoho.com/uk/books/academy/taxes-and-compliance/key-tax-dates-2026-uk.html)
- QuickBooks reportedly does not generate iXBRL statutory accounts for direct filing (single source, may be outdated); Sage compatibility varies by tier; Crunch files accounts as part of its accountancy service — [Merranti](https://merrantiaccounting.com/preparing-for-digital-accounts-filing/); [Kaeltripton](https://www.kaeltripton.com/accounting-software-companies-house-filing-2028/)
- GOV.UK maintains a "find software" finder listing suppliers for micro-entity and dormant accounts — [GOV.UK micro-entity finder](https://www.gov.uk/software-company-accounts/y/unaudited/micro-entity); [GOV.UK dormant finder](https://www.gov.uk/software-company-accounts/y/unaudited/dormant)

Low-cost self-file tools (vendor claims, prices unverified)
- Tax Optimiser: dormant CT600 + accounts £5 + VAT; accounts production and CT £10 + VAT — [Tax Optimiser](https://www.taxoptimiser.co.uk/features/accounts-production)
- TinyTax: from £20/year; dormant £20 + VAT; files iXBRL dormant accounts to Companies House — [TinyTax](https://tinytax.co.uk/)
- Taxley: dormant nil CT600 + accounts £9.50; Companies House filing live since 28 Sep 2026 (vendor claim) — [Taxley](https://taxley.co.uk/guides/best-ct600-filing-software-uk)
- TaxCalc dormant £12.95; Clear Books Tax from £39/year; CT600Filing dormant £49 + VAT, generates FRS 105 accounts — [search summary](https://tinytax.co.uk/compare/best-companies-house-accounts-software-2027); [CT600Filing](https://www.ct600filing.co.uk/)
- TidyFilings dormant accounts £15 per filing — [TidyFilings](https://tidyfilings.co.uk/dormant-accounts)
- SimpleCompanyTax: from £10 + VAT/year; trading micro £25 + VAT — [SimpleCompanyTax](https://www.simplecompanytax.co.uk/)
- Other entrants seen in results: SmallTax, WeFile, DormantAccountsFiling.com, DormantFile, AccountsWebFiling, AAA WebFiling, SimpleFilings, Wenzo, Accountio, MicroEntityAccounts.co.uk, Runox CoSec — [SmallTax](https://www.hidbrain.com/smalltax/); [WeFile](https://wefile.co.uk/best-ct600-filing-software-2026); [DormantAccountsFiling](https://dormantaccountsfiling.com/); [AAA WebFiling](https://aaawebfiling.uk/accounts-filing); [AccountsWebFiling](https://accountswebfiling.co.uk/guide); [SimpleFilings](https://simplefilings.co.uk/guides/companies-house-software-only-accounts-filing-2028); [Runox](https://cosec.runox.ai/blog/uk-software-only-filing-2028-small-company-accounts)
- Managed low-cost filing service: Easy Digital Filing offers managed corporation tax filings — [Easy Digital Filing](https://easydigitalfiling.com/managed-corporation-tax-filings)

AI-native products already live
- OpenCT: "AI-native" CT600 software whose AI agent prepares CT600, iXBRL accounts and tax computation, aimed at SMEs up to £250k revenue — [OpenCT](https://www.openli.ai/p/openct.html)
- Annual Accounts UK: "AI-powered" micro-entity accounts from £39/year — [AnnualAccounts.uk](https://annualaccounts.uk/)
- Ayiza markets AI accounting software for UK businesses — [Ayiza](https://www.ayiza.com/)

Funded AI accounting startups (adjacent, firm-facing)
- Sumary (Copenhagen/London) $25M seed, announced 10 Nov 2026, customers include Deloitte, Grant Thornton, Baker Tilly — [The Next Web](https://thenextweb.com/news/sumary-25m-seed-ai-accounting)
- Ravical (London) $17M seed led by MMC, reported 29 Oct 2026, platform for accounting and tax firms — [Vestbee](https://www.vestbee.com/insights/articles/ravical-raises-17-m)

### Inferences
- Count of identifiable products serving self-filers of dormant/micro accounts: 25+ (incumbents plus small vendors). Many small vendors publish near-identical 2028 SEO guides, suggesting rapid, low-barrier entry (several look recently built).
- Price floor is £5 to £25 per year. An AI product adds value only on the "prepare accounts from bank data" step, which FreeAgent/Xero already do for their users via bank feeds, and which OpenCT/Annual Accounts UK already market with AI.
- Distribution is the moat, not the tech: NatWest-group banks bundle FreeAgent (as far as I know FreeAgent is free for NatWest/RBS/Ulster/Mettle business customers; not verified in this research), Xero is entrenched with accountants.

### Gaps
- Not checked in detail: Taxfiler, IRIS, CaseWare, BTCSoftware, Absolute Accounts, Capium, Nomi, Ember, Quantum, "Filing Wizard" (accountant-side tools; would add to density, not reduce it).
- No funding data found for OpenCT, Annual Accounts UK, TinyTax, Taxley or other small self-file vendors.
- FreeAgent bank-bundle pricing not confirmed by a source in this session.

## A3. Evidence of demand and pain (Candidate A)

### Takeaway
Demand is real but low-value: the forced switch affects mostly dormant and tiny micro companies whose willingness to pay is anchored by £5 to £50 software and whose alternative, an accountant, costs about £379 to £1,500. No forum evidence of unmet pain was found; the market response (dozens of cheap tools) suggests supply has caught up.

### Cited Findings
- Accountant fees for simple micro/dormant company year-end: £500 to £1,500; year-end accounts plus CT600 £600 to £1,800 (2026 guides, firm-authored) — [Sleek](https://sleek.com/uk/resources/how-much-does-an-accountant-cost/); [Accounts-OS](https://accounts-os.com/blog/limited-company-accountant-cost-uk)
- Fixed-price micro company CT600 + computation + iXBRL accounts: £379 + VAT — [UK Property Accountants](https://www.ukpropertyaccountants.co.uk/services/micro-company-accounts/)
- An AccountingWEB thread debates whether £135 + VAT for statutory accounts is expensive, showing low-end market rates — [AccountingWEB](https://www.accountingweb.co.uk/node/230109)
- Companies House filing of dormant accounts carries no Companies House fee; cost is the vendor's charge — [search summary of vendor pages](https://www.informdirect.co.uk/features/company-accounts/dormant-accounts/)

### Inferences
- Willingness to pay splits in two: self-filers (price-anchored at £0 to £50) and accountant users (£400+, but they already have an accountant whose software handles the switch). The AI play sits between, a "done-for-you for £50 to £150" niche, which Easy Digital Filing-type services and the AI products already occupy.

### Gaps
- No forum complaints about CATO closure or the 2028 switch were surfaced (search returned unrelated results). No survey on self-filer counts or willingness to pay.

## A4. Verdict on Candidate A

### Takeaway
Competitor density is high and rising; risk is high. Not recommended as a standalone business. Only a narrow wedge (for example, distribution through a formation agent, bank or accountant partner) could work, and that is a channel deal, not a product gap.

### Cited Findings
- 25+ products already offer software filing for dormant/micro accounts at £5 to £49, including at least two AI-branded products — see A2 sources ([Tax Optimiser](https://www.taxoptimiser.co.uk/features/accounts-production), [OpenCT](https://www.openli.ai/p/openct.html), [AnnualAccounts.uk](https://annualaccounts.uk/))
- P&L filing requirement paused and abridged accounts kept (23 Oct 2026), reducing the complexity an AI tool would solve — [Cherry Money](https://cherrymoney.co.uk/en-gb/blog/accounting-bookkeeping/companies-house-2028-profit-loss-filing-pause)

### Inferences
- Scorecard: competitor density 9/10; price compression severe; regulatory driver still real (16 months to deadline) but further policy reversals possible; differentiation via AI weak because bank-feed categorisation and FRS 105 templates are standard.
- If pursued at all: a B2B2C white-label for formation agents or neobanks, priced per filing, is the only angle not already crowded. Validate with 2 to 3 partner conversations before building.

### Gaps
- No primary count of self-filers, so TAM remains an estimate.

## B1. Timeline, obligations, fees, penalties, landlord numbers (Candidate B)

### Takeaway
The England "Register your rental property" (PRS Database) service opens 15 December 2026 in the West Midlands, rolling out region by region to a final deadline of 14 November 2027; fee £65 per property per year. Penalties up to £7,000 (initial) and £40,000 or prosecution (serious/repeat), plus loss of most possession grounds. The landlord count in the government impact assessment is about 2.3M; the 2.8M figure was not found in any source.

### Cited Findings
- Launch 15 Dec 2026 (West Midlands), regional rollout over 12 months; West Midlands deadline 14 March 2027; last region deadline 14 Nov 2027 — [Quartico](https://quartico.com/news/prs-database-landlord-registration/); [NRLA](https://www.nrla.org.uk/resources/renters-rights/landlord-database-register-your-rental-property-service); [Ramsdens](https://www.ramsdens.co.uk/the-new-landlord-database-who-must-register-when-and-how-much-will-it-cost/); [Mondaq](https://www.mondaq.com/the-prs-database-is-coming-what-landlords-and-investors-need-to-know/1845086)
- Fee £65 per property per year, renewed annually; first-year fee pro-rated (government examples £5.34 for 15 Dec 2026, £39.60 for 25 June 2027) — [CertNudge](https://certnudge.co.uk/blog/landlord-database-england-prs); [Foot Anstey](https://www.footanstey.com/our-insights/articles-news/renters-rights-act-2025-update-on-the-private-rented-sector-database/)
- Regulations status conflict: described as draft PRS Database Regulations 2026 (published 9 Sep 2026) vs approved by both Houses (Nov 2026) — [Foot Anstey](https://www.footanstey.com/our-insights/articles-news/renters-rights-act-2025-update-on-the-private-rented-sector-database/); [LLCR / search summary](https://www.llcr.uk/articles/best-landlord-compliance-software-2026-renters-rights-act-era.html)
- Registration via GOV.UK One Login, paper option available; required data includes property details (address, bedrooms, rental status), correspondence address, managing agent/superior landlord/freeholder contacts; agents can enter details on a landlord's behalf (agents must be in a redress scheme), landlord pays the fee — [GOV.UK landlord guidance](https://www.gov.uk/guidance/register-your-rental-property-service-guidance-for-landlords); [GOV.UK agent guidance](https://www.gov.uk/guidance/register-your-rental-property-service-guidance-for-letting-agents-and-property-managers); [Propertymark](https://www.propertymark.co.uk/resource/rental-property-register-new-guidance-sets-out-agents-role-and-28-day-deadlines.html)
- Penalties: civil penalty up to £7,000 for initial breach; up to £40,000 or prosecution for serious/repeat; possible rent repayment order up to two years' rent; no possession order while in breach except Ground 7A or Ground 14 — [Osbornes Law](https://osborneslaw.com/blog/prs-database-landlord-registration/); [AAI Property](https://aai-property.com/en/blog/prs-landlord-database-registration-guide)
- PRS Landlord Ombudsman: mandatory membership generally expected 2028; no confirmed commencement date as of late 2026 — [August](https://www.augustapp.com/blog/prs-landlord-ombudsman); [Landlord Ready](https://www.landlord-ready.com/blog/the-prs-landlord-ombudsman-what-landlords-must-do)
- Decent Homes Standard: government response and policy statement 28 Jan 2026; applies to private and social rented homes from 2035 (2037 option rejected); council enforcement, max fine £40,000 — [GOV.UK policy statement](https://www.gov.uk/government/consultations/consultation-on-a-reformed-decent-homes-standard-for-social-and-privately-rented-homes/outcome/the-new-decent-homes-standard-policy-statement); [NRLA](https://www.nrla.org.uk/news/decent-homes-standard-introduced-2035); [Mortgage Solutions, 29 Jan 2026](https://www.mortgagesolutions.co.uk/mortgage-news/2026/01/29/new-decent-homes-standard-to-apply-from-2035/)
- Landlord numbers: Renters' Rights Bill impact assessment uses about 2.3M landlords; no source for 2.8M found — [NRLA on impact assessments](https://www.nrla.org.uk/news/renters-rights-impact-assessments-will-figures-add-up); [Impact assessment PDF](https://assets.publishing.service.gov.uk/media/67405a2353373262c0d825c5/Renters__Rights_Bill_Impact_assessment.pdf)
- Just over 5M PRS dwellings in England; NRLA estimates database cost to the sector at least £327M/year; the impact assessment had assumed £28.58 per property for 3 years vs the £65/year now set — [Property118](https://www.property118.com/government-defends-65-fee-for-prs-database/); [NRLA](https://www.nrla.org.uk/rental-housing-database-a-multi-million-point-rip-off)
- EPLS 2024 (published 5 Dec 2024): nearly half of landlords own one property (21% of tenancies); 38% own 2 to 4 — [GOV.UK EPLS 2024](https://www.gov.uk/government/statistics/english-private-landlord-survey-2024-main-report/english-private-landlord-survey-2024-main-report); [Propertymark](https://propertymark.co.uk/resource/english-private-landlord-survey-sheds-light-on-prs-challenges.html)

### Inferences
- The register itself is a simple government form the landlord (or agent) completes; the £65 fee goes to government. There is little "work" for a third party beyond reminders and data assembly.
- The roughly 45% one-property landlords are price-sensitive and many use letting agents, who will register on their behalf as part of the service.
- Ombudsman (2028?) and Decent Homes (2035) are later, slower drivers.

### Gaps
- 2.8M landlord figure unverified; EPLS 2024 headline weighted estimate not retrieved.
- Whether the register will require gas safety, EICR or EPC certificates at registration was not confirmed (GOV.UK pages only partially surfaced).
- No public API for the PRS Database was found, so third-party "auto-registration" may not be possible.

## B2. Competitors and prices (Candidate B)

### Takeaway
Extremely crowded: 15+ landlord compliance apps already market PRS Database and Renters' Rights Act features at £0 to £39/month (some £5/property/month), alongside incumbents (Landlord Studio, Hammock, Arthur, Landlord Vision, Lendlord, Goodlord) and heavily funded AI-native lettings players (Dwelly $170M Series B, Lette $6.5M seed). "LetCompliance AI" was not found in results.

### Cited Findings
New RRA/PRS-focused compliance apps (vendor claims)
- ComplyLetUK: £29/property/month (monitoring incl. PRS Database registration) up to £249/property/month — [ComplyLetUK](https://complyletuk.co.uk/)
- RentDocs from £5/property/month; Vantage £8/month for up to 10 properties then £0.80 each; LLCR free tier, £19 and £39/month; RentersRightsAct.info £9.99/month for 1 to 3 properties; Landlord HQ £4.99/month per account; Landy £12.99/month unlimited properties; ComplyWithMe free app, £119/year paid — [RentDocs](https://rentdocs.co.uk/); [Vantage](https://vantage.rent/); [LLCR](https://www.llcr.uk/articles/what-llcr-does-complete-compliance-platform-uk-landlords.html); [RentersRightsAct.info](https://www.rentersrightsact.info/pricing); [Landlord HQ](https://www.landlordhq.uk/); [Landy](https://getlandy.co.uk/for-landlords); [ComplyWithMe](https://complywithme.co/)
- Further entrants seen: PRS Shield, Latch, CertNudge, Housefile, LetSafe UK, RentalReady UK, Landlord Ready, Landlord OS, August, Quartico — [PRS Shield](https://www.prs-shield.co.uk/); [Latch](https://www.uselatch.co.uk/blog/prs-database-landlord-registration); [CertNudge](https://certnudge.co.uk/blog/landlord-database-england-prs); [Housefile](https://www.housefile.app/blog/private-rented-sector-database-landlords); [August](https://www.augustapp.com/blog/private-rented-sector-database)
- A 28 Nov 2026 article covers a wave of Renters' Rights Act tools targeting landlord admin — [Faribai](https://faribai.com/2026/11/28/renters-rights-act-tools/)

Incumbents
- Landlord Studio free for first 3 units, paid from £12/month; Hammock from about £8/month and partners with Goodlord's Landlord Hub; Arthur Online about £62.50 to £70/month; Landlord Vision about £9.90 to £19.97/month (figures conflict, some from competitor pages) — [Landlord Studio](https://www.landlordstudio.com/best-landlord-software-for-uk); [August cost guide](https://intercom.help/august-fdb1e1d54834/en/articles/13976193-the-landlord-s-guide-to-property-management-software-costs-in-2026); [Capterra Arthur](https://www.capterra.com/p/145260/Arthur-Online/); [Goodlord](https://www.goodlord.com/landlord-solutions)
- Lendlord claims RRA duty tracking and a regional deadline tracker; Goodlord publishes PRS Database guidance for agents — [Lendlord](https://lendlord.io/blog/landlord-compliance-software-compared-mtd-finance/); [Goodlord blog](https://blog.goodlord.co/understanding-the-private-rented-sector-database)
- NRLA runs extensive Renters' Rights and database guidance for members — [NRLA](https://www.nrla.org.uk/resources/renters-rights)

Funded AI-native players
- Dwelly: $170M Series B led by EQT Growth (July 2026), buying UK lettings agencies and running them on its AI platform (including compliance); separately reported €79.3M (Feb 2026) — [The Next Web](https://thenextweb.com/news/dwelly-raises-170m-to-turn-uk-lettings-agencies-into-software); [EU Tech Future](https://eutechfuture.com/artificial-intelligence/dwelly-secures-e79-3m-funding-to-scale-ai-powered-rental-marketplace-across-the-uk/)
- Lette: $6.5M seed led by Peak (27 Oct 2026), AI agents for UK rental operators covering compliance, leasing, arrears — [Tech.eu](https://tech.eu/2026/10/27/lette-raises-65m-to-scale-ai-automation-for-uk-rental-operators)

### Inferences
- 25+ products compete for self-managing landlords; many are recent single-purpose RRA sites with near-identical SEO pages, mirroring Candidate A.
- Pricing has already collapsed to £5 to £13/month per account; the free government service plus free NRLA/agent guidance caps value.
- Agent-managed landlords are served by agent platforms (Goodlord, Alto, Arthur, Dwelly), closing that channel.

### Gaps
- LetCompliance AI, Alto and Howsy not found or not checked in this session.
- No public user counts for any new RRA compliance app; traction unknown.

## B3. Verdict on Candidate B

### Takeaway
Competitor density is very high and risk is high. The core obligation (register + pay £65) is a simple free government form, so a standalone AI product has thin value. Not recommended unless pivoted to a narrow, unserved B2B wedge.

### Cited Findings
- Government service is direct-to-landlord with agent delegation and a paper route — [GOV.UK](https://www.gov.uk/guidance/register-your-rental-property-service-guidance-for-landlords)
- 15+ compliance apps at £0 to £39/month already advertise PRS Database support — see B2 ([ComplyLetUK](https://complyletuk.co.uk/), [Landlord HQ](https://www.landlordhq.uk/), [LLCR](https://www.llcr.uk/articles/what-llcr-does-complete-compliance-platform-uk-landlords.html))
- Ombudsman timing unconfirmed; Decent Homes from 2035 — [August](https://www.augustapp.com/blog/prs-landlord-ombudsman); [GOV.UK DHS](https://www.gov.uk/government/consultations/consultation-on-a-reformed-decent-homes-standard-for-social-and-privately-rented-homes/outcome/the-new-decent-homes-standard-policy-statement)

### Inferences
- Scorecard: competitor density 9/10 to 10/10; willingness to pay low (45% single-property landlords); timing risk (regulation status and ombudsman dates still moving); incumbents with distribution (NRLA, agents, Goodlord, Landlord Studio) already active.
- Comparative: both A and B fail the "deep competitor check" that sank the previous idea. B is slightly worse because the government service itself is free and simple; A at least has a mandatory third-party software step.
- Possible less-crowded angles to test (not validated): Decent Homes Standard condition-evidence tooling for 2030s (long lead time), or B2B data/API services for agents handling bulk registration, if and when a PRS Database API exists.

### Gaps
- No evidence found of a PRS Database API for third-party integration, which decides whether a bulk-registration B2B product is even feasible.
