# Virality Science and Durable-Growth Benchmarks for Consumer and Prosumer Products (focus: AI products, 2025–2026)

Research conducted 2026-12-01. Method note: the session's network blocked direct page fetches of revenuecat.com and a16z.com (DNS refused by the sandbox proxy), so RevenueCat and a16z figures below come from search-engine extracts of those pages plus secondary coverage (TechCrunch, SaaStr, ppc.land, etc.). Where a figure comes only from a secondary site, it is marked "(secondary)". Items that are well-known background but were NOT verified in this session are labelled "[background, unverified this session]" and kept out of Cited Findings.

---

## 1. Viral coefficient (K-factor) and viral cycle time

### Takeaway
K = (invites sent per user) x (conversion rate of invites); sustained K > 1 is rare and most products sit at 0.15–0.7. Cycle time matters as much as K: a sub-1 K with a fast loop can out-grow a higher K with a slow loop. Virality is best treated as a multiplier on paid/organic acquisition, not a standalone engine.

### Cited Findings
- Vendor benchmark bands (2025–2026, not peer-reviewed): ~0.15–0.25 typical for SaaS; 0.5–0.7 "good" for referral programs; 1.0–1.5 "strong viral, rare"; 2.0+ "very rare". Dropbox cited at ~0.6–0.7 with incentives (unverified against Dropbox data) — [Founderpath viral coefficient calculator](https://founderpath.com/viral-coefficient-calculator); [UserJot](https://userjot.com/tools/viral-coefficient-calculator/description)
- "Most products never achieve K > 1.0 sustained over time"; sustained K > 1 described as "exceptionally rare" — [Saxifrage, Modeling viral growth](https://www.saxifrage.xyz/post/modeling-viral-growth); [eChai Ventures](https://echai.ventures/startingup/retention-referral/what-s-a-viral-coefficient-and-is-chasing-a-k-factor-above-1-realistic-for-my-kind-of-product)
- Cycle-time illustration: K = 0.8 with a 2-day cycle grows far faster in practical time windows than K = 1.2 with a 30-day cycle; K 1.2 at 3-day cycles beats K 1.3 at 30-day cycles — [UserJot](https://userjot.com/tools/viral-coefficient-calculator/description); [FourWeekMBA](https://fourweekmba.com/viral-coefficients-k-factor-the-mathematics-of-exponential-growth/)
- Amplitude argues "going viral is overrated" — viral spikes without retention do not compound — [Amplitude blog](https://amplitude.com/en-us/blog/going-viral-is-overrated.md)
- Viral loops decay: growth-loop click-through rates diminish over time ("stale loops"), and viral growth slows as products mature; small changes in each loop step multiply into large outcome differences — [Cold Start Problem summary, Andrew Clark](https://andrewclark.co.uk/product-book-summaries/the-cold-start-problem); [Business Book Club summary](https://businessbookclub.substack.com/p/free-book-summary-the-cold-start)
- 2025 AI example of a K>>1 burst: OpenAI's GPT-4o image generation (March 2025, "Ghibli" trend) added ~1M users per hour at peak (a16z, 2025) — [a16z State of Consumer AI 2025](https://a16z.com/state-of-consumer-ai-2025-product-hits-misses-and-whats-next/); ChatGPT added nearly 12M new downloads in the four weeks after the launch (Appfigures via Android Authority, 2025) — [Android Authority](https://www.androidauthority.com/openai-chatgpt-ghibli-viral-trends-more-revenue-gemini-nano-banana-3663450/)
- Burst spill-over: Remini daily downloads went from <15,000 to ~600,000 within 10 days riding the Ghibli trend (Insightrackr, 2025) — [Insightrackr](https://blog.insightrackr.com/en/docs/AI-Image-Apps-Drove-Viral-Growth-with-Ghibli-Style-Trends)
- Burst without retention: Sora app (Oct 2025) passed 12M+ global downloads but Sensor Tower estimated D30 retention below 8% (cited by a16z, late 2025) — [a16z State of Consumer AI 2025](https://a16z.com/state-of-consumer-ai-2025-product-hits-misses-and-whats-next/)

### Inferences
- Why K > 1 is short-lived (mechanism): K is a product of a fixed addressable pool and an invite-conversion rate; as the reachable network saturates and novelty fades, invite volume and conversion both fall, so K regresses below 1. Ghibli/Sora/Remini 2025 show the modern shape: a days-to-weeks burst driven by a shareable output, followed by retention determining whether anything is left.
- For a "formula", effective growth ≈ base acquisition x 1/(1−K) (for K<1) — a K of 0.5 doubles every paid/organic user; this is the realistic target, not K>1. [background math, standard geometric series]
- Fast cycle time (output shareable in seconds, recipient can try without signup) is the controllable lever for AI products.

### Gaps
- No peer-reviewed cross-industry dataset of measured K-factors found; all bands are vendor/blog estimates.
- Classic examples (Hotmail "PS I love you" footer, PayPal's $10–20 referral bonuses, Dropbox's 3900% referral growth) are well-known but were not re-verified this session [background, unverified].

---

## 2. Growth loops vs funnels; network effect types

### Takeaway
The dominant 2020s framework (Reforge / Andrew Chen) holds that durable growth comes from closed loops where a user's output becomes the next user's input (content, invite, or paid-reinvestment loops), versus linear funnels that need constant top-of-funnel spend. Chen's "Cold Start Problem" adds that networked products must first build a self-sustaining "atomic network" before scaling.

### Cited Findings
- Cold Start Problem (Andrew Chen, a16z, 2021): an "atomic network" is the smallest stable network that can grow on its own (e.g., Slack's early three-person teams); once built, teams "copy and paste" it until a tipping point, where referral bonuses and growth hacks help — [Andrew Clark summary](https://andrewclark.co.uk/product-book-summaries/the-cold-start-problem); [Francesca Cortesi](https://www.francescacortesi.com/blog/my-main-takeaways-from-andrew-chens-the-cold-start-problem)
- Chen splits network effects into three forces: Acquisition effect (viral growth, "land and expand"), Engagement effect, and Economic effect — [Medium/Twos summary](https://medium.com/twosapp/the-cold-start-problem-how-to-start-and-scale-network-effects-by-andrew-chen-813f0668c70f); [Business Book Club](https://businessbookclub.substack.com/p/free-book-summary-the-cold-start)
- Late-stage warning in Chen's framework: loops hit "the ceiling" through saturation and diminishing click-through ("Law of Shitty Clickthroughs") — [Andrew Clark summary](https://andrewclark.co.uk/product-book-summaries/the-cold-start-problem)

### Inferences
- Most viral AI apps of 2025 are single-player tools with an Acquisition loop only (output shared to social), not true network effects; they lack the Engagement/Economic effects that make retention improve as users join. That explains the burst-then-fade pattern (Section 1, Section 4).
- A durable "viral formula" should pair (a) a content/output loop for acquisition with (b) a reason the product gets better with more users or more personal data (engagement effect), else expect AI-tourist churn.

### Gaps
- Reforge's growth-loop taxonomy (viral, content/UGC, paid, sales loops) and NFX's network-effects map (NFX lists 16 types, e.g., direct, 2-sided marketplace, data, personal utility) are well-known [background, unverified this session]; primary pages were not reached.
- a16z consumer team's 2025–2026 essays on AI-native network effects were not retrievable (a16z.com blocked).

---

## 3. What gets shared: STEPPS, emotion/arousal research, "the output is the ad"

### Takeaway
The best academic evidence (Berger & Milkman 2012) says arousal, not just positivity, drives sharing: awe, anger and anxiety increase sharing; sadness decreases it. For AI products in 2025, the shareable artifact (a stylized photo, a video) acted as the ad — Ghibli images and Sora videos produced the year's largest download spikes.

### Cited Findings
- Berger & Milkman, "What Makes Online Content Viral?", Journal of Marketing Research (2012): analysed ~7,000 New York Times articles for most-emailed status, plus lab experiments. High-arousal positive (awe) and negative (anger, anxiety) emotions increase virality; low-arousal (sadness) decreases it; positive content is more viral than negative overall, but valence alone does not explain it — [Wharton PDF](https://faculty.wharton.upenn.edu/wp-content/uploads/2011/11/Virality.pdf); [Northeastern copy](https://cssh.northeastern.edu/pandemic-teaching-initiative/wp-content/uploads/sites/43/2020/09/What-Makes-Online-Content-Viral.pdf)
- Anger or awe gave the biggest increase in odds of reaching the most-emailed list; awe was the only emotion that outpaced anger — [Smithsonian](https://www.smithsonianmag.com/science-nature/what-emotion-goes-viral-fastest-180950182/); [Scientific American](https://www.scientificamerican.com/article/the-secret-to-online-success-what-makes-content-go-viral/)
- "Output is the ad" evidence (2025): GPT-4o image generation (Ghibli trend) at ~1M new users/hour at peak — [a16z](https://a16z.com/state-of-consumer-ai-2025-product-hits-misses-and-whats-next/); image and video features increased downloads on average 6.5x the usual (Appfigures data via Android Authority) — [Android Authority](https://www.androidauthority.com/openai-chatgpt-ghibli-viral-trends-more-revenue-gemini-nano-banana-3663450/); the Ghibli wave also drew copyright criticism — [CNN, 2025-03-27](https://edition.cnn.com/2025/03/27/style/chatgpt-studio-ghibli-ai-images-intl-hnk/index.html)

### Inferences
- Mapping to Berger's STEPPS (Social currency, Triggers, Emotion, Public, Practical value, Stories): AI image/video outputs score on Social currency (self-presentation), Emotion (awe/humor), and Public (output is visible and branded/recognisable). Practical-value tools (budgeting, safety) rarely produce shareable public output, so they need other loops (referral, B2B2C, search).
- Output-as-ad loops need: (1) the output is identity-flattering or awe-inducing, (2) the style is recognisable as coming from the product, (3) a recipient can recreate it in one step.

### Gaps
- STEPPS framework (Berger, Contagious, 2013) not fetched directly this session; framework definition above is [background, unverified this session].
- Exact effect sizes from Berger & Milkman (e.g., odds ratios per SD of awe/anger) were not extracted from the full paper.
- No academic study found specifically measuring AI-generated-output sharing rates.

---

## 4. Retention benchmarks: durable vs fad; AI vs non-AI

### Takeaway
AI apps monetize better up front but retain worse. RevenueCat 2026 (published ~March 2026): AI apps earn ~41% more revenue per user but 12-month retention is 21.1% (annual plans) vs 30.7% for non-AI, and 6.1% vs 9.5% on monthly plans. a16z recommends measuring AI retention from M3 (after "AI tourists" leave) rather than M0. Classic "great" bars: 6-month retention of 45% for consumer social, 50% for consumer transactional.

### Cited Findings
- RevenueCat State of Subscription Apps 2026: dataset ~115,000 apps, >$16B revenue (secondary sources; one cites 75,000+ developers and >$11B, possibly an earlier edition) — [RevenueCat SOSA 2026](https://www.revenuecat.com/state-of-subscription-apps); [SaaStr](https://saastr.com/the-top-10-learnings-from-revenuecats-state-of-subscription-apps-how-115000-mobile-apps-deliver-16b-in-revenue-whats-working-whats-quietly-killing-growth)
- AI apps = 27.1% of apps across categories; earn ~41% more revenue per user — [ppc.land](https://ppc.land/ai-apps-earn-41-more-per-user-but-churn-30-faster-revenuecat-finds/); [TechCrunch, 2026-03-10](https://techcrunch.com/2026/03/10/ai-powered-apps-struggle-with-long-term-retention-new-report-shows)
- 12-month subscriber retention, AI vs non-AI: annual plans 21.1% vs 30.7%; monthly plans 6.1% vs 9.5%; weekly plans 2.5% vs 1.7% (AI only leads on weekly) — [TechCrunch](https://techcrunch.com/2026/03/10/ai-powered-apps-struggle-with-long-term-retention-new-report-shows); [ppc.land](https://ppc.land/ai-apps-earn-41-more-per-user-but-churn-30-faster-revenuecat-finds/)
- Churn gap stated as "30% faster" (ppc.land headline) vs "36% faster" (RevenueCat blog per search extract) — conflict unresolved — [ppc.land](https://ppc.land/ai-apps-earn-41-more-per-user-but-churn-30-faster-revenuecat-finds/); [RevenueCat blog](https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026)
- AI apps reportedly have higher refund rates, and the AI retention gap holds across both hard-paywall and freemium models (secondary) — [geoly.ai](https://www.geoly.ai/blog/ai-apps-retention-revenuecat-report)
- RevenueCat data show subscription growth concentrating at the top (winner-take-most) — [Subscription Insider](https://www.subscriptioninsider.com/blog/revenuecat-data-shows-subscription-app-growth-concentrating-at-the-top-news)
- a16z "Retention Is All You Need" (2025): proposes M12/M3 ratio instead of M12/M0, because M3 is the base after "AI tourists" churn; benchmarks drawn from dozens of AI companies with >$1M ARR — [a16z](https://a16z.com/ai-retention-benchmarks/). Critics call the M3 rebase defensible but "self-servingly flattering" and hard to compare with M0 benchmarks — [tldl.io](https://www.tldl.io/blog/ai-retention-habit-formation)
- a16z State of Consumer AI 2025: ChatGPT paid-user M12 retention ~68% vs Gemini ~57% (recent cohorts); desktop M12 user retention ChatGPT ~50% vs Gemini ~25% — [a16z](https://a16z.com/state-of-consumer-ai-2025-product-hits-misses-and-whats-next/) (via search extract)
- Sora app D30 retention <8% (Sensor Tower estimate cited by a16z, 2025) — [a16z](https://a16z.com/state-of-consumer-ai-2025-product-hits-misses-and-whats-next/)
- Lenny Rachitsky & Casey Winters survey (~20 growth leaders, 2020): 6-month user retention good/great — consumer social 25%/45%; consumer transactional 30%/50%; consumer SaaS ~40%/~70%. Authors say this is a venture-scale bar, not required for PMF — [Lenny on X](https://x.com/lennysan/status/1270358819978178563?lang=en); [growthmarkt](https://growthmarkt.com/blog/good-retention-rate-benchmarks/)
- Lenny (2022): ">50% DAU/MAU or >50% D30 retention is excellent" for consumer (quoting @mvernal) — [Lenny on X](https://x.com/lennysan/status/1518975978927628296)
- Cross-industry mobile averages 2025–2026: ~25–26% D1, ~11–13% D7, ~5–7% D30 (aggregator, source unclear) — [Scilla Studio](https://scilla.studio/insights/consumer-app-benchmarks-2026/); a frequently repeated (unverified) split: top consumer social 60%+ D1 / 40%+ D7 / 25%+ D30 vs average 35/15/8 — [Omega Point](https://omegapoint.systems/retention)

### Inferences
- Practical "durable vs fad" thresholds for a formula: D30 ≥ 20–25% (vs ~5–7% average and Sora's <8%), 6-month ≥ 25–30%, and a flattening curve after M3. A viral spike with D30 < 10% is a fad signature.
- The AI retention penalty (roughly one-third lower 12-month retention) is consistent with a16z's "AI tourist" concept: novelty-driven sign-ups who never form a habit. Products that become a workflow or store personal data (ChatGPT paid at 68% M12) escape it.
- Weekly plans are the one place AI wins, consistent with novelty buyers who pay briefly — high revenue, low durability.

### Gaps
- Could not open the primary RevenueCat 2026 PDF or a16z retention table to confirm exact M12/M3 "good/great" values; secondary sources conflict (50–65% vs 15–25%).
- No verified 2025–2026 D1/D7/D30 source from Adjust/AppsFlyer/Sensor Tower obtained directly.
- RevenueCat 2025 edition AI vs non-AI numbers not separately retrieved.

---

## 5. Monetization benchmarks: trial-to-paid, hard vs soft paywall, pricing

### Takeaway
RevenueCat 2026: hard paywalls convert ~5x better by Day 35 (median 10.7% vs 2.1% freemium) and earn far more per install, while 1-year subscriber retention is nearly identical (27% vs 28%). Longer trials (17–32 days) convert better than very short ones.

### Cited Findings
- Median Day-35 download-to-paid: hard paywall 10.7% (top 10% reach 38.7%) vs freemium 2.1% (RevenueCat 2026, via secondary) — [tasu.ai](https://tasu.ai/library/hard-paywall-vs-free-trial-conversion); [buildmvpfast](https://www.buildmvpfast.com/blog/hard-paywall-vs-free-trial-revenuecat-indie-app-2026)
- Trend: hard-paywall D35 conversion fell from 12.1% (2025 report) to 10.7% (2026); freemium flat at 2.1% — [buildmvpfast](https://www.buildmvpfast.com/blog/hard-paywall-vs-free-trial-revenuecat-indie-app-2026)
- Freemium catches up later: by week six, freemium converts 22.9% of that cohort vs 15.3% for hard paywall (secondary) — [snappai](https://snappai.co/blog/hard-paywall-vs-freemium)
- 1-year subscriber retention: hard paywall 27% vs freemium 28% — [tasu.ai](https://tasu.ai/library/hard-paywall-vs-free-trial-conversion)
- Revenue per install: ~$3.09 (hard) vs $0.38 (freemium) by Day 60; SaaStr cites Day 14 $2.32 vs $0.27 — [SaaStr](https://saastr.com/the-top-10-learnings-from-revenuecats-state-of-subscription-apps-how-115000-mobile-apps-deliver-16b-in-revenue-whats-working-whats-quietly-killing-growth); [buildmvpfast](https://www.buildmvpfast.com/blog/hard-paywall-vs-free-trial-revenuecat-indie-app-2026)
- Trial-to-paid by trial length: 17–32 day trials convert 42.5% vs 25.5% for trials ≤4 days (RevenueCat 2026, secondary) — [buildmvpfast](https://www.buildmvpfast.com/blog/hard-paywall-vs-free-trial-revenuecat-indie-app-2026)
- AI apps: ~41% higher revenue per user than non-AI (RevenueCat 2026) — [TechCrunch](https://techcrunch.com/2026/03/10/ai-powered-apps-struggle-with-long-term-retention-new-report-shows)
- Viral-trend monetization: Ghibli/4o image trend generated meaningful extra ChatGPT revenue (Appfigures via Android Authority, 2025) — [Android Authority](https://www.androidauthority.com/openai-chatgpt-ghibli-viral-trends-more-revenue-gemini-nano-banana-3663450/)
- Caveat: RevenueCat measures download-to-paid at D35 (all installs), not trial-to-paid; not comparable to Adapty/Superwall numbers; dataset is mostly mobile B2C — [buildmvpfast](https://www.buildmvpfast.com/blog/hard-paywall-vs-free-trial-revenuecat-indie-app-2026)

### Inferences
- For viral traffic (low-intent, curiosity-driven), a hard paywall monetizes the spike before AI-tourist churn; freemium is better where the free output itself drives the loop (output-as-ad needs free generations to circulate). A common hybrid: free share-worthy output with watermark/branding, paywall on volume/quality.
- Because hard and freemium have similar 12-month retention, the paywall choice mainly shifts how much of a viral spike is converted to cash, not durability.

### Gaps
- No verified median price points (weekly/monthly/annual) for viral AI apps found this session.
- Cal AI and other 2025 viral AI app revenue figures not found in results.
- Trial-to-paid medians (as distinct from download-to-paid) not retrieved from the primary report.

---

## 6. Trust-sensitive products (safety, money, health, minors): blow-up risk

### Takeaway
2025–2026 cases show that a viral trust-sensitive app can turn growth into liability within weeks: Tea's July 2025 breach (~72K images including ~13K IDs/selfies) produced 10+ class actions; Character.AI settled family wrongful-death/harm suits in January 2026 and faces a state AG suit and an FTC 6(b) inquiry into AI companions.

### Cited Findings
- Tea app (women's dating-safety app, viral #1 on App Store in July 2025) breach exposed ~72,000 images: ~13,000 verification selfies and photo IDs plus ~59,000 images from posts/comments/DMs — [NPR, 2025-08-02](https://www.npr.org/2025/08/02/nx-s1-5483886/tea-app-breach-hacked-whisper-networks); [Cybernews](https://cybernews.com/security/users-sue-tea-app-over-data-breach/)
- At least 10 class-action suits filed in federal and state courts; claims include negligence, breach of implied contract, misrepresentation of its "delete IDs after verification" policy; Illinois suits invoke BIPA (biometric privacy); four suits sought $5M each; a law professor suggested exposure could reach hundreds of millions — [NBC News](https://www.nbcnews.com/tech/social-media/10-women-sued-tea-app-photos-hacked-leaked-online-rcna222880); [ID Tech](https://idtechwire.com/data-breach-lawsuits-target-dating-app-tea-amid-rising-biometric-privacy-concerns/); [Wikipedia: Tea (app)](https://en.wikipedia.org/wiki/Tea_(app))
- Character.AI and Google agreed a confidential settlement on 2026-01-07 of Garcia v. Character.AI (teen suicide case) plus other family suits (Colorado, New York, Texas), after a May 2025 ruling let claims proceed toward trial — [Prompt20 analysis](https://blog.prompt20.com/posts/garcia-v-character-ai-ruling/); [CourtDocket](https://courtdocket.org/character-ai-lawsuit-setzer-death-google-role-and-settlement/)
- Kentucky AG filed what it called the first state lawsuit against an AI chatbot company over harm to children, seeking civil penalties — [Lumien AI news](https://lumienai.com/news/character-ai-lawsuits-settlement-google-kentucky-teen-restrictions)
- FTC issued Section 6(b) orders to seven AI companion/chatbot companies including Character Technologies on 2025-09-11 (fact-finding study, not an enforcement action) — [FourWeekMBA tracker](https://fourweekmba.com/ai-chatbot-lawsuits-tracker/); [Companionwise](https://companionwise.com/guides/ai-companion-apps-and-regulation-what-to-know/)
- Unverified/conflicting: one tracker claims Character.AI filed Chapter 11 in Oct 2026; another claims a ~$150M settlement fund. Neither confirmed by detailed sources (which report undisclosed terms) — [FourWeekMBA](https://fourweekmba.com/ai-chatbot-lawsuits-tracker/); [Lawfold](https://lawfold.com/character-ai-lawsuit-2/)

### Inferences
- Virality amplifies trust risk: a viral surge multiplies the stored sensitive data (IDs, biometrics, minors' chats) before security and policy mature; Tea's breach came days after its virality peak.
- Products touching minors, biometrics, money or health face statutory per-person damages (BIPA, COPPA) that scale with user count — the same multiplier as virality, but on liability.
- A "viral formula" should treat data minimization, age gating and verified deletion as prerequisites, not features.

### Gaps
- No COPPA penalty against an AI app in 2025–2026 was found in results; FTC COPPA actions in this period not retrieved.
- No quantitative data on user churn or revenue loss after breaches in consumer apps.
- Fintech/health AI app enforcement cases (e.g., FTC health-data actions) not searched for budget reasons.

---

## 7. Distribution channel shifts 2025–2026

### Takeaway
New channels emerged: OpenAI's Apps SDK (Oct 2025) put third-party apps inside ChatGPT (800M+ weekly users at launch) with a directory opened for submissions in late 2025; AI-search referrals doubled year on year but remain ~1% of web traffic, while converting at or above Google organic. Short-form UGC trends (Ghibli, Sora) remained the biggest spike drivers.

### Cited Findings
- OpenAI announced apps in ChatGPT and the Apps SDK (preview, built on Model Context Protocol, open-sourced) on 2025-10-06, citing 800M+ ChatGPT users — [OpenAI: Introducing apps in ChatGPT](https://openai.com/index/introducing-apps-in-chatgpt/)
- OpenAI opened developer submissions; approved apps appear in an in-product directory (tools menu or chatgpt.com/apps); apps that "resonate" may be featured or recommended by ChatGPT; in-app monetization limited at the time — [OpenAI: Developers can now submit apps to ChatGPT](https://openai.com/index/developers-can-now-submit-apps-to-chatgpt/); [YourStory](https://yourstory.com/ai-story/openai-chatgpt-app-submissions)
- Apps extended to ChatGPT Business/Enterprise/Edu in preview (2025-11-13) — [OpenAI submissions post (updates)](https://openai.com/index/developers-can-now-submit-apps-to-chatgpt/)
- Unverified 2026 change: directory reportedly renamed "Plugin Directory" shared by ChatGPT and Codex, with apps shipping inside plugins — [Fantasy (2026 update)](https://fantasy.co/latest/the-apps-inside-chatgpt-playbook-how-brands-are-preparing-for-openai-app-sdk)
- AI platforms drove ~770.7M referral visits/month worldwide (June 2025–May 2026), more than double the prior year (Similarweb 2026) — [Similarweb AI referral by industry](https://aisearch.similarweb.com/blog/ai-referral-traffic-by-industry/)
- ChatGPT's share of AI referrals is falling: ~76% to ~53% (Jun 2025–May 2026) with Gemini rising to ~27–28% (Similarweb-based); a small 41-site panel shows 89.1% to 62.6% — [Digital Applied](https://www.digitalapplied.com/blog/ai-referral-traffic-share-2026-gemini-chatgpt-geo-analysis); [Goodie](https://higoodie.com/blog/ai-search-traffic-report-2026/)
- AI referrals are ~1.08% of all website traffic across 10 industries (Conductor); 0.1–2.8% across studies — [Driven Metrics](https://driven-metrics.com/blog/ai-referral-traffic-statistics/); [Search Signal](https://searchsignal.online/research/ai-search-referrals-citations-2026)
- Conversion: ChatGPT referral visitors converted ~7% vs ~5% for Google visitors (Similarweb, US desktop, Sept 2025); another summary puts ChatGPT at ~7.1%, second to paid search 7.8% (secondary) — [Genevate](https://www.genevate.co/ai-referral-traffic-conversion-rates/); [RankStudio](https://rankstudio.net/articles/en/chatgpt-referral-traffic-2026)
- Short-form/UGC trend spikes: image/video features raised downloads ~6.5x on average; Ghibli trend gave ChatGPT ~12M downloads in four weeks (Appfigures, 2025) — [Android Authority](https://www.androidauthority.com/openai-chatgpt-ghibli-viral-trends-more-revenue-gemini-nano-banana-3663450/)
- Hard paywall vs freemium for creator-driven traffic discussed as a 2026 tactical question — [Impact Origins](https://impactorigins.co/blog/hard-paywall-vs-freemium-creator-traffic)

### Inferences
- ChatGPT apps are a discovery channel with large reach but early, unproven conversion and limited native monetization (as of late 2025); best treated as top-of-funnel that hands off to owned app/web.
- AI-search optimization (being cited by ChatGPT/Gemini) is a small but high-intent channel; volume is ~1% of traffic, so it supplements rather than replaces app store and social.
- The largest 2025 consumer AI spikes came from shareable outputs on TikTok/Instagram/X rather than paid acquisition.

### Gaps
- No verified 2025–2026 data on App Store search share of installs (Apple Search Ads / Appfigures) retrieved.
- No data found on TikTok/Reels UGC creator program economics (CPM, cost per install) or Cal AI-style creator-led growth.
- WhatsApp as a distribution channel (WhatsApp channels, Meta AI in WhatsApp, business API bots) not researched within budget.
- No published conversion or retention data yet for apps inside ChatGPT.
