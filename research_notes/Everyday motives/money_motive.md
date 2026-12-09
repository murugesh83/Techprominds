# Money motive: US consumer sites/apps that help people make or save money (2025–2026)

Research date: 2026-12-09. Scope: businesses whose core reason for use is money, judged on whether one person with about $1,500 could start one, earning from users (subscriptions or fees) or from advertisers and affiliates.

**Method caveat:** In this session, direct page fetching was blocked by the network sandbox, so every figure below comes from search-engine summaries of the cited pages. I did not open the primary documents (10-Ks, press releases) myself. Numbers marked *(company claim)* are self-reported and unaudited. Numbers marked *(estimate)* come from third-party data vendors. Numbers marked *(my calc)* are my own arithmetic on cited inputs. Assumptions are labelled as such.

---

## Summary table

"Rev/user/mo" means revenue per active user or subscriber per month at the reference companies. "Users for $10K/mo" applies that to a small solo operator. These are rough planning numbers, not forecasts.

| # | Model | How often used | Viral / referral mechanic | Rev/user/mo (reference cos.) | Competition | Solo + $1.5K feasibility | Legal / platform risk | Users needed for $10K/mo (solo, rough) |
|---|---|---|---|---|---|---|---|---|
| 1a | Free deals site/newsletter (affiliate) | Daily to weekly | Shareable "insane deal" posts; community upvotes | ~$0.12–0.30 per subscriber or MAU *(my calc, from unaudited revenue estimates)* | **High** (Slickdeals ~12M MAU, Brad's Deals 10–12M emails, plus Reddit and creators) | Medium: cheap to start, slow to grow | Medium: affiliate rate cuts (Amazon up to −50% in 2026), FTC disclosure rules | ~35K–80K engaged email subscribers |
| 1b | Paid flight-deal alerts (subscription) | Weekly email; a purchase a few times a year | "I flew to X for $Y" stories; press; gift memberships | ~$4.08 per paid member (Going Premium $49/yr); ~$8–11 at Thrifty Traveler's $99–130/yr | **High** nationally (Going 2M+, Dollar Flight Club 3–3.5M, Thrifty Traveler); **low–medium** for a single home-airport niche | **High**: newsletter tool + Google Flights + time | Low | ~2,500–2,900 paid members at ~$49/yr, or ~1,000–1,300 at ~$99–129/yr |
| 1c | Paid price-mistake / clearance alert community (Discord/Whop) | Daily, push alerts | Screenshots of hauls; invite links | ~$65/mo per member (one Whop listing; unverified) | Medium, fragmented (many small servers; one free server ~144K members) | **High** to start; hard to keep | Medium: retailers cancel price-error orders; ToS; refund disputes | ~155–200 paying members at $50–65/mo (high churn) |
| 2 | Get-paid-to / rewards app or site (offerwalls, surveys, receipts) | Daily (games, surveys) | Strong: paid referrals (Freecash $13 flat per referral, Fetch ~2,000 pts each) | Fetch ~$3.33/MAU gross; Ibotta ~$1.53/redeemer; Freecash ~$0.88 per registered user on run rate *(all my calc)* | **Very high** (Freecash/Almedia $1B run rate, Prodege 120M registered, Mistplay $100–200M est., KashKick 3.5M claimed, Fetch, Ibotta) | **Low**: paid UA, fraud tooling, cash float for payouts, app-store risk | **High**: Apple 3.2.2 (incentivised installs), Freecash removed Apr 2026, FTC deceptive-rewards precedent (Tapjoy), earnings-claims enforcement, reversals 4–15% | ~5K–20K monthly active earners *after* payouts and fraud (assumption-heavy) |
| 3a | Reseller / thrift-flip scanner app | Many times per sourcing trip; weekly | Hauls on TikTok/YouTube; "I paid $3, sold for $80" | ~$5–13/mo subscriptions; ScoutIQ $14–44/mo; ThriftAI <$10K/mo total *(estimate)* | **Very high** in 2025–26 (dozens of AI clones on iOS; eBay Magical Listing, Google Lens and the Amazon Seller app are free) | Medium: buildable with LLM vision APIs, but undifferentiated | Low (API ToS for eBay/Amazon data) | ~1,200–2,000 paying subscribers at $5–10 net |
| 3b | Matched betting / sportsbook bonus guides | Burst at sign-up season, then weekly | Referral codes; "free $1,000 in bonuses" posts | Sportsbook affiliate CPA (not verified here) or tool subscriptions (OddsJam, one review says ~$3K/yr) | High (OddsJam plus affiliate sites such as SI, Gambling.com) | Low–medium | **High**: state affiliate licensing (NJ DGE), sweepstakes casino bans (CA from 2026-01-01), sportsbooks limit bonus-only accounts | n/a: licensing makes it a poor solo start |
| 3c | Cashback-stacking guides (content) | Weekly | Stack tutorials | Content + affiliate; same economics as 1a | High (Rakuten 17M members claimed, Capital One Shopping, Honey) | Medium | Medium: browser-extension affiliate litigation (Honey, Capital One Shopping), Chrome policy Mar 2025 | Same as 1a |
| 4a | Subscription / bill savings app (Rocket Money-style) | Monthly check-ins | Referral rewards; "I found $X of forgotten subscriptions" | ~$6.57 per paying subscriber *(secondhand reading of Rocket Companies filings)* | **High** (Rocket Money ~4.5M paid, 10M+ members; OneMain MyMoney/Trim; BillShark; Kudos) | Low: bank-data aggregation costs, security, trust | Medium–high: financial data, auto-renewal laws, UDAP | ~1,500 subscribers at ~$6.50/mo (CAC is the real barrier) |
| 4b | Bill negotiation (success fee) | Once or twice a year per bill | "Saved me $300 on Comcast" | One-off fee of 30–60% of first-year savings (BillShark 40%, capped at 2 yrs) | Medium–high | Low–medium: labour-heavy unless automated | Medium: authorisation to act, surprise-fee complaints, FTC AI-claims precedent (DoNotPay) | ~170–250 successful negotiations per month (assuming ~$40–60 fee each) |
| 4c | Refund / price-adjustment finder | Passive; alerts when triggered | "Got $40 back from Costco" | Freemium; e.g. Kiko $3.99/mo | Medium and rising (CostPal, CostRefund, Savora, PriceBuddy, Droply, Repricey) | **Medium–high** for a narrow niche | Low–medium (receipt data privacy; not affiliated with retailer) | ~2,500–3,000 paid at ~$4/mo |
| + | **Added:** class-action settlement finder newsletter/site | Weekly | "You can claim $X from [brand]" posts spread fast | Attorney lead-gen advertising + display ads (no per-user figure found) | Medium–high (Top Class Actions, ClassAction.org, Penny Hoarder roundups) | **High**: content + newsletter | Medium: attorney-advertising rules, no legal advice, accurate deadlines | ~300K–500K pageviews/mo at an *assumed* $20–35 RPM, or lead-gen deals |

**Bottom line for a one-person team with ~$1,500:**
1. **Best fits:** a *niche paid alert product* (1b or 1c: e.g. one regional airport's flight deals, or one retail category's price errors/clearance), a *settlement-finder newsletter*, or a *narrow refund finder* (4c). All three are content/alert businesses: low build cost, users can see the money they save, and sharing the win is the viral loop.
2. **Avoid as a first business:** a get-paid-to app (2), bill-negotiation/bank-linked apps (4a/4b) and betting-bonus products (3b). The winners are scaled, capital-heavy and fraud-tooled, and the regulatory and app-store risk is highest there.
3. **Affiliate-only deal sites are getting worse:** Amazon quietly cut some rates by up to 50% in 2026, Best Buy's affiliate rate went to 0% in 2025, and the Chrome Web Store changed its extension policy in March 2025. Subscription revenue (users paying) is more robust than affiliate revenue for a small player.

---

## 1. Deal and price-drop sites/newsletters

### 1a. Free deal sites (affiliate + ads)

**Slickdeals**
- Founded 1999 as a bargain-hunter forum by Van Trac (per [Wikipedia](https://en.wikipedia.org/wiki/Slickdeals) / [Grokipedia](https://grokipedia.com/page/Slickdeals)). It grew through a community that posts and upvotes deals. Sold in 2018 to Hearst and Goldman Sachs' West Street Capital, when it had 10M+ active users ([Wikipedia](https://en.wikipedia.org/wiki/Slickdeals)).
- Users: 12M+ MAU, of whom ~40% become daily active users ([LA Business Journal](https://labusinessjournal.com/featured/slickdeals/); article date unclear, possibly pre-2025).
- Revenue *(estimates, conflicting)*: $20.9M ([RocketReach](https://rocketreach.co/slickdeals-profile_b5c54e22f42e0e3d), listed for 2026) vs. $40M described as a 2023 peak ([Ora](https://ora.it.com/online-deals-platform-revenue/how-much-money-does-slickdeals-make)). Revenue mix: affiliate commissions, advertising, and merchants paying to promote deals ([LABJ](https://labusinessjournal.com/featured/slickdeals/)). It also sells retail media on first-party data ([AdExchanger](https://www.adexchanger.com/publishers/slickdeals-first-party-data-is-powering-direct-retail-media-sales/)).
- Warning sign: reported layoffs of 70 people on 2026-03-08, via TeamBlind ([Simplify](https://simplify.jobs/c/Slickdeals); single secondhand source).
- *(my calc)* $20–40M ÷ ~12M MAU ÷ 12 ≈ **$0.14–0.28 per MAU per month**.

**Brad's Deals**
- Claims 10M+ email subscribers ([Walmart Marketplace listing](https://marketplace.walmart.com/solutions-providers/bradsdeals/)) and 12M+ ([axis.bradsdeals.com](https://axis.bradsdeals.com)), up from "7M+ daily" in its 2021 media kit ([PDF](https://www-assets.bradsdeals.com/pdfs/Affiliate-Media-Kit-2021.pdf)). *(company claims)*
- Revenue *(estimates)*: $17.3M ([RocketReach](https://rocketreach.co/brads-deals-profile_b5d67b4ef42e327b)) or $35M as of Oct 2024 ([LeadIQ](https://leadiq.com/c/brads-deals/5a1d9254540000510077298d)). About 59–76 employees; describes itself as a 65-person, employee-owned company.
- *(my calc)* $17–35M ÷ 10–12M subscribers ÷ 12 ≈ **$0.12–0.29 per subscriber per month**. Even a big list earns well under $0.50 per subscriber per month.

**Affiliate commission rates (the revenue engine)**
- **Amazon Associates US standard table** (official page, undated in search results; [Amazon](https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ)): 10% Luxury Beauty / Luxury Stores Beauty / Amazon Explore; 4% "All Other Categories"; 3% Toys, Furniture, Home, Home Improvement, Lawn & Garden, Pets, Headphones, Beauty, Musical Instruments, Outdoors, Tools, Sports, Baby; 2.5% PC, PC Components, DVD & Blu-ray; 2% Televisions; 1% Amazon Fresh, Physical Video Games & Consoles, Grocery, Health & Personal Care; 0% Amazon Pay Places and Coach. Bounties of $3–25 for Prime/Audible sign-ups ([Shopify](https://www.shopify.com/blog/amazon-affiliate-marketing)).
- **2026 Amazon cuts:** Amazon quietly cut commissions by **up to 50%** for some publishers. The cuts reached the US around 2026-03-09 after starting in APAC in late 2025, and premium categories reportedly fell from ~10% to 4–5% ([Adweek](https://www.adweek.com/media/amazon-associates-affiliate-rate-cuts-publishers/), [eMarketer](https://emarketer.com/content/amazon-cuts-affiliate-commissions-by-up-50--raising-pressure-on-publishers)). Amazon says the changes affect "a tiny fraction" of associates ([Hello Partner, 2026-05-20](https://hellopartner.com/2026/05/20/affiliates-face-financial-shock-as-amazons-associates-programme-cuts-commission-rates/)). A separate operating-agreement change effective 2026-04-14 limits onsite commission to the same ASIN variant that was linked.
- **Walmart:** up to 4% ([Walmart FAQ](https://affiliates.walmart.com/faqs)); "up to 5%" on certain tech (Apr 2025). **Target:** up to 8% via Impact. **Best Buy:** cut to **0% across all categories** in April 2025 ([Marketing Brew, 2025-04-29](https://marketingbrew.com/stories/2025/04/29/broader-economic-factors-are-putting-pressure-on-best-buy-s-affiliate-program)).
- Implication *(my calc)*: a $50 average order at a 3% rate earns $1.50, so $10K/mo needs about 6,700 tracked sales per month. Deal sites rely on high volume, merchant placement fees and retail media, not on commissions alone.

**Competition:** High. Besides Slickdeals and Brad's Deals there are DealNews, Reddit r/deals-type communities, TikTok/Instagram deal creators, Honey/Capital One Shopping extensions, and retailer apps.

**Solo feasibility:** Cheap to start (a newsletter platform and an affiliate sign-up), but a general deal site is a scale game. A solo operator should pick a niche (one category, one retailer, one city).

### 1b. Paid flight-deal alerts (subscription)

**Going (formerly Scott's Cheap Flights)**
- Pricing: Limited (free), Premium **$49/yr**, Elite **$199/yr** ([Clark.com, updated Nov 2025](https://clark.com/travel/is-going-elite-membership-worth-it/amp/); [Recurdash, verified 2026-07-31](https://recurdash.com/subscription-pricing/going)). Paid plans start with a free trial; Recurdash notes the full annual fee is charged if a trial isn't cancelled before day 15.
- Members: "2+ million" (April 2025) and "trusted by 10M+ travelers since 2015" *(company claims)* ([Going newsroom](https://www.going.com/newsroom/releases/press-release-1)). Built In notes that its growth indicators rely on self-reported figures ([Built In](https://builtin.com/company/going/faq/stability-growth)).
- Revenue: ~$16.8M *(estimate)*; 2020 ~$3.8M reported ([YesPress](https://yespress.io/going)). Early growth: from 300 to 600,000 subscribers and $4M revenue in two years ([Indie Hackers podcast](https://share.transistor.fm/s/813bfd8f), roughly 2018). Founders remain controlling shareholders ([CB Insights](https://www.cbinsights.com/company/scotts-cheap-flights)). No 2025–26 acquisition found.
- App-only estimate: ~40K downloads/mo and ~$30K/mo revenue *(estimate)* ([Adapty](https://adapty.io/paywall-library/going-find-flight-deals/)). Most revenue comes through web/email, not the app.

**Thrifty Traveler**
- Sold 25,000 subscriptions at $60, with subscriptions its largest revenue source ([TCB Magazine](https://tcbmag.com/the-thrifty-traveler-is-still-flying-high/); undated). Premium raised to **$129.99/yr** (from $99.99) and Premium+ to $189.99 ([The Points Guy](https://thepointsguy.com/deals/thrifty-traveler-price-increase)). Its free daily newsletter is the funnel.

**Dollar Flight Club**
- 3M sign-ups, +20% YoY (Jan 2025 press release, [PR Newswire](https://prnewswire.com/news-releases/dollar-flight-club-unveils-new-flight-deal-algorithm-celebrates-3-million-members-302345229.html)); later "3.5M members". It sells discounted lifetime plans through StackSocial-type deal stores ([StackSocial](https://www.stacksocial.com/sales/dollar-flight-club-premium-plan-1-year-subscription)), which signals weak full-price conversion.

**Economics *(my calc)*:** $49/yr ≈ $4.08/mo per paid member. After ~3–5% payment fees, $10K/mo needs **~2,500–2,600 paid members at $49**, or **~1,000–1,300 at $99–129**. *Assumption:* if 2–5% of free subscribers convert to paid, that means ~50K–130K free subscribers at $49. A home-airport niche (one mid-size US airport) can charge less and convert better, but its market is capped.

**Usage:** Users read weekly and buy a few times a year. Retention depends on one big "win" a year paying back the fee.

**Viral:** Strong. Deal screenshots and "Paris for $350" stories spread on their own. Gift subscriptions help.

**Competition:** High nationally. Free substitutes include Google Flights price tracking and Hopper. Low–medium for hyper-local or niche segments (e.g. one airport, award/points sweet spots, a specific diaspora route).

**Legal:** Low. Main issue is auto-renewal disclosure (state ARLs). The FTC's click-to-cancel rule was vacated on 2025-07-08 ([DLA Piper](https://dlapiper.com/en-us/insights/publications/2025/07/ftcs-click-to-cancel-rule-voided)), but ROSCA and state auto-renewal laws still apply ([WilmerHale](https://www.wilmerhale.com/en/sitecore/content/whlaunch/home/research/news-publications/20250801-eighth-circuit-vacates-the-ftcs-click-to-cancel-rule-but-federal-and-state-regulators-likely-to-remain-active)).

### 1c. Price-mistake / clearance alert communities
- Paid example: "Price Hacking" on Whop at ~$65/mo with priority price-error alerts; 424 members claimed on promotional pages *(unverified)* ([Whop](https://whop.com/pricehacking/reviews/p/2//)). Free example: Hidden Clearances Discord, ~144K members ([Discord](https://discord.com/servers/hidden-clearancestm-1421581242692010106)).
- Discord takes 10% of server subscriptions ([TechCrunch 2022](https://techcrunch.com/2022/12/01/discord-opens-up-paid-subscriptions-so-servers-can-sell-premium-perks)).
- *(my calc)* $10K/mo ≈ 155–200 members at $50–65/mo.
- Skeptical notes: retailers often cancel price-error orders, so members churn after a few cancelled orders. Reselling-oriented members exhaust the deals (only so many units exist). No revenue data was found for any of these communities.

---

## 2. "Get paid to" / rewards apps

### How they make money
- Advertisers (mostly mobile-game studios, plus survey panels, fintech sign-ups and brands) pay per install, per in-game milestone (multi-event/CPE) or per action through offerwall networks. The app passes part of that payout to the user as points and keeps the rest ([Airbridge glossary](https://www.airbridge.io/glossary/offerwall); [Playio buyer's guide](https://blog.playio.co/offerwall-advertising-buyers-guide)).
- Network-to-publisher split: "typical 30–60%" per Xsolla's vendor marketing; Mistplay's publisher guide says aim for a fixed ≥70% share ([Mistplay](https://business.mistplay.com/resources/offerwall-economy-lessons)). I did not find published per-offer CPI/CPE dollar benchmarks for 2025 (the Playio example is hypothetical).
- Receipt apps (Fetch, Ibotta) are different: CPG brands pay for promotions and redemptions, plus data/insights products.

### Key companies (dated)
| Company | Revenue | Users | Notes |
|---|---|---|---|
| **Freecash (Almedia, Berlin)** | 2025: ~$330M; 2026: passed $1B revenue / $1B run rate (announced 2026-12-03) *(company claim; unclear if gross or net of user payouts)* | 60M registered (Feb 2026) → 70M+ (May 2026) → "95M users" (undefined) *(claims)* | Bootstrapped and profitable *(claim)*; $500M+ paid out to users. Downloads went from 876K (Oct 2025) to 5.5M (Jan 2026) and ~6M (Feb 2026), then declined ([Appfigures](https://appfigures.com/resources/insights/freecash-tricked-tiktok-top-app-store)). Sources: [ppc.land](https://ppc.land/freecash-owner-almedia-passes-1bn-in-2026-revenue-without-investors/), [Pulse 2.0](https://pulse2.com/freecash-surpasses-500-million-in-user-payouts-and-reaches-1-billion-annual-revenue-run-rate/) |
| **Fetch** | $500M annual run rate in Q4 2024, +65% YoY *(claim)* | 12.5M MAU *(claim, 2025)*; Sensor Tower estimates ~29M MAU (Feb 2025) | [Fetch newsroom](https://business.fetch.com/newsroom/fetch-reports-strong-momentum-for-2025) |
| **Ibotta (public, IBTA)** | FY2025 **$342.4M, −7%**; Q4 2025 $88.5M; GAAP net income $3.6M; adj. EBITDA $62.9M (18%) | Q3 2025: 18.2M redeemers (+19%), but redemptions per redeemer fell 28% | Audited. Growth comes from third-party publishers (e.g. retailer apps); its own direct-to-consumer redeemers fell 14%. [BusinessWire FY25](https://www.businesswire.com/news/home/20260225755258/en/Ibotta-Reports-Fourth-Quarter-and-Full-Year-2025-Financial-Results), [Q3](https://www.businesswire.com/news/home/20251112661377/en/Ibotta-Reports-Third-Quarter-2025-Financial-Results) |
| **Prodege (Swagbucks, MyPoints, InboxDollars)** | $200–500M *(estimate)* | 120M+ registered, ~15M MAU *(claim)*; $1.8B+ paid lifetime | [Adjust listing](https://www.adjust.com/partners/tech/prodege-llc), [TCV](https://www.tcv.com/companies/prodege), [SimilarWeb](https://www.similarweb.com/company/prodege.com) |
| **Mistplay** | $100–200M *(estimate, Mar 2026)* | "Millions of MAU"; $60M+ redeemed cumulative (as of the 2023 review) | Deloitte Fast 50 #5 (2025). [Mistplay](https://business.mistplay.com/resources/2025-in-review-for-publishers) |
| **KashKick (Besitos)** | No public figure; Inc. 5000 #22 (2025), ~8,151% growth 2021–24 | 3.5M "active members" *(claim)* vs. ~330K MAU *(AppGoblin estimate)*; $12.7M paid to members in 2025 | Bootstrapped since 2017. [YesPress](https://yespress.io/besitos-kashkick), [AppGoblin](https://appgoblin.info/apps/1667151711) |

**Revenue per user *(my calc, gross revenue)*:** Fetch $500M ÷ 12.5M MAU ÷ 12 ≈ **$3.33/MAU/mo**. Ibotta Q3 2025 $83.3M ÷ 18.2M redeemers ÷ 3 ≈ **$1.53/redeemer/mo**. Freecash $1B run rate ÷ 95M "users" ÷ 12 ≈ **$0.88 per user/mo**, which is meaningless given the undefined user metric. For an offerwall GPT app, *net* revenue after user payouts is much lower. *Assumption:* the operator keeps 30–50% of what the networks pay.

**Usage frequency:** Daily (games, surveys), which makes engagement very high.

**Viral/referral mechanics:**
- Freecash now pays a **flat $13 per referral**, replacing an older "up to 30% of referee earnings" model ([Freecash academy](https://freecash.com/academy/en/articles/7984031-how-does-the-affiliate-system-work)).
- Fetch gives the referrer and the new user ~2,000 points each after the first receipt ([Finder](https://www.finder.com/make-money-online/fetch-review)).
- Freecash's 2026 breakout came largely from **third-party affiliate TikTok ads**. Wired, Malwarebytes and TechCrunch reported that the ads were styled like "get paid to scroll TikTok" job offers. TikTok pulled some ads in Jan 2026 for financial misrepresentation ([Malwarebytes, Jan 2026](https://www.malwarebytes.com/blog/news/2026/01/get-paid-to-scroll-tiktok-the-data-trade-behind-freecash-ads)).

**Regulatory and platform risk (high):**
- **Apple removed Freecash ~2026-04-14** under guidelines 3.1.2(a) and 3.2.2 (scam practices/misleading marketing) and terminated the developer account. Google Play also removed it. The app returned to Google Play 2026-05-07 and to Apple 2026-06-17 ([MacRumors](https://www.macrumors.com/2026/04/14/apple-pulls-freecash-app/), [PocketGamer.biz](https://www.pocketgamer.biz/almedias-freecash-returns-to-apple-app-store-following-removal/)). Almedia blamed third-party affiliates.
- **Apple 3.2.2(vi)** bars making users download other apps to get rewards. Offerwall apps have been rejected for this, and referral rewards may go to the sender but not the invited person ([Apple guidelines](https://developer.apple.com/app-store/review/guidelines/), [dev forum](https://developer.apple.com/forums/thread/115883)). This is the key platform risk for any new iOS rewards app. Web-first GPT sites avoid it but lose distribution.
- **FTC:** the Tapjoy settlement (Jan 2021) over misleading in-game reward offers required monitoring advertisers and showing reward terms clearly ([TechCrunch](https://techcrunch.com/2021/01/07/ftc-settles-with-mobile-ad-company-tapjoy-over-deceptive-practices)). Earnings-claims enforcement is active: Publishing.com paid $15M on 2026-04-13 ([FTC](https://www.ftc.gov/news-events/news/press-releases/2026/04/publishingcom-pay-15-million-misleading-consumers-about-how-much-income-they-could-earn-using)). I found no 2025–26 FTC case against a rewards app specifically.
- **Privacy:** Malwarebytes flagged heavy data collection by Freecash. Freecash's BBB rating is 1.14/5 from 90 reviews.
- **Fraud/reversals:** advertisers can reverse completions for up to ~90 days, and VPNs, emulators and duplicate devices trigger reversals ([Cointiply](https://cointiply.freshdesk.com/support/solutions/articles/36000273897-what-is-a-chargeback-reversal-)). Lootably cut revenue lost to reversals from **15% to 4%** using a paid fraud vendor *(vendor case study)* ([Verisoul](https://www.verisoul.ai/customer-stories/how-lootably-cut-reversals-from-15-to-4-with-verisoul)). Payout fraud (fake accounts cashing out) is a separate cost ([Tremendous](https://www.tremendous.com/blog/payout-fraud-rewards-apps/)).
- **Payment processing:** Tremendous: gift cards free; PayPal/Venmo/Cash App/ACH 4–6% ([Tremendous](https://tremendous.com/products/monetary-options)). Tango Card: about $0.25 per PayPal payout per a reseller doc; 3.5% if funded by credit card ([Tango](https://tangocard.com/pricing)). PayPal Payouts direct: typically ~2% with caps ([PayPal dev docs](https://developer.paypal.com/payouts/fees.md)). The operator must prefund payouts before advertisers pay, which ties up working capital.

**Solo feasibility with $1,500: low.** You can plug offerwall SDKs into a web GPT site cheaply, but you then compete with Freecash, Prodege and KashKick for the same paid traffic. You eat reversals and fraud, prefund payouts and carry FTC/app-store exposure. *(rough, assumption-heavy)* $10K/mo net needs ~5K–20K monthly active earners at $0.50–2.00 net each.

---

## 3. Side-hustle money tools

### 3a. Reseller scanners / price lookup for thrift flippers
- **Incumbents and free substitutes:** the eBay app (barcode scan plus AI "Magical Listing": photo → AI-filled listing; next generation announced on the Q4 2025 call) ([Value Added Resource](https://www.valueaddedresource.net/ebay-ai-magical-listing-revisited/), [Digital Commerce 360, 2026-11-11](https://www.digitalcommerce360.com/2026/11/11/ebay-visual-identification-magical-listing-tool/)); the Amazon Seller app (free with a seller account); Google Lens (free visual search).
- **Paid tools:** ScoutIQ (books/Amazon) $14/mo Live-only or $44/mo Database+Live; "10,000+ sellers" *(claim)*; also bundled in Threecolts Seller 365 at $69/mo ([ScoutIQ](https://scoutiqd.zendesk.com/hc/en-us/articles/115010773928-Plans-and-Pricing)).
- **AI photo-scanner wave, 2025–26 (very crowded):** ResalePal, FlipSnap ($4.99/wk or $24.99/yr), Value AI ($12.99/mo), Resell Scanner, Hero, Pocket Pricer, ThriftFlip, ThriftHaul, Price Snap, ThriftAI, ThriftLens, Cluzy and others ([App Store search results](https://apps.apple.com/us/app/-/id6758391820)). ThriftAI: ~113K installs, ~16.9K MAU, <$10K/mo revenue *(AppGoblin estimate)* ([AppGoblin](https://appgoblin.info/apps/com.fulcra.thriftai)). Underpriced AI (solo founder): credits from $3, $5/mo starter; organic sessions went from 2 (Jan) to ~1,300 (Mar 2026) ([Indie Hackers](https://www.indiehackers.com/product/underpriced-ai)).
- **Usage:** high during sourcing trips (many scans per trip), weekly for active flippers. The hobbyist segment churns.
- **Viral:** haul videos on TikTok/YouTube; a creator affiliate share is the natural lever.
- **Competition:** very high; LLM vision APIs make the product easy to clone, so there is no moat.
- **Solo feasibility:** medium. Building it is easy; differentiating and paying for vision-API calls per scan are not.
- **$10K/mo:** ~1,200–2,000 paying subscribers at $5–10 net after App Store fees (15% small-business rate). *(my calc)*

### 3b. Matched betting / bonus guides (US)
- US "matched betting" is really sportsbook promo conversion plus +EV/arbitrage tools. OddsJam claims promo conversion efficiency of 95–98% *(review-site claim)*. One Trustpilot reviewer paid **$3,000/yr** ([Rotowire](https://www.rotowire.com/betting/oddsjam-review), [Trustpilot](https://www.trustpilot.com/review/oddsjam.com?page=2)). No OddsJam revenue was found.
- **Legal risk: high.**
  - In New Jersey, affiliates paid by CPA or revenue share need a casino service industry (CSIE) ancillary license; flat-fee affiliates need vendor registration ([NJ DGE due-diligence letter](https://www.nj.gov/oag/ge/docs/Forms/AffiliateDueDiligenceLetter.pdf), [iGB](https://www.igbaffiliate.com/en/articles/regulation-compliance/the-licence-lowdown-which-us-states-are-worth-it-for-affiliates)).
  - Sweepstakes casino bans: California AB 831 (signed 2025-10-11, effective 2026-01-01) extends liability to vendors; Montana, Connecticut, New Jersey and Nevada have also acted ([ZwillGen](https://www.zwillgen.com/gaming/californias-ab-831-bans-sweepstakes-casinos-expands-liability-vendors/), [iGB 2025 review](https://igamingbusiness.com/legal-compliance/2025-sweepstakes-casinos-year-in-review/)).
  - Sportsbooks limit bonus-only accounts. Massachusetts requires explanations of account limits from 2026-06-01 ([Gambling.com](https://www.gambling.com/us/news/massachusetts-first-state-to-make-sportsbooks-explain-account-limits)).
- **Verdict:** poor solo start because of licensing cost and complexity, plus reputational and problem-gambling exposure.

### 3c. Cashback-stacking guides
- Rakuten: "trusted by 17M members" *(claim)*; $4.6B cash back paid since 1999 (Feb 2025); Rakuten+ is a $100/yr tier with ≥10% back at participating retailers ([Rakuten press](https://global.rakuten.com/corp/news/press/2025/0205_01.html), [Glossy](https://www.glossy.co/beauty/sephora-strategies-with-a-rakuten-partnership-sephora-hopes-to-buy-customer-loyalty-for-10-cash-back/)).
- **Extension litigation:**
  - Honey: an influencer class action was filed Jan 2025; the initial suit was dismissed Nov 2025 for lack of a cognizable injury; other suits continue ([Bloomberg Law](https://news.bloomberglaw.com/litigation/paypals-honey-sheds-influencers-affiliate-link-hijacking-suit)).
  - Capital One Shopping: a similar suit was largely not dismissed and was settled (preliminary approval ~2025-12-18) ([ABA Banking Journal](https://bankingjournal.aba.com/2026/01/virginia-district-court-grants-preliminary-approval-for-settlement-in-influencer-lawsuit-against-capital-one/)).
  - The Chrome Web Store barred extensions from claiming affiliate commissions without giving a discount (March 2025) ([Wikipedia: PayPal Honey](https://en.wikipedia.org/wiki/PayPal_Honey)).
- **Implication:** a guide or content business (not an extension) is the safe form. Its economics match deal newsletters (1a).

---

## 4. Bill / subscription savings and refund finders

### 4a. Rocket Money (formerly Truebill)
- Owned by Rocket Companies. "10M+ members" *(claim)* ([rocketmoney.com/about](https://rocketmoney.com/about)). Paying subscribers ~4.46–4.50M in Q2–Q3 2025, with ~$88.3M subscription revenue per quarter ⇒ **~$6.57 per subscriber per month**. These figures are a third-party blog's reading of the 10-Qs and were *not verified* against the filings ([Recurdash](https://recurdash.com/blog/how-much-does-rocket-money-cost)). It hit 1M premium members in 2021 ([Rocket Money blog](https://www.rocketmoney.com/company-updates/1-million-premium-users)).
- Bill negotiation success fee: **30–60% of first-year savings**; no success fee on Premium+ (~$15/mo) ([Penny Hoarder](https://www.thepennyhoarder.com/budgeting/rocket-money-review/), [Rocket Money help](https://help.rocketmoney.com/en/articles/2217739-how-much-does-truebill-cost)).
- It got a growth boost from absorbing Mint users after Mint shut down ([Rocket Money](https://www.rocketmoney.com/company-updates/a-new-era-rocket-money-welcomes-mint-users)). It has a referral program ([terms](https://www.rocketmoney.com/referral-terms-conditions)).

### 4b. Bill negotiation peers
- **Trim:** acquired by OneMain Financial in April 2021 (not OnePay); now "OneMain MyMoney". Bill negotiation is for OneMain loan/card customers only, and there is no standalone app ([BusinessWire 2021](https://www.businesswire.com/news/home/20210426005825/en/OneMain-Acquires-Customer-Focused-Financial-Wellness-Fintech-Trim), [MoneyCrashers](https://www.moneycrashers.com/onemain-mymoney-review/)).
- **BillShark:** **40% of total savings, capped at 2 years** ([BillShark help](https://billshark.freshdesk.com/support/solutions/articles/6000044197-how-much-does-it-cost-)); 35% on some partner pages. Complaints about "unexpected" 40% charges (Nov 2025, Trustpilot). Others include Kudos and Consumer Reports' bill negotiator.
- **Economics *(assumption)*:** a typical win saves ~$100–200/yr on one bill, so a 40% fee ≈ $40–80 one-off. $10K/mo needs ~170–250 successful negotiations per month, i.e. a call-center workload. AI voice agents could automate the calls, but carriers increasingly require account-holder verification.
- **Legal:** you need written authorisation to act on accounts; surprise fees are the top complaint. The FTC's final order against DoNotPay ("robot lawyer"; $193K; approved 2025-01-16, announced 2025-02-11) shows the FTC will police AI claims in consumer-savings services ([FTC](https://ftc.gov/system/files/ftc_gov/pdf/2323042_donotpay_decision_and_order_0.pdf)). Bank-data access via aggregators costs money and raises security expectations.

### 4c. Refund finders (price adjustment)
- **Paribus:** acquired by Capital One in Oct 2016 and folded into Capital One Shopping's Price Protection, which was **paused in January 2023** ([Wikipedia](https://en.wikipedia.org/wiki/Paribus), [TechCrunch 2016](https://techcrunch.com/2016/10/06/capital-one-acquires-online-price-tracker-paribus/)). The model broke because it depended on retailer price-match policies and **credit-card price-protection benefits**, which most major issuers dropped in the late 2010s (as far as I know; not re-verified in this session).
- **Earny:** raised $9M in 2017; a 2024 review says price protection is paid-only. No shutdown confirmed, and current status is unclear ([TechCrunch 2017](https://techcrunch.com/2017/12/05/earny-raises-9m-to-refund-your-purchases-when-prices-drop/)).
- **What is working in 2025–26: narrow, policy-backed niches.** Costco adjusts prices within its 30-day window, and a cluster of third-party apps now tracks purchases from receipts and alerts users to drops:
  - CostPal (ad-supported), CostRefund, Savora, PriceBuddy, Repricey, CostLow, Droply (Chrome), Kiko ($3.99/mo) ([Krazy Coupon Lady](https://thekrazycouponlady.com/tips/money/costco-companion-app-review), [Hip2Save](https://hip2save.com/deals/costpal-app/), [Adapty paywall library](https://adapty.io/paywall-library/costpal/)).
  - Most only alert; the user still claims the adjustment in-store or online.
- **$10K/mo *(my calc)*:** ~2,500–3,000 paid users at ~$4/mo, or an ad/affiliate model at large scale. Competition is medium and rising fast. Risk: retailers can change their policy (the single point of failure that killed Paribus's card-based model).

---

## 5. Added models worth considering

### Class-action settlement finder (newsletter + site)
- Users want to know "which settlements can I claim money from". Posts about well-known brand settlements spread fast. Penny Hoarder runs monthly roundups ([Penny Hoarder](https://www.thepennyhoarder.com/make-money/class-action-lawsuit/)).
- **Revenue:** attorney lead generation and advertising. Top Class Actions says it delivers "tens of thousands of leads per month" to PI/mass-tort/class-action attorneys and sells placement in "Open Settlements" ([Top Class Actions advertising](https://topclassactions.com/work-with-us/aaj)), plus display ads.
- **Market:** settlement dollars were $66B (2022), $51.4B (2023), $42B (2024) and $21.77B in H1 2025 ([Duane Morris](https://blogs.duanemorris.com/classactiondefense/?p=2254)), so there is a steady flow of claimable settlements.
- **Competition:** medium–high (Top Class Actions, ClassAction.org, Open Class Actions, personal-finance blogs).
- **Solo feasibility:** high, since it is research + writing + newsletter. The angle is a niche: settlements by state, no-proof-of-purchase claims only, or deadline reminders via SMS/email.
- **Legal:** attorney-advertising rules if you sell leads; must not give legal advice; deadline accuracy matters.
- **$10K/mo:** *(assumption: $20–35 display RPM)* ~300K–500K pageviews/mo from ads alone; far fewer users if lead-gen deals are signed.

### Bank-bonus / card-bonus trackers
- Doctor of Credit is the reference site and explicitly does not use affiliate links for bank accounts/cards ([Doctor of Credit](https://www.doctorofcredit.com/doctor-of-credit-bank-account-credit-card-bonuses/)). It earns from display ads.
- Credit card affiliate programs are gated to large publishers, so this is hard for a newcomer to monetise beyond ads. Competition is high.

---

## Cross-cutting observations (skeptical)

1. **"Make money" is where growth is explosive and riskiest.** Freecash went from ~$330M (2025) to a ~$1B run rate (2026) *(claim)*, but did it through affiliate ads that Apple, Google and TikTok all acted against. The model rewards aggressive marketing, which is where regulators and platforms look.
2. **"Save money" products monetise better through subscriptions than affiliates.** A $49–130/yr flight-deal or alert subscription earns ~$4–11 per paying member per month. A free deal list earns ~$0.12–0.30 per subscriber per month, and affiliate rates were cut in 2025–26 (Amazon, Best Buy).
3. **Policy dependence kills savings tools.** Paribus died when card price protection disappeared, and Best Buy's affiliate rate went to zero. Any product built on one retailer's or platform's policy needs a backup.
4. **The viral loop is the visible win:** "I got $X back / flew for $Y / found a $Z settlement". Referral bonuses work only when the platform has margin to fund them. Fetch, Freecash and Rocket Money all pay for referrals; a solo operator can instead offer free months.
5. **Data quality warning:** most user and revenue figures here are company claims or vendor estimates. The audited figures are Ibotta's (SEC filings) and, via secondhand reading, Rocket Money's. Freecash's "$1B" is self-reported, and it is unclear whether it is gross or net of user payouts.
