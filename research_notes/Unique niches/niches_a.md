# Niche research A: senior living, wedding venues, funeral homes

**Offer being modeled:** a one-person, online, done-for-you service that sets up and runs a 24/7 AI inquiry assistant. It replies instantly to website, text and missed-call inquiries, asks qualifying questions, books tours or appointments, sends follow-ups and produces a monthly report. Target price is about $800–2,000/month plus a setup fee.

**Research date:** 2026-12-07. The research used web search only. Page fetches were blocked for most hosts in this session, including nfda.org, seniorhousingnews.com, talkfurther.com, weddingpro.com, investor.genworth.com and mmcginvest.com. Many figures below therefore come from search-result excerpts and trade-press summaries, not from opening the primary report. Each one is tagged with a confidence level: **[P]** primary or official source, **[T]** trade press or industry association, **[V]** vendor or marketing claim with a commercial interest, **[I]** my own inference or arithmetic, **[A]** assumption with no source.

---

## Summary table

| | Senior living (AL / memory care) | Wedding venues | Funeral homes |
|---|---|---|---|
| US businesses | 31,400 (CDC 2025) to 41,465 (NCAL, undated) | ~35,800 (late 2025, unverified scrape) | 15,401 (NFDA, ~2025); 15,183 establishments (Census 2023, secondhand) |
| Independent / small share | ~43% are 4–10-bed homes (2020); 47% of small and 74% of large communities are chain-affiliated (2014); top 50 operators hold ~549k units (2024) | ~72% single-owner (unverified); largest chain Wedgewood ~90 venues (2026) | ~75% family or privately owned (NFDA, ~2025); SCI 1,485 locations (Dec 2025) |
| Value of one new customer (revenue) | Low $48k / typical ~$128k / high ~$270k [I] | Low ~$4k / typical $12,900 / high ~$25k+ | Low ~$1.5k / typical ~$5k / high ~$12k [I] |
| Inquiry-handling gap | Strong evidence: 53% of web inquiries got no reply within 2 hours, 13–15% never got one (Bild 2023); 47% of calls not answered by a person (Invoca 2026) | Moderate evidence: ~50% of couples book whoever replies first; 40% heard nothing within 5 days (WeddingPro) | Weak for at-need calls (answering services are standard); moderate for price shoppers (FTC 2024 sweep warned 39 of 250+ homes) |
| Competitor density | **High** at enterprise level, **medium** for independents | **High** (cheap AI tools from $40/mo, plus free Knot auto-replies) | **High** for answering services, **low–medium** for AI preneed follow-up |
| Willingness to pay | High (referral fee ~1 month's rent ≈ $5–7k per move-in) | Medium, seasonal | Low (44% spend under $15k a year on all marketing) |
| Main compliance issues | HIPAA (case by case), WA My Health My Data Act, Fair Housing limits on health questions, TCPA | TCPA / texting consent, call-recording consent, bot disclosure | FTC Funeral Rule phone price disclosure, state preneed solicitation limits, TCPA |
| **Verdict: realistic price per month** | **$900–1,500** (single independent community, 40+ units); **$1,500–2,500** (small group, 2–10 communities) | **$400–800** typical; **$1,000–1,500** only for high-volume or multi-venue owners | **$250–600** typical; **$800–1,200** only for 5+ location groups |
| Fit with an $800–2,000/mo offer | **Best fit** | Partial fit (premium segment only) | **Poor fit** at that price |

### Simulation parameters (low / typical / high)

```yaml
senior_living:
  addressable_businesses: [6000, 10000, 15000]  # [I] independents + small groups, excluding 4-10 bed homes
  revenue_per_new_customer_usd: [48000, 128000, 270000]  # [I] monthly fee x stay length
  gross_margin_on_that_revenue: [0.20, 0.30, 0.40]  # [A] no source found
  move_ins_per_community_per_year: [10, 25, 50]  # [A] depends on unit count and turnover
  inquiries_per_community_per_month: [15, 40, 100]  # [A]
  price_per_month_usd: [800, 1200, 2000]
  setup_fee_usd: [500, 1500, 3000]  # [A]
  monthly_churn: [0.02, 0.035, 0.06]  # [A] sticky once integrated with CRM; operator M&A causes churn
  sales_cycle_days: [30, 60, 120]  # [A] multi-stakeholder at groups
wedding_venues:
  addressable_businesses: [12000, 20000, 26000]  # [I] single-owner share of ~35.8k, excluding tiny venues
  revenue_per_booking_usd: [4000, 12900, 25000]
  bookings_per_venue_per_year: [20, 50, 120]  # [I]/[A]
  inquiries_per_venue_per_month: [10, 30, 100]  # [T]/[A] one consultant cites <30 qualified/mo as a demand problem
  price_per_month_usd: [300, 600, 1200]
  setup_fee_usd: [300, 800, 1500]  # [A]
  monthly_churn: [0.04, 0.06, 0.10]  # [A] seasonal; cancels in off-season
  sales_cycle_days: [7, 21, 45]  # [A] owner-operator decides alone
funeral_homes:
  addressable_businesses: [5000, 8000, 11000]  # [I] ~75% independent of 15.4k, minus very small rural homes
  revenue_per_case_usd: [1500, 5000, 12000]  # [I] blended across direct cremation, cremation with service, burial
  cases_per_home_per_year: [60, 115, 300]
  price_per_month_usd: [200, 450, 900]
  setup_fee_usd: [0, 500, 1000]  # [A]
  monthly_churn: [0.02, 0.03, 0.05]  # [A] conservative buyers, sticky once trusted
  sales_cycle_days: [30, 90, 180]  # [A] slow-moving, relationship-driven
```

---

## 1. Senior living (assisted living, memory care)

### 1.1 Number of businesses
- **41,465 assisted living communities, ~1.4M licensed beds.** Source: NCAL facts page, undated (likely 2023–2024 data). [T] https://www.ahcancal.org/ncal/facts/Pages/Communities.aspx
- **~31,400 residential care communities, ~1.0M residents, 2025.** Source: CDC/NCHS NPALS 2025. This uses a different definition and survey frame from NCAL. [P] https://www.cdc.gov/nchs/products/databriefs/db574.htm and https://www.cdc.gov/nchs/data/npals/2025/2025-NPALS-RCC-weighted-estimates.pdf
- **2020 NPALS: 30,600 communities, 1,197,600 beds; 42.7% have only 4–10 beds.** [P] https://www.cdc.gov/nchs/data/npals/2020-NPALS-RCC-Weighted-Estimates-508.pdf
- **Chain affiliation (2014):** 47% of communities with 4–25 beds, 65% with 26–50 beds and 74% with 50+ beds. CDC's definition of "chain" counts any owner of 2 or more communities. More than 6 in 10 communities had 4–25 beds, but ~7 in 10 residents lived in communities with 50+ beds. [P] https://cdc.gov/nchs/products/databriefs/db222.htm
- **Concentration:** In 2024 the 50 largest operators (ASHA 50) managed 549,197 units, and the top 5 held 33% of that total. Brookdale alone held ~10%. [T] Via search summary of Senior Housing News / McKnight's coverage, https://seniorhousingnews.com/2023/09/18/new-largest-providers-list-shows-senior-living-industrys-growth-evolution/
- **[I]** The top 50 hold ~0.55M of ~1.2–1.4M beds/units, so roughly 55–60% of capacity sits outside the top 50. This is a rough estimate because ASHA counts independent living units as well.
- **[I] Addressable pool:** Very small homes (4–10 beds, ~43%) mostly can't afford $1k+/mo. Large chains already buy enterprise tools. That leaves independent communities and small groups with 25+ beds as the realistic target, an estimated **~6,000–15,000 communities**. This range is wide on purpose because no source gives the number directly.

### 1.2 Value of one new resident
- **Assisted living monthly cost:**
  - $5,419 national median for 2025 move-ins, up from $5,190; memory care $6,690, up from $6,450. Source: A Place for Mom 2026 cost report, published Feb 2026. [V/T] https://www.businesswire.com/news/home/20260219097837/en/Senior-Care-Costs-Hit-Record-Highs-Reshaping-Retirement-and-Family-Budgets
  - $6,200/mo national median, 2025; $5,900 in 2024. Source: CareScout (Genworth) Cost of Care. [T] https://investor.genworth.com/news-events/press-releases/detail/1054 (search excerpt only; page fetch blocked)
  - Memory care medians run from ~$4,000 to over $11,000/mo by state; the high is Vermont at $11,195. Source: APFM via syndicated coverage, 2025–2026. [T] https://stacker.com/stories/medical-care/how-much-does-memory-care-cost-complete-state-state-guide
- **Length of stay:** The median is ~22 months (NCAL, cited in the 2023 white paper). Some sources give an average of 28–30 months, and NIC's 2010 guide gave 29 months. [T] https://publish.ahcancal.org/Assisted-Living/Policy/Documents/Affordable%20Assisted%20Living/NCAL%20White%20Paper%20-%20Affordable%20Assisted%20Living%202023.pdf ; https://elderguide.com/assisted-living/average-length-of-stay-in-assisted-living
- **[I] Revenue per move-in:**
  - Low: $4,000 × 12 months = **$48k**
  - Typical: ~$5,800 × 22 months ≈ **$128k**
  - High: $9,000 (memory care, high-cost state) × 30 months = **$270k**
  - I found no source for memory care length of stay; I assumed it is similar or shorter.
- **Anchor for willingness to pay:** A Place for Mom says the community pays a referral fee of **88–120% of the first month's rent**, so ~$5–7k per move-in. [V] https://partners.aplaceformom.com/?p=5988 (via search summary) ; trade press says "about one month's rent," https://seniorshousingbusiness.com/?p=9388
  - Webtonic (2026) says referral agencies cost **$3,500–12,000 per move-in**. [V] https://www.webtonic.io/blog/senior-living-meta-ads-statistics

### 1.3 Evidence of slow or missed inquiry responses
- **Bild & Co. mystery shops** (250+ web and phone shops during 2023, reported Feb 2024):
  - **53%** got no response within 2 hours of a web inquiry.
  - **13%** (Senior Housing News) or **15%** (McKnight's) never got a response at all.
  - Inquiry-to-tour conversion was 22%.
  - [T] https://seniorhousingnews.com/2024/02/12/senior-living-operators-level-up-sales-to-beat-alarming-trends-in-conversions/ ; https://www.mcknightsseniorliving.com/?p=90912
- **Enquire (now Aline), 2018:** **19%** of calls to senior housing communities went unanswered, based on 1.3M+ inquiry records. [T/V] https://seniorhousingnews.com/2018/04/16/19-calls-senior-housing-communities-go-unanswered/
- **Invoca senior care benchmarks (July 2026, 70M calls across industries):**
  - Only **53%** of callers reach a person; sub-industries range from 48% to 57%.
  - **60%** of providers don't ask leads to schedule a tour or assessment.
  - [V] https://www.invoca.com/reports/the-invoca-senior-care-lead-conversion-benchmarks-report-2026
- **A Place for Mom secret shop:** **49%** of communities responded within 2 hours. The date is unclear (2016–2017 era). [V] https://partners.aplaceformom.com/2017/01/04/speed-persistence-2016-updates/
- **After-hours share of inquiries:**
  - Further says "up to half" of research and inquiries happen outside business hours, across 6,000+ communities. [V] https://www.talkfurther.com/blog/half-your-future-residents-are-looking-while-youre-off-the-clock
  - An SHN panel said **20% of tour bookings** happen after hours or on weekends. [T] https://seniorhousingnews.com/2025/03/18/shn-sales-marketing-the-silent-killer-why-ignoring-the-phone-is-costing-you-sales/
  - McKnight's says **5–7 p.m.** is often the busiest inquiry window. [T] https://mcknightsseniorliving.com/?p=84895
  - No independent, peer-reviewed measurement of the after-hours share exists. **Use 20% / 35% / 50% as low / typical / high.**
- **Skeptic's note:** Most of these studies come from vendors that sell the fix. The direction is consistent across 2014–2026, but treat the exact percentages as soft.

### 1.4 Competitors
| Vendor | What it sells | Price | Scale / funding |
|---|---|---|---|
| **Aline** (merger of Enquire, Sherpa and Glennis; acquired Vitals) | CRM, operations, contact center | Quote only | "9,000+" or "9,300+" communities (vendor). CB Insights shows ~$4.6M raised, but may be a different entity. [V] https://alineops.com/press-releases/aline-acquires-vitals-software/ ; https://www.cbinsights.com/company/aline |
| **Further** (talkfurther.com) | AI web chat, AI phone agents ("SalesAI", Sept 2025), pricing assistant | Not public | 5,500+ communities (2024 press release); growth equity from Silversmith (Oct 2024); CB Insights lists ~$10M. [V] https://learn.talkfurther.com/press-release-further-secures-growth-investment-to-revolutionize-sales-and-marketing-for-senior-living-operators ; https://www.cbinsights.com/investor/further-1 |
| **WelcomeHome** | Senior living CRM | ~$500 per community per month, plus $500 implementation | No customer count found. [V] https://www.softwareadvice.com/crm/welcomehome-profile/ |
| **Yardi** (Senior Living suite) | CRM, operations, AI features | Quote only | Large incumbent. [V] https://www.yardi.com/blog/ai-senior-living/ |
| **Tech for Senior Living** ("Operator's Co-Pilot") | AI automation | $797/mo for 1 community; $1,997 for 1–5; $4,997 for 6+ (as of Apr 2026) | Unknown, small. [V] https://techforseniorliving.pages.dev/blog/how-much-does-ai-automation-cost-senior-living |
| **Hyperleap, Frontdesk (myaifrontdesk), CallSphere** | Horizontal AI receptionists with senior living pages | Hyperleap $40 / $100 / $200 per month; Frontdesk not public | Unknown. [V] https://hyperleap.ai/agents/senior-living ; https://www.myaifrontdesk.com/ai-leasing-assistant/senior-living |
| **A Place for Mom, Caring.com** | Lead referral | ~88–120% of first month's rent per move-in | APFM is the dominant referral network. [V] see 1.2 |

- **[I]** The enterprise and mid-market segment (groups with 10+ communities) is well served by Aline and Further, which already offer AI phone and chat. The gap is **independent communities that won't run a CRM themselves**. A done-for-you service fits them better than self-serve SaaS. The main threat is that Further or Aline move downmarket with cheaper packages.

### 1.5 Marketing spend and willingness to pay
- Communities typically spend **5–12% of revenue** on marketing, and agencies charge **$7,500–15,000+/mo**. [V] https://ccrgrowth.com/insights/average-cost-of-marketing-a-retirement-community/
- Cost per lead runs about **$74** for search ads and **$71** for social ads, citing LocaliQ (2026 article). [V] https://www.webtonic.io/blog/senior-living-meta-ads-statistics
- In Ziegler's 2022 survey, operators budgeted per sale: 34% at **≤$10k** and 30% at **$10–20k**. [T] https://seniorhousingnews.com/2022/06/16/non-profit-operators-set-higher-marketing-budgets-as-shift-to-digital-takes-hold/
- **[I]** Example: a 60-unit community at $5,800/mo grosses ~$4.2M a year, so 5–12% is **$210k–500k a year** for marketing. A $1,200/mo service ($14.4k/yr) would be 3–7% of that budget and costs about 2.5 months' rent from a single move-in. ROI is easy to justify. Attribution is the hard part.

### 1.6 Legal and compliance
- **HIPAA:** Assisted living communities are **not automatically covered entities**. Coverage depends on whether they bill health plans electronically, and some are "hybrid" entities. Treat prospect health details (diagnosis, ADLs, dementia) as sensitive, sign a business associate agreement (BAA) when the client is a covered entity, and use HIPAA-eligible hosting and LLM vendors. [T] https://www.accountablehq.com/post/assisted-living-hipaa-obligations-when-they-apply-and-how-to-comply ; https://mcguirewoods.com/client-resources/alerts/2024/7/senior-living-alert-hipaa-security-rule-compliance-for-senior-living-facilities
- **State consumer health data laws:** Washington's My Health My Data Act (in effect since ~Mar 31 / Apr 1, 2024) covers health data that falls outside HIPAA. It requires consent and has a private right of action. [P] https://atg.wa.gov/protecting-washingtonians-personal-health-data-and-privacy
- **Fair Housing Act:** Independent living providers face strict limits on health and disability questions, while CCRCs and licensed care have narrower allowances. Qualifying scripts must avoid screening people out on disability. [T] https://www.ashaliving.org/wp-content/uploads/2021/03/SH-Guide-to-Fair-Housing-Booklet-lo.pdf ; https://www.hud.gov/sites/dfiles/FHEO/documents/General%20FAQ%20-%20Housing%20Providers%20and%20Fair%20Housing.pdf
- **TCPA:**
  - The FCC ruled on **Feb 8, 2024** that AI-generated voices count as "artificial voice," so outbound AI calls need prior express consent. [T] https://library.nclc.org/article/top-six-tcparobocall-developments-20242025
  - The FCC's one-to-one consent rule was vacated (*IMC v. FCC*, 11th Cir., **Jan 24, 2025**). [T] https://www.mofo.com/resources/insights/250130-eleventh-circuit-vacates-fcc-s-tcpa-one-to-one-consent-rule
  - Texts also need consent and A2P 10DLC registration. Florida and Oklahoma have their own "mini-TCPA" laws with quiet hours (general knowledge; verify).
- **Bot disclosure:** California's 2019 bot law, Maine's Chatbot Disclosure Act (effective Sept 24, 2025), and Utah (disclosure when asked). [T] https://www.orrick.com/it-IT/Insights/2026/04/2026-State-Chatbot-Laws-Key-Provisions-and-Regulatory-Trends ; https://www.fenwick.com/insights/publications/chatbot-compliance-wave-californias-new-law-not-only-one-watch
- **Call recording:** All-party consent states include CA, FL, WA, PA and others (general knowledge; verify per state).

### 1.7 Verdict
- **Competitor density: high** at enterprise level, **medium** among independents.
- **Realistic price:** **$900–1,500/mo** for one independent community, **$1,500–2,500/mo** for a small group, plus a **$1,000–2,500 setup** fee.
- This is the only one of the three niches where $800–2,000/mo is consistent with the economics: one move-in is worth more than $100k in revenue, and referral fees already cost ~$5–7k per move-in.
- **Risks:** long sales cycles at groups, the need to integrate with the client's CRM (Aline, Yardi, WelcomeHome), compliance work on health data, and Further/Aline pushing downmarket.

---

## 2. Wedding venues

### 2.1 Number of businesses
- **~35,829 US wedding venues, late 2025, with 71.8% single-owner.** The data comes from SmartScrapers/RenTech Digital and is cited by an investment blog. It is an unverified scrape, and the page could not be opened. [V] https://mmcginvest.com/post/the-u-s-wedding-venue-market-a-investment-thesis-for-2026-2030
- By state: TX 3,932, CA 3,654, FL 2,426 (same source).
- IBISWorld publishes no venue count; its wedding planner count is 21,714 (2025). [T] https://www.ibisworld.com/industry-statistics/number-of-businesses/wedding-planners-united-states/
- **Largest chain:** Wedgewood Weddings, with "90+" venues in 2026 (up from 75+ in May 2025 and 80+ in Dec 2025). [V] https://www.accessnewswire.com/newsroom/en/business-and-professional-services/wedgewood-weddings-celebrates-40-years-of-making-weddings-refres-1203231
- Weddings in 2025: **2,011,044**, average cost $32,899. Source: The Wedding Report. [T] https://wedding.report/index.cfm/action/wedding_statistics/view/market/
- **[I]** The market is highly fragmented, and chains are under 1% of venues. Many weddings also happen at hotels, restaurants, churches and homes, which this count doesn't capture.

### 2.2 Value of one booking
- Average venue spend was **$12,900** for 2025 weddings (The Knot 2026 Real Weddings Study, 10,474 couples) and **$12,200** for 2024 weddings. [T] https://www.theknot.com/content/average-wedding-cost ; https://www.foxbusiness.com/lifestyle/wedding-season-here-how-much-one-cost-2025
- Catering averages **$80 per person**, with **117 guests** on average (2026 study). [T] same source
- **[I] Venue booking value:**
  - Low: **~$4k** (weekday, small or rural venue)
  - Typical: **$12.9k**
  - High: **~$25k+** for an all-inclusive venue that also captures catering (~$9.4k at 117 × $80)
- Venues average roughly **$600k a year in revenue with 10–30% margins** (HoneyBook, vendor benchmark). [V] https://www.honeybook.com/blog/wedding-venue-profit-margin

### 2.3 Evidence of slow or missed inquiry responses
- **WeddingPro:** ~**50%** of couples choose the vendor that replies first, and 7 in 10 rank responsiveness as the top booking factor. [V] https://pros.weddingpro.com/?p=4190
- **WeddingPro:** **40%** of couples did not hear back from vendors within 5 days after an online inquiry. [V] https://pros.weddingpro.com/?p=4190 (via search summary)
- **Easy Weddings (Australia, 2025 survey):** **66%** book the first supplier that responds. The average supplier response time is 4.5 hours, and responding within 1 hour makes a booking ~7× more likely than waiting 24 hours. These are Australian figures, not US. [V] https://www.easyweddings.com.au/pro-education/critical-role-response-time
- **Australian venue benchmark:** venues take an average of **42 hours** to respond to a new inquiry. [V] https://www.realweddings.com.au/rw/blog/how-fast-your-venue-responding-enquiries-heres-how-you-compare/
- **After-hours share:** an estimated **40–50%** of weekly inquiries arrive outside 9-to-5 hours. This is a planning assumption, not measured data. [V] https://www.realweddings.com.au/rw/blog/after-hours-problem-when-couples-actually-enquire-and-why-it-changes-everything/
  - A nearby comparison from apartment rentals: 56.8% of renter leads arrive outside 9-to-5. [V] https://rentengine.io/blog/leasing-on-weekends-and-nights
- **Skeptic's note:** I found no US independent mystery-shop study of wedding venues. The evidence is mostly from platforms that sell lead tools, and part of it is Australian.

### 2.4 Competitors
| Vendor | What it sells | Price | Notes |
|---|---|---|---|
| **The Knot / WeddingWire (WeddingPro)** | Lead marketplace; free inbox **auto-replies** (live July 2025), auto follow-ups (2026), AI replies announced | Listing ~$700+/mo (2024 estimate) | Says it sent 25M+ leads in 2025. The auto-reply removes part of the "instant reply" value. [V] https://www.theknotww.com/press-releases/the-knot-worldwide-announces-new-products-to-help-wedding-professionals-get-discovered-and-connect-with-more-couples ; https://curate.co/blog/the-knot-advertising-cost/ |
| **HoneyBook** | Client CRM, automations, AI | $36 / $59 / $129 per month (monthly billing, after the Feb 2025 increase) | Very common among small venues. [V] https://www.capterra.com/p/162588/HoneyBook/pricing/ |
| **Tripleseat** | Venue sales and event management | From ~$375 per venue per month | Restaurants, hotels, venues. [V] https://www.perfectvenue.com/post/tripleseat-review |
| **Perfect Venue** | Event CRM | $99–339/mo | [V] https://www.capterra.com/p/266878/Perfect-Venue/pricing/ |
| **Planning Pod** | Event and venue management | $74–319/mo (sources conflict) | [V] https://capterra.com/p/125947/Planning-Pod/ |
| **VenueAI** | AI sales assistant for venues | ~$399–1,599/mo, demo-led | [V] https://weddinghero.ca/wedding-venue/ideas/the-best-ai-sales-assistant-receptionist-for-wedding-venues-in-2026-57 |
| **mikla.ai** | AI inquiry assistant | $149 / $249 / $499 per month | [V] same source |
| **Hyperleap, Trillet, Frontdesk, SkipCalls, Tars, ElevenLabs** | Horizontal AI receptionists with venue pages | $40–100/mo (Hyperleap), from $49/mo (Trillet), $199 **per year** (SkipCalls) | [V] https://hyperleap.ai/agents/wedding-venues ; https://trillet.ai/blogs/ai-answering-service-for-wedding-venues ; https://www.myaifrontdesk.com/industries/wedding-venues |

- **[I]** This niche has many very cheap self-serve AI tools, and the marketplace's own free auto-reply sets a price anchor near zero. A done-for-you service has to win on setup quality, integration with calendars and HoneyBook, and real booking results, not on "instant reply."

### 2.5 Marketing spend and willingness to pay
- I found no wedding-venue-specific survey of marketing budgets.
- General rule: marketing is ≤10% of revenue. [V] https://business.bridestory.com/blog/marketing-101-deciding-your-marketing-budget
- **[I]** At ~$600k revenue, ≤10% is ~$60k a year, or ~$5k/mo. A Knot listing (~$700/mo) plus ads and an agency likely use most of it. A **$600/mo** service is about 1 booking's venue fee every ~20 months. A **$1,500/mo** service is about 1.4 bookings a year, which is plausible only for venues with 50+ bookings and a sales coordinator to replace.
- **Seasonality:** inquiries peak after the holiday engagement season (Dec–Feb, general knowledge), so expect off-season cancellations.

### 2.6 Legal and compliance
- **TCPA:** consent rules for texting and calls, the AI-voice ruling (Feb 2024), state mini-TCPAs and A2P 10DLC registration, as in section 1.6.
- **Call recording:** all-party consent states.
- **Bot disclosure:** California, Maine and Utah, as in section 1.6.
- **FTC Act:** quoted prices and availability must be accurate. An AI that gives the wrong date or price creates contract disputes.
- **Payments:** deposits taken by text or chat bring in PCI scope.
- No health-data issues.

### 2.7 Verdict
- **Competitor density: high.**
- **Realistic price:** **$400–800/mo** plus a $500–1,000 setup fee for typical single venues. **$1,000–1,500/mo** only for high-volume venues (100+ inquiries a month) or owners with several venues.
- Expect higher churn because of seasonality and cheap substitutes.
- Fit with an $800–2,000/mo offer: **partial**, premium segment only.

---

## 3. Funeral homes

### 3.1 Number of businesses
- **15,401 funeral homes; ~75% family or privately owned.** Source: NFDA statistics page, undated but appears to be ~2025. [T] https://nfda.org/news/statistics
  - Older NFDA data: 19,136 homes with 89.2% privately owned (2019). The difference may come from a change in methodology. [T] https://funeraldirectordaily.com/funeral-service-by-the-numbers/
- **15,183 establishments with employees, 2023 (Census, secondhand).** [V] https://www.kokoquest.com/lists/funeral-homes
- **SCI (Dignity Memorial):** 1,485 funeral service locations and 500 cemeteries as of Dec 31, 2025. [P] https://www.sec.gov/Archives/edgar/data/89089/000162828026007695/sci-20251231.htm
- Other consolidators (Carriage, Foundation Partners, Park Lawn) were not verified in this research.
- **Case volume:**
  - NFDA member firms average **~113 cases a year**; one secondary source gives a median of ~120.
  - **58.5%** of homes handle fewer than 150 cases a year.
  - Selected Funeral Homes members have a median of 323, but that is not a representative sample.
  - [T] https://funeraldirectordaily.com/funeral-service-by-the-numbers/ ; https://www.selectedfuneralhomes.org/Programs/MCP-Highlights
- **[I]** That is ~10 cases a month for a typical home, so inquiry volume is small.

### 3.2 Value of one new family (case)
- **NFDA 2023 General Price List study** (the latest median as of 2026):
  - **$8,300** for a funeral with viewing and burial; **$9,995** with a vault.
  - **$6,280** for cremation with viewing.
  - These exclude cemetery costs.
  - [T] https://www.cnbc.com/select/how-much-does-funeral-cost/ ; https://www.nerdwallet.com/article/insurance/funeral-costs
- **Direct cremation:** ~$1,000–3,500. [T] same sources
- **Cremation rate:** projected **63.4%** for 2025, burial 31.6% (NFDA). [T] https://axios.com/2026/01/25/funeral-cremation-burial-options
- **[I] Revenue per case:**
  - Low: **~$1,500** (direct cremation)
  - Typical: **~$5,000**, blended for a cremation-majority mix
  - High: **~$12,000** (burial with merchandise)
- **Preneed contracts:** ~$5,500–7,500 average for many programs (North Carolina consultancy, Jan 2026). Industry-wide, the average face value is growing <1% a year. [V/T] https://cutlipassociates.pages.dev/insights/state-of-preneed-nc-2026 ; https://funeraldirectordaily.com/?p=28609
- A family often comes back to the same home for later deaths (lifetime value), but I found no data to quantify this.

### 3.3 Evidence of slow or missed inquiry responses
- **FTC undercover phone sweep (report Nov 2024):** **39 of 250+** funeral homes violated the Funeral Rule on price calls. Problems included not giving prices, quoting inconsistent prices and leaving out required fees. NFDA notes this still means more than 85% complied. [P] https://www.ftc.gov/news-events/news/press-releases/2024/11/ftc-staff-issues-report-undercover-funeral-rule-phone-sweep ; [T] https://www.nfda.org/update-nfdas-comment-on-ftcs-telephone-pricing-sweep/
- **Funeral Consumers Alliance / Consumer Federation of America survey (2015):**
  - Only **29%** of homes sent prices after an email request.
  - About **1 in 4** posted prices online.
  - [T] https://www.thinkadvisor.com/2015/10/19/funeral-homes-leave-families-in-the-dark-on-prices/
- **Consumers rarely shop around:** only **20%** of people who had helped plan a funeral visited more than one home for price lists (Ipsos via Checkbook, date unclear). [T] https://www.checkbook.org/puget-sound-area/consumers-notebook/articles/UPDATE-FTC-May-Require-Funeral-Homes-to-Disclose-Prices-on-Their-Websites-7529
- **[I] Skeptic's note:**
  - At-need "first calls" (a death has occurred) are already answered around the clock. Funeral homes have used 24/7 answering services or on-call directors for decades, so missed-call recovery adds little there.
  - The real gap is **price-shopper calls, web forms and preneed inquiries**, which are a small volume per home.
  - Families mostly choose by relationship and reputation, which caps the gain from responding faster.

### 3.4 Competitors
| Vendor | What it sells | Price | Scale / funding |
|---|---|---|---|
| **Traditional answering services** (ASD, VoiceNation, Moneypenny, ReceptionHQ, Dexcomm, Smith.ai) | 24/7 live answering, first-call dispatch | Typically $140–425/mo; ~$165/mo for a typical home; $200–900/mo for full 24/7 coverage; up to $1,695/mo hybrid | Long established, standard practice. [V] https://vida.io/blog/funeral-home-answering-service ; https://www.layer3labs.io/guides/ai-answering-service-for-funeral-homes |
| **AI receptionists** (Frontdesk, NextPhone, Ciela, Dialzara, Retell, Goodcall, HeyRosie, FuneralWiseAI) | AI answering, missed-call text-back, preneed follow-up | FuneralWiseAI $199/mo flat; others $25–299/mo; Ciela templates from $49 one-time | [V] https://www.capterra.com/p/10050270/FuneralWiseAI/ ; https://www.myaifrontdesk.com/industries/funeral-homes ; https://ciela.ai/agents/funeral-home-lead-reactivation |
| **Tribute Technology** (FrontRunner, Frazer, FuneralTech, Tribute Management/CRaKN) | Websites, case management, obituaries | Per user, quote only | "9,000+" funeral homes (vendor). [V] https://www.tributetech.com/leading-funeral-website-providers-join-in-next-phase-of-tribute-technology |
| **Gather** | Case management, websites, payments | Usage-based or subscription | Reported $26M Series A (Mar 2021, aggregator, unverified) and $4M from Pelion (2020). [V] https://startupintros.com/news/2021-03-01-gather-series-a |
| **Passare** | Cloud case management | Quote only | $6M Series A (2014, CB Insights); current owner not verified. [V] https://www.cbinsights.com/company/passare/financials |
| **Parting Pro** | Arrangements and case management | From $469/mo | [V] https://www.softwareadvice.com/funeral-home/ |

- **[I]** Cheap answering services make phone coverage a commodity priced at $150–400/mo. A buyer will compare any $800+ offer against that number.

### 3.5 Marketing spend and willingness to pay
- **44%** of funeral homes spend **under $15,000 a year** on all marketing, and only 29% write an annual marketing plan (Kates-Boylston survey, undated, via Homesteaders). [V] https://www.homesteaderslife.com/blog/funeral-industry-statistics-that-will-change-your-approach-to-funeral-home-marketing
- There is no published benchmark for funeral marketing as a percentage of revenue or for cost per preneed lead. The SBA rule of thumb is 7–8% of gross revenue. [V] https://www.webtonic.io/blog/funeral-services-seo-statistics
- **[I]** A 115-case home at ~$5k per case grosses ~$575k a year. A $1,000/mo service would take ~80% of a $15k marketing budget, which is not credible for the median home. At $400/mo the service needs ~1 extra case a year to break even, which is achievable mainly through preneed follow-up.

### 3.6 Legal and compliance
- **FTC Funeral Rule (16 CFR 453):**
  - Homes must give accurate price information **by telephone** when asked. An AI that gives wrong or incomplete prices creates direct FTC exposure. The Nov 2024 sweep shows the FTC actively tests this by phone.
  - The FTC's rulemaking on requiring online price posting is still at the advance-notice stage; I found no final rule as of 2026.
  - The Rule's paperwork clearance was extended in 2026.
  - California already requires online price posting (SB 658, general knowledge; verify).
  - [P] https://www.ftc.gov/news-events/topics/truth-advertising/funeral-rule ; https://www.federalregister.gov/documents/2026/05/14/2026-09705/agency-information-collection-activities-proposed-collection-comment-request-extension
- **State preneed solicitation limits:**
  - WV bans phone and in-person solicitation in hospitals and nursing homes.
  - NJ bans soliciting at residences by phone without prior interest.
  - FL bans residential preneed solicitation.
  - WI restricts automated dialers.
  - Outbound "follow-ups" must only go to people who asked to be contacted.
  - [P/T] https://code.wvlegislature.gov/email/47-14-10/ ; https://law.justia.com/codes/new-jersey/2013/title-45/section-45-7-65.3/ ; https://regulations.justia.com/states/florida/69/69k/chapter-69k-9/section-69k-9-002 ; https://regulations.justia.com/states/wisconsin/fd/chapter-fd-6/section-fd-6-10
- **Preneed funded by insurance** usually requires a licensed agent to sell it. The AI should only book a meeting, never quote or sell the policy (general knowledge; verify by state).
- **TCPA, bot disclosure and call recording** apply as in section 1.6.
- **Tone risk:** callers are grieving. A traditional answering service argues AI mishandles sensitive calls. [V] https://www.myasd.com/blog/6-real-funeral-home-call-scenarios-ai-would-get-wrong/

### 3.7 Verdict
- **Competitor density: high** for answering services, **low–medium** for AI preneed follow-up.
- **Realistic price:** **$250–600/mo** for a single home. **$800–1,200/mo** only for groups with 5+ locations, or if the service is sold as a preneed lead-nurturing program.
- Fit with an $800–2,000/mo offer: **poor**. Inquiry volume is small, marketing budgets are low, phone coverage is a cheap commodity, and FTC and preneed rules add compliance risk.

---

## Open gaps and caveats
- Page fetches were blocked in this session, so figures come from search-result summaries of the listed URLs. Before relying on any number, open these primary sources:
  - NFDA statistics page
  - CareScout 2025 press release
  - Bild & Co. white paper
  - SmartScrapers venue dataset
  - Invoca full report
- **No source found for:**
  - margins on senior living move-ins
  - memory care length of stay
  - number of wedding venues verified outside the scrape
  - wedding venue marketing budgets
  - cost per preneed lead
  - the current owner of Passare
- Most "slow response" evidence comes from vendors selling a fix. The direction holds across sources, but discount the exact sizes.
- All churn, setup fee and sales cycle figures in the parameter block are assumptions [A], so run sensitivity tests on them.
