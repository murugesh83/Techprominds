# Viral-then-Failed or Faded AI Products and Businesses (2025–2026): Case File

Research date: 2026-12-01. This file covers only new cases from 2025–2026. It does not repeat the earlier file (`research_notes/AI startup wins and gaps/failures_vs_winners.md`), which covered Humane, Rabbit, Inflection, Character.AI (including its Oct 2026 Chapter 11), Stability, Tome, Jasper, Builder.ai, Nate, Forward, Moxie, Artifact and Windsurf.

Method note: full-page fetches were blocked in this session. techcrunch.com and ibtimes.co.uk did not resolve because of network allowlist limits. Every finding below therefore comes from search-result summaries of the cited pages, not from full-text reads. Figures marked "self-reported", "single source" or "low confidence" should be re-checked before they are quoted on a slide.

---

## Q1. Case file: what each product was, how it went viral, peak numbers, what went wrong, numbers at decline, and the comparable winner

### Takeaway
I verified 14 cases from 2025–2026. They fall into five failure types:
- **Trust or safety blowups that end viral consumer apps:** Tea, Neon.
- **Hype or ragebait that outran real revenue, sometimes with inflated metrics:** Cluely, Rocket.new, Friend.
- **Model labs killing or absorbing their own viral products:** Sora app, ChatGPT Atlas.
- **Startups whose core feature a platform shipped:** Huxe vs Spotify, Ollie, Relay, Yupp.
- **AI hardware "exits" that end the product:** Limitless to Meta, Bee to Amazon, The Browser Company/Arc to Atlassian.

Separately, vibe-coding tools (Bolt, Lovable, v0) went viral but showed category-level churn and traffic drops of 27–64% from their peaks.

### Cited Findings

**1. Tea, "Tea Dating Advice" (US consumer app: women anonymously review men they date). Viral July 2025; breached July 2025; pulled from the App Store 21 Oct 2025**
- How it went viral: downloads rose from about 15K/day to a peak of about 142K/day, and the app hit #1 on the App Store (Appfigures, 2025-08-08) — [Appfigures](https://appfigures.com/resources/insights/20250808/1-from-gossip-to-a-massive-data-leak:-teas-wild-ride). Sensor Tower measured a 525% week-over-week download spike for 17–23 Jul 2025 — [Fortune, 2025-07-26](https://fortune.com/2025/07/26/tea-app-hack-images-online-leaks-users-selfies/)
- What went wrong: an old database of about 72,000 images was exposed, including about 13,000 selfies and photo IDs. 404 Media reported that 4chan users found it through a publicly accessible URL. A second breach exposed direct messages — [Fortune, 2025-07-26](https://fortune.com/2025/07/26/tea-app-hack-images-online-leaks-users-selfies/); [AppleInsider, 2025-10-22](https://appleinsider.com/articles/25/10/22/no-tea-party-apple-pulls-womens-dating-safety-app-over-privacy-concerns). Leaked selfies were then reused on a rating site and an online map — [FOX 5 DC](https://www.fox5dc.com/news/tea-app-breach-fallout)
- Not an immediate death: downloads fell after the breach but "bounced right back up within a few days" (Appfigures, 2025-08-08). In Sep 2025 Tea still ranked #2 in Lifestyle — [Appfigures](https://appfigures.com/resources/insights/20250808/1-from-gossip-to-a-massive-data-leak:-teas-wild-ride); [TechPolicy.Press](https://techpolicy.press/the-tea-dating-app-breach-and-the-quest-for-safer-online-platforms)
- Numbers at the end: about 6.1M lifetime downloads and about $5M gross revenue (Appfigures). On 2025-10-21 Apple removed Tea and the copycat TeaOnHer (2.2M downloads, no IAP) in all markets. Apple cited guidelines 1.2, 5.1.2 and 5.6 and an "excessive" volume of negative reviews and complaints. Class-action lawsuits had started in July 2025. Both apps remained on Google Play — [TechCrunch, 2025-10-22](https://techcrunch.com/2025/10/22/apple-confirms-it-pulled-controversial-dating-apps-tea-and-teaonher-from-the-app-store); [Engadget](https://www.engadget.com/apps/apple-dumps-dating-apps-tea-and-teaonher-from-the-app-store-over-privacy-and-moderation-issues-191305457.html); [404 Media](https://www.404media.co/women-dating-safety-app-tea-delisted-from-apple-app-store/)
- Comparable winner: none sourced in this pass. See Gaps.

**2. Neon Mobile (US: pays users to record their phone calls and sells the audio as AI training data). Viral Sep 2025; offline within days**
- Viral peak: it briefly reached #2 among free Social Networking apps on the US App Store (Sep 2025). CEO Alex Kiam planned to sell call data to AI labs but had not secured a buyer — [9to5Mac, 2025-09-25](https://9to5mac.com/2025/09/25/viral-call-recording-app-taken-offline-after-exposing-call-recordings-transcripts-more/); [Malwarebytes, 2025-09](https://www.malwarebytes.com/ru/blog/news/2025/09/neon-app-pays-users-to-record-their-phone-calls-sells-data-for-ai-training)
- What went wrong: TechCrunch found a flaw that let anyone access other users' phone numbers, call recordings and transcripts. The app stopped working after TechCrunch contacted the founder. His message to users did not mention the flaw. TechCrunch also flagged covert recording of non-consenting call parties as a legal risk — [eWeek](https://www.eweek.com/news/news-neon-pays-users-to-record-calls/); [AOL/TechCrunch](https://www.aol.com/articles/neon-viral-app-pays-users-175748677.html)
- Current status is unclear: the founder said the app would return "with a bonus". I could not confirm whether it is live — [AOL](https://www.aol.com/articles/neon-popular-free-app-pays-164700140.html)

**3. Cluely ("cheat on everything" real-time AI overlay, later repositioned as a meeting assistant; US). Ragebait virality 2025; ARR lie admitted Mar 2026**
- How it went viral: founder Roy Lee was suspended from Columbia over an interview-cheating tool, then raised $5.3M (Apr 2025) on provocative launch videos — [TechCrunch, 2025-04-21](https://techcrunch.com/2025/04/21/columbia-student-suspended-over-interview-cheating-tool-raises-5-3m-to-cheat-on-everything/)
- Claimed peak: Lee told TechCrunch that ARR "doubled in a week to $7M" (2025-07-03) — [TechCrunch, 2025-07-03](https://techcrunch.com/2025/07/03/cluelys-arr-doubled-in-a-week-to-7m-founder-roy-lee-says-but-rivals-are-coming)
- At TechCrunch Disrupt (Nov 2025), Lee himself hinted that "viral hype is not enough" — [TechCrunch, 2025-11-05](https://techcrunch.com/2025/11/05/cluelys-roy-lee-hints-that-viral-hype-is-not-enough)
- Decline and trust blow: on 2026-03-05, Lee admitted on X that the $7M ARR figure he gave TechCrunch was a lie — [TechCrunch, 2026-03-05](https://techcrunch.com/2026/03/05/cluely-ceo-roy-lee-admits-to-publicly-lying-about-revenue-numbers-last-year/). Secondary blogs (low confidence) put the real ARR then at about $5.2M ($2.7M consumer plus $2.5M enterprise), roughly 35% inflated, and report that Lee claims profitability — [DevelopmentCorporate](https://developmentcorporate.com/saas/ai-startup-arr-manipulation-how-rage-bait-culture-normalized-lying-about-revenue/)
- Bloomberg used cases like this to call ARR "Silicon Valley's hottest AI metric… also its least trusted" — [Bloomberg Law](https://news.bloomberglaw.com/tech-and-telecom-law/silicon-valleys-hottest-ai-metric-is-also-its-least-trusted)
- Status: still operating, not dead. Ragebait converted to some revenue, about $5M, but far below the narrative.

**4. Friend (US, $129 always-listening AI companion pendant). Viral through backlash, Sep–Oct 2025**
- How it went viral: about $1M+ spent on NYC subway ads (about 11,000 car cards, 1,000 platform posters, 130 panels). The ads were widely graffitied ("AI is not your friend"), and the graffiti itself became the news — [TechCrunch, 2025-09-27](https://techcrunch.com/2025/09/27/ai-startup-friend-spent-more-than-1m-on-all-those-subway-ads); [CNN via KVIA, 2025-11-16](https://kvia.com/news/business-technology/cnn-business-consumer/2025/11/16/how-this-tiny-device-became-a-symbol-for-the-backlash-against-ai/)
- Numbers: Schiffmann told Fast Company about 5,000 units had sold and about 1,000 had shipped (Oct 2025). He said he does not yet know how to make the business profitable — [Fast Company](https://www.fastcompany.com/91413814/friend-ai-ad-campaign-founder-qa); [Fortune, 2025-10-01](https://fortune.com/2025/10/01/who-is-avi-schiffmann-friend-ai-pendant-necklace/)
- Later, Friend pivoted to a website, and Schiffmann claimed about 200K "users". Gizmodo said the figure likely counts anyone who started a chat. Verdict, citing The Atlantic, says only about 1,000 necklaces were activated. The figures are self-reported and disputed — [Gizmodo](https://gizmodo.com/embattled-ai-startup-friend-pivots-to-website-to-more-easily-exploit-lonely-people-2000671021); [Verdict](https://www.verdict.co.uk/newsletters/ai-friend-loneliness-epidemic/)
- Comparable winner: Ray-Ban Meta (AI added to a product people already wear). It was sourced in the earlier file at about 7M units sold in 2025.

**5. OpenAI Sora app (TikTok-style AI video social app). Launched about Oct 2025; shut down Mar–Apr 2026**
- Viral peak: a record launch, with global downloads peaking at about 3.2M per month in Nov 2025 (Appfigures) — [TechCrunch, 2026-01-29](https://www.techcrunch.com/2026/01/29/openais-sora-app-is-struggling-after-its-stellar-launch/)
- Decline: downloads fell 32% month over month in Dec 2025 (about 2.2M), then another 45% in Jan 2026 (about 1.2M). By late Jan 2026 there were 9.6M lifetime downloads but only about $1.4M in consumer spending. TechCrunch blamed Gemini and Meta AI competition plus brand-safety and likeness concerns. Some outlets give the Jan drop as 46% — [TechCrunch, 2026-01-29](https://www.techcrunch.com/2026/01/29/openais-sora-app-is-struggling-after-its-stellar-launch/); [Tecnoblog](https://tecnoblog.net/noticias/depois-do-sucesso-sora-perde-forca-e-ve-downloads-cairem-45/)
- Death: OpenAI announced the shutdown on 2026-03-24, citing shifting priorities and compute demand. The web and app were discontinued on 2026-04-26 and the API on 2026-09-24. The Disney licensing deal ended with it — [TechCrunch, 2026-03-24](https://techcrunch.com/2026/03/24/openais-sora-was-the-creepiest-app-on-your-phone-now-its-shutting-down/); [OpenAI Help Center](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation); [The Hill](https://thehill.com/policy/technology/5799879-openai-sora-video-app-shutdown/)
- Conflict: Wikipedia claims OpenAI will re-release Sora 2 on 2026-12-01. I found no corroboration, so treat it as unverified — [Wikipedia](https://en.wikipedia.org/wiki/Sora_(text-to-video_model))
- Spend per download: $1.4M over 9.6M downloads is about $0.15 per download.

**6. ChatGPT Atlas (OpenAI's AI browser). Launched Oct 2025; deprecated 9 Aug 2026**
- Launched in Oct 2025 amid the "AI browser wars" against Perplexity Comet, Dia and Opera Neon — [Fortune, 2025-10](https://fortune.com/2025/10/11/ai-browser-wars-agents-google-perplexity-opera-comet-neon-gemini); [Forrester](https://www.forrester.com/blogs/dont-call-it-a-browser-war-openai-launches-chatgpt-atlas)
- OpenAI's release notes (2026-07-09) say Atlas is deprecated, with browser-agent functions moving into ChatGPT and Codex. Atlas stopped working on 2026-08-09 — [OpenAI release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes); [The Rundown](https://www.therundown.ai/tools/atlas)
- The irony for the brief: the "feature absorption" threat ran both ways. Perplexity's Comet outlived Atlas: it went free globally on 2025-10-02, and Perplexity reportedly raised $200M at about a $20B valuation in Jun 2026. These are secondary sources — [tech-insider](https://tech-insider.org/chatgpt-atlas-vs-comet-vs-dia-ai-browser-2026/)
- Related: OpenAI's Operator agent was folded back into ChatGPT, per TechCrunch's AI graveyard list (syndicated summary) — [Yahoo/TechCrunch](https://tech.yahoo.com/ai/articles/ai-graveyard-running-list-projects-190000724.html)

**7. The Browser Company (Arc then Dia). Arc put into maintenance in 2025; company sold to Atlassian**
- Arc was put into maintenance mode to focus on Dia. Atlassian then bought the company for about $610M cash (secondary sources), and Dia was repositioned as a work browser — [tech-insider](https://tech-insider.org/chatgpt-atlas-vs-comet-vs-dia-ai-browser-2026/); [Fortune, 2025-10](https://fortune.com/2025/10/11/ai-browser-wars-agents-google-perplexity-opera-comet-neon-gemini)
- Classification: a viral consumer product (Arc) faded, but the company had a soft landing through a B2B acquirer. This is a fade, not a death.

**8. Huxe (US, AI personal audio briefings and podcasts, from ex-NotebookLM founders Raiza Martin, Jason Spielman and Stephen Hughes). Shut down May 2026**
- Raised about $4.6M from investors including Conviction and Dylan Field (single source) — [TechCrunch, 2026-05-22](https://techcrunch.com/2026/05/22/audio-generation-app-huxe-founded-by-former-notebooklm-developers-shuts-down/)
- Huxe announced the closure on about 2026-05-21/22, a day after Spotify launched a similar personal-podcast feature. The app was pulled from the stores, with servers off about 2026-05-28. It lasted about 11 months — [TechCrunch, 2026-05-22](https://techcrunch.com/2026/05/22/audio-generation-app-huxe-founded-by-former-notebooklm-developers-shuts-down/); [Ecosistema Startup](https://ecosistemastartup.com/huxe-cierra-tras-11-meses-lecciones-para-founders-de-ia/); [Failory "Turned Into A Feature"](https://newsletter.failory.com/p/turned-into-a-feature)
- Unverified: a 9to5Mac URL dated 2026-10-09 suggests Apple acqui-hired the founders — [9to5Mac](https://9to5mac.com/2026/10/09/apple-acqui-hires-ai-startup-founded-by-former-notebooklm-developers/)
- The winner that did it right: Spotify, the incumbent with an existing audience. It is the "feature" side of the feature-vs-product split.

**9. Yupp (US, crowdsourced AI model comparison; users paid for preference feedback). Shut down 31 Mar 2026**
- Raised a $33M seed (2024) led by a16z crypto's Chris Dixon, plus more than 45 angels. It claimed 1.3M+ users and 500–800+ models — [TechCrunch, 2026-03-31](https://techcrunch.com/2026/03/31/yupp-ai-shuts-down-raising-33m-from-a16z-cryptos-chris-dixon/); [Startup Fortune](https://startupfortune.com/yuppai-shuts-down-less-than-a-year-after-33m-raise/)
- Stated reason: not enough product-market fit. The founders said the field had moved from chatbot comparisons to agents. Leftover capital is being returned to investors (36Kr). Wind-down dates conflict: 15 Apr vs 30 Apr 2026 — [36Kr](https://www.36kr.com/p/3762067463864836); [Failory "Paid to use AI"](https://newsletter.failory.com/p/paid-to-use-ai)
- Lesson: paying users created usage (1.3M) but no willingness to pay.

**10. Rocket.new (India/US vibe-coding app builder, formerly DhiWise). Raised Sep 2025; shutting down 31 Dec 2026**
- Peak: a $15M seed (Sep 2025) led by Salesforce Ventures and Accel. At the time it claimed 400K+ users in 180 countries, 10K+ paid subscribers and $4.5M ARR. It targeted $20–25M ARR by end-2025 and $60–70M by Jun 2026 — [TechCrunch, 2025-09-22](https://techcrunch.com/2025/09/22/rocket-new-one-of-indias-first-vibe-coding-startups-snags-15m-from-accel-salesforce-ventures); [YourStory](https://yourstory.com/2025/09/palo-alto-surat-ai-startup-rocket-15-million-funding-salesforce-accel)
- Decline: a planned round (reportedly about $50M) collapsed after due diligence. Citing Moneycontrol (2026-11-18), one outlet says EY found actual ARR "in the single-digit millions" vs about $60M presented. Rocket disputes this characterization (single secondary source) — [Lapaas Voice](https://lapaasvoice.com/indian-vibe-coding-startup-rockets-50-million-fundraise-collapses-after-due-diligence/)
- Rocket attributes the cancelled financing to CEO Vishal Virani's life-threatening medical emergency. Users can build with remaining credits until 2026-12-05, and the platform closes on 2026-12-31 — [Unite.AI](https://unite.ai/rocket-to-shut-down-after-investors-cancel-planned-funding-round); [The Open Press](https://theopenpress.in/article/rocket-new-shutdown-ai-vibe-coding-startup-closes-december-31)

**11. Bolt.new, Lovable and v0 (vibe-coding category). Viral 2024–25; traffic drop and churn in H2 2025 (a fade, not a death)**
- Peak: Sacra estimated Bolt at $40M ARR in Feb 2025, doubling in 3 months — [Sacra](https://sacra.com/research/bolt-new-at-40m-arr/)
- Fade: Barclays web-traffic data (H2 2025) showed declines from peak of Bolt −27%, Lovable −40% and Vercel v0 −64% — [dev.ua](https://dev.ua/en/news/vibecoding-1759144404); [devby.io](https://devby.io/ru/news/vaibkodingovye-instrumenty-silno-uronili-trafik)
- Bolt CEO Eric Simons: "The churn rate for everyone is really high." He said consumer vibe coding was not compelling to build around because of churn, and Bolt pushed toward B2B — [Sacra interview](https://sacra.com/research/eric-simons-bolt-b2b-vibe-coding/)
- Barclays also cautioned that the category "isn't fading", and that it could be a lull — [benzatine](https://benzatine.com/news-room/is-the-vibe-coding-craze-fading-insights-from-recent-data)
- Comparable winner: Cursor, with more than $1B ARR by Nov 2025 (sourced in the earlier file). It serves professional developers with daily usage rather than casual builders.

**12. Limitless (AI recording pendant, formerly Rewind) and Bee. AI hardware absorbed by Big Tech, 2025**
- On 2025-12-05, Meta acquired Limitless for undisclosed terms. The team joined Reality Labs and Pendant sales stopped. Existing owners get at least 1 year of support without a subscription, though some outlets say they must accept new privacy terms — [Engadget](https://www.engadget.com/ai/metas-latest-acquisition-suggests-hardware-plans-beyond-glasses-and-headsets-212930339.html); [Neowin](https://www.neowin.net/news/meta-acquires-ai-startup-limitless-ending-sales-of-its-popular-pendant-wearable); [Business Today, 2025-12-08](https://www.businesstoday.in/technology/news/story/meta-acquires-limitless-ai-wearables-startup-known-for-pendant-ai-device-505612-2025-12-08)
- Amazon acquired the wearable maker Bee in Jul 2025 — [Engadget](https://www.engadget.com/ai/metas-latest-acquisition-suggests-hardware-plans-beyond-glasses-and-headsets-212930339.html)
- Classification: the standalone AI-pendant category did not survive as independent businesses. They became acqui-hires into glasses platforms. The winner is again Ray-Ban Meta.

**13. Ollie (privacy-focused family AI assistant). Shut down 6 Nov 2026**
- It discussed or raised a $7.5M seed (Sep 2026) and shut down on 2026-11-06. The founder cited bigger, better-funded entrants. Sources are secondary — [PageTwentyOne](https://www.pagetwentyone.com/post/why-ai-assistant-startups-are-shutting-down); [TechCrunch AI graveyard (Yahoo syndication)](https://tech.yahoo.com/ai/articles/ai-graveyard-running-list-projects-190000724.html)

**14. Relay (AI workflow automation, "Zapier alternative"). Shut down Aug–Sep 2026 after about 5 years**
- TechCrunch's graveyard says Aug 2026, and another source says 2026-09-15. No numbers were found — [TechCrunch AI graveyard (Yahoo syndication)](https://tech.yahoo.com/ai/articles/ai-graveyard-running-list-projects-190000724.html); [SolidAITech](https://www.solidaitech.com/2026/10/ai-startups-products-failed-2026.html)

**Also on TechCrunch's 2026 graveyard list, not researched in depth:** Notion Mail, Figgs AI, Apple's delayed Siri AI and Microsoft Recall — [TechCrunch, 2026-11-14](https://techcrunch.com/2026/11/14/the-ai-graveyard-a-running-list-of-projects-and-startups-that-didnt-make-it/)

### Summary table

| # | Case | Viral peak | What went wrong | Decline / end | Comparable winner |
|---|---|---|---|---|---|
| 1 | Tea (Jul–Oct 2025) | #1 App Store; 142K downloads/day; 6.1M lifetime | Data breach (72K images, IDs, DMs), lawsuits | Pulled from App Store 2025-10-21; about $5M lifetime revenue | None sourced |
| 2 | Neon (Sep 2025) | #2 Social, US App Store | Security flaw exposed calls and transcripts; legal risk | Offline within days | None sourced |
| 3 | Cluely (2025–26) | Ragebait; "$7M ARR" claim | Inflated metrics | Admitted lie 2026-03-05; real ARR about $5M (low confidence) | Not sourced |
| 4 | Friend (Sep 2025–) | $1M subway ads, national backlash | Hype without product value | About 5K sold, 1K shipped; about 1K activated (disputed) | Ray-Ban Meta |
| 5 | Sora app (Oct 2025–Apr 2026) | 3.2M downloads/month (Nov 2025) | No retention, brand safety, compute cost | −32% then −45% MoM; $1.4M spend; killed 2026-04-26 | Gemini / Meta AI (per TC) |
| 6 | ChatGPT Atlas (Oct 2025–Aug 2026) | Launch hype in browser wars | Folded into ChatGPT and Codex | Off 2026-08-09 | Perplexity Comet (alive) |
| 7 | Arc / Browser Co. (2025) | Cult viral browser | Consumer product pivot | Sold to Atlassian about $610M | — |
| 8 | Huxe (Jun 2025–May 2026) | Ex-NotebookLM pedigree | Spotify shipped the same feature | Shut about 2026-05-22; $4.6M raised | Spotify |
| 9 | Yupp (2025–Mar 2026) | 1.3M users | Paid users, no PMF | Shut 2026-03-31; $33M raised | Not sourced |
| 10 | Rocket.new (2025–Dec 2026) | 400K users; $4.5M ARR claimed | Metrics disputed, round collapsed | Closing 2026-12-31 | Cursor (earlier file) |
| 11 | Bolt / Lovable / v0 (2025) | Bolt $40M ARR (Feb 2025) | Consumer churn | Traffic −27% / −40% / −64% | Cursor |
| 12 | Limitless / Bee (2025) | Popular pendants | Category absorbed | Bought by Meta and Amazon; Pendant sales ended | Ray-Ban Meta |
| 13 | Ollie (2026) | — | Competition from bigger entrants | Shut 2026-11-06 | — |
| 14 | Relay (2026) | — | Automation absorbed by agents | Shut Aug–Sep 2026 | — |

### Inferences
- Many of the biggest viral collapses in 2025–26 were not startups. OpenAI killed two of its own viral launches, Sora and Atlas, within 6–10 months. Lab distribution produces virality but not retention, and a lab will cut a product that consumes compute without a durable use case.
- "Feature absorption" is now the most common cause of death for small AI startups (Huxe, Ollie, Relay, Yupp). The time from a competing incumbent launch to shutdown can be one day (Huxe).
- Tea and Neon show a 2025 pattern: viral apps built fast on user-generated sensitive data (IDs, selfies, call audio) with weak security. Virality enlarges the attack surface and the regulatory and App Store exposure.

### Gaps
- Opaque Systems (flagged in the earlier file as "wound down Feb 2026, team joined Anthropic") could not be verified in this pass. No search results were returned within the budget.
- I found no sourced "winner" comparable for Tea, Neon, Cluely or Yupp. Candidate comparables such as Granola (Cluely) and LMArena (Yupp) were not verified here.
- Huxe's user numbers and Ollie's and Relay's funding, users and revenue were not found.
- Neon's current operating status and Tea's current status (lawsuits, any App Store return) are unconfirmed.
- Rabbit's 2025–2026 follow-ups were not researched in this pass.
- The full TechCrunch "AI graveyard" (2026-11-14) could not be fetched because the domain is blocked in this session. Only syndicated summaries were used.

---

## Q2. Why viral attention failed to become a business, and "viral but dead" vs "viral and durable" patterns

### Takeaway
In these cases, virality bought installs and press but not one of three things: a recurring job (retention), a payer (monetization), or a defensible position against platforms. Durable viral products attach to a daily behavior or a professional workflow and charge early. Dead viral products were novelty or ragebait plays, sensitive-data apps with no security investment, or single features that a platform could ship.

### Cited Findings
**Failure mode A — no retention after novelty (the curve spikes, then decays):**
- Sora app: 3.2M downloads/month in Nov 2025, then −32%, then −45% month over month — [TechCrunch, 2026-01-29](https://www.techcrunch.com/2026/01/29/openais-sora-app-is-struggling-after-its-stellar-launch/). Commentary lesson: "Virality isn't a retention strategy" — [ContentGrip](https://www.contentgrip.com/sora-app-decline-openai/)
- Vibe coding: Bolt CEO said "The churn rate for everyone is really high" — [Sacra](https://sacra.com/research/eric-simons-bolt-b2b-vibe-coding/). Traffic fell 27–64% from peak (Barclays) — [dev.ua](https://dev.ua/en/news/vibecoding-1759144404)

**Failure mode B — no payment (usage without revenue):**
- Sora: 9.6M downloads against $1.4M in spend — [TechCrunch, 2026-01-29](https://www.techcrunch.com/2026/01/29/openais-sora-app-is-struggling-after-its-stellar-launch/)
- Yupp: 1.3M+ users, paid to participate, $33M raised, closed for lack of PMF — [TechCrunch, 2026-03-31](https://techcrunch.com/2026/03/31/yupp-ai-shuts-down-raising-33m-from-a16z-cryptos-chris-dixon/)
- Tea: 6.1M downloads against about $5M lifetime revenue — [TechCrunch, 2025-10-22](https://techcrunch.com/2025/10/22/apple-confirms-it-pulled-controversial-dating-apps-tea-and-teaonher-from-the-app-store)

**Failure mode C — trust, safety or legal blowup:**
- Tea's breach led to class actions (from Jul 2025), then Apple delisting (2025-10-21) — [AppleInsider](https://appleinsider.com/articles/25/10/22/no-tea-party-apple-pulls-womens-dating-safety-app-over-privacy-concerns)
- Neon exposed recordings and transcripts and went offline — [9to5Mac, 2025-09-25](https://9to5mac.com/2025/09/25/viral-call-recording-app-taken-offline-after-exposing-call-recordings-transcripts-more/)
- Sora: brand-safety and likeness concerns — [TechCrunch, 2026-01-29](https://www.techcrunch.com/2026/01/29/openais-sora-app-is-struggling-after-its-stellar-launch/)
- Character.AI's Chapter 11 followed teen-safety lawsuits (in the earlier file).

**Failure mode D — metric inflation exposed (hype-fuelled fundraising):**
- Cluely's admitted $7M ARR lie — [TechCrunch, 2026-03-05](https://techcrunch.com/2026/03/05/cluely-ceo-roy-lee-admits-to-publicly-lying-about-revenue-numbers-last-year/)
- Rocket.new: EY reportedly found single-digit-million ARR vs about $60M presented (disputed) — [Lapaas Voice](https://lapaasvoice.com/indian-vibe-coding-startup-rockets-50-million-fundraise-collapses-after-due-diligence/)
- Bloomberg on ARR as the "least trusted" metric — [Bloomberg Law](https://news.bloomberglaw.com/tech-and-telecom-law/silicon-valleys-hottest-ai-metric-is-also-its-least-trusted); Fortune on ARR calculation — [Fortune, 2025-09-28](https://fortune.com/2025/09/28/how-is-arr-calculated-startups-venture)

**Failure mode E — feature absorbed by a platform:**
- Huxe closed a day after Spotify's launch — [TechCrunch, 2026-05-22](https://techcrunch.com/2026/05/22/audio-generation-app-huxe-founded-by-former-notebooklm-developers-shuts-down/); Failory "Turned Into A Feature" — [Failory](https://newsletter.failory.com/p/turned-into-a-feature)
- Ollie cited bigger entrants — [PageTwentyOne](https://www.pagetwentyone.com/post/why-ai-assistant-startups-are-shutting-down)
- Atlas was itself absorbed into ChatGPT and Codex — [OpenAI release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)

**Failure mode F — hype/backlash marketing with a weak product:**
- Friend: $1M+ in ads, about 5K units sold, and a CEO who doesn't know how to make it profitable — [Fast Company](https://www.fastcompany.com/91413814/friend-ai-ad-campaign-founder-qa); [Fortune](https://fortune.com/2025/10/01/who-is-avi-schiffmann-friend-ai-pendant-necklace/)

**Counter-evidence: the categories are not dead even when the companies are.**
- AI companion apps keep growing. General companion apps made $164.8M and NSFW/romance apps $162.8M in H1 2026 (Appfigures). Cumulative NSFW/romance spending is $427.3M since late 2022 — [Decrypt](https://decrypt.co/373395/this-is-how-much-your-boyfriend-is-spending-on-ai-girlfriends); [TechCrunch, 2025-08-12](https://techcrunch.com/2025/08/12/ai-companion-apps-on-track-to-pull-in-120m-in-2025)
- Generative-AI in-app purchase revenue more than tripled to over $5B in 2025 (Sensor Tower State of Mobile 2026) — [DeepLearning.AI The Batch](https://www.deeplearning.ai/the-batch/state-of-mobile-2026-report-shows-ai-chatbot-search-and-assistant-growth-outpaces-gaming-social-and-more); [TechCrunch, 2026-01-21](https://techcrunch.com/2026/01/21/consumers-spent-more-on-mobile-apps-than-games-in-2025-driven-by-ai-app-adoption)

### Inferences
**"Viral but dead" signature,** drawn from the cases:
1. The viral hook is novelty, controversy or outrage (Sora deepfakes, Cluely "cheat", Friend ads, Tea gossip) rather than a job done repeatedly.
2. Usage is uncoupled from payment: free (Sora), paid to the user (Yupp, Neon), or donation-like.
3. The product holds sensitive user data at viral scale before it has security maturity (Tea, Neon).
4. It is a single feature that a platform with an existing audience can ship (Huxe vs Spotify).
5. Fundraising runs on a headline ARR that diligence later cuts (Cluely, Rocket).

**"Viral and durable" signature,** drawn from winners in this file and the earlier one:
1. AI attached to an existing daily or professional behavior: Cursor in the IDE, Ray-Ban Meta on glasses.
2. Paid from early on, with spend scaling with usage.
3. Owns distribution or rides an incumbent's channel.
4. Survives a platform copying it because the workflow or data is deep: Perplexity Comet outlasted OpenAI's Atlas.

**Practical test:**
- Would users come back on day 30 without a new viral moment?
- Does the person getting value pay?
- Can a platform ship this as a toggle within 12 months?
- Would a data breach end the company?

### Gaps
- No D1/D30 retention figures were found for any of these products. Only downloads, traffic and spend proxies are available.
- No systematic dataset (CB Insights or similar) on 2025–26 AI shutdown rates was retrieved, so the patterns are qualitative.

---

## Q3. Numbers: retention, revenue vs burn, user decline

### Takeaway
Hard numbers are sparse and mostly third-party: Appfigures, Sensor Tower, Barclays and self-reported founder claims. The most quotable figures are:
- **Sora:** 3.2M to 1.2M monthly downloads in 2 months, and $1.4M in spend on 9.6M downloads.
- **Tea:** 142K/day peak and 6.1M downloads for about $5M revenue, then delisted.
- **Yupp:** $33M raised and 1.3M users, then shut.
- **Friend:** $1M+ in ads for about 5K units.
- **Cluely:** claimed $7M ARR vs about $5M real (low confidence).
- **Vibe-coding traffic:** −27% to −64% from peak.

### Cited Findings
| Case | Peak metric | Decline / end metric | Money | Source |
|---|---|---|---|---|
| Sora app | 3.2M downloads/month (Nov 2025) | 2.2M (Dec), 1.2M (Jan 2026); shut 2026-04-26 | $1.4M consumer spend on 9.6M downloads | [TechCrunch](https://www.techcrunch.com/2026/01/29/openais-sora-app-is-struggling-after-its-stellar-launch/); [OpenAI](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) |
| Tea | 142K downloads/day; #1 App Store (Jul 2025) | Delisted from iOS 2025-10-21 | about $5M gross lifetime; 6.1M downloads | [Appfigures](https://appfigures.com/resources/insights/20250808/1-from-gossip-to-a-massive-data-leak:-teas-wild-ride); [TechCrunch](https://techcrunch.com/2025/10/22/apple-confirms-it-pulled-controversial-dating-apps-tea-and-teaonher-from-the-app-store) |
| Neon | #2 US Social (Sep 2025) | Offline within days | No buyer for data yet | [9to5Mac](https://9to5mac.com/2025/09/25/viral-call-recording-app-taken-offline-after-exposing-call-recordings-transcripts-more/) |
| Cluely | "$7M ARR" (Jul 2025, claimed) | Admitted false 2026-03-05; about $5.2M (low confidence) | $5.3M seed (Apr 2025) | [TechCrunch](https://techcrunch.com/2026/03/05/cluely-ceo-roy-lee-admits-to-publicly-lying-about-revenue-numbers-last-year/); [DevelopmentCorporate](https://developmentcorporate.com/saas/ai-startup-arr-manipulation-how-rage-bait-culture-normalized-lying-about-revenue/) |
| Friend | $1M+ ad spend (Sep 2025) | About 5K sold / 1K shipped; about 1K activated (disputed); 200K "users" claim | Unprofitable (CEO) | [Fast Company](https://www.fastcompany.com/91413814/friend-ai-ad-campaign-founder-qa); [Verdict](https://www.verdict.co.uk/newsletters/ai-friend-loneliness-epidemic/) |
| Yupp | 1.3M+ users | Shut 2026-03-31; capital returned | $33M seed | [TechCrunch](https://techcrunch.com/2026/03/31/yupp-ai-shuts-down-raising-33m-from-a16z-cryptos-chris-dixon/); [36Kr](https://www.36kr.com/p/3762067463864836) |
| Rocket.new | 400K users, 10K paid, $4.5M ARR (Sep 2025) | EY: single-digit $M ARR vs about $60M pitched (disputed); closing 2026-12-31 | $15M seed | [TechCrunch](https://techcrunch.com/2025/09/22/rocket-new-one-of-indias-first-vibe-coding-startups-snags-15m-from-accel-salesforce-ventures); [Lapaas](https://lapaasvoice.com/indian-vibe-coding-startup-rockets-50-million-fundraise-collapses-after-due-diligence/); [Unite.AI](https://unite.ai/rocket-to-shut-down-after-investors-cancel-planned-funding-round) |
| Bolt | $40M ARR (Feb 2025, Sacra estimate) | Traffic −27% (Lovable −40%, v0 −64%) | — | [Sacra](https://sacra.com/research/bolt-new-at-40m-arr/); [dev.ua](https://dev.ua/en/news/vibecoding-1759144404) |
| Huxe | — | Shut about 2026-05-22, about 11 months in | about $4.6M raised | [TechCrunch](https://techcrunch.com/2026/05/22/audio-generation-app-huxe-founded-by-former-notebooklm-developers-shuts-down/) |
| Ollie | — | Shut 2026-11-06 | about $7.5M seed | [PageTwentyOne](https://www.pagetwentyone.com/post/why-ai-assistant-startups-are-shutting-down) |
| Limitless | — | Acquired 2025-12-05; Pendant sales ended | Undisclosed | [Engadget](https://www.engadget.com/ai/metas-latest-acquisition-suggests-hardware-plans-beyond-glasses-and-headsets-212930339.html) |
| Arc / Browser Co. | — | Arc in maintenance; sold to Atlassian | about $610M (secondary source) | [tech-insider](https://tech-insider.org/chatgpt-atlas-vs-comet-vs-dia-ai-browser-2026/) |

### Inferences
- Revenue per download is the sharpest "viral but dead" indicator. Sora made about $0.15 per download and Tea about $0.82 per download, against companion apps that made about $165M each half-year in H1 2026 (general and NSFW categories). Virality with under $1 per download did not sustain any product in this set.
- "Months from viral peak to death" ranges from days (Neon) to about 3 months (Tea, to App Store removal), about 5–6 months (Sora), about 10 months (Atlas) and about 11 months (Huxe).
- Two of the 14 cases (Cluely, Rocket) involve revenue claims later contradicted by the founder or by diligence. Unaudited ARR from viral AI startups should be discounted in any comparison deck.

### Gaps
- No burn-rate figures were found for any 2025–26 case.
- No retention curves (D1/D7/D30) were available. Downloads and traffic are proxies only.
- Sora's compute cost per user is unknown. OpenAI cited "compute demand" without numbers.
- Tea revenue after the breach and the delisting effect on Android are unknown.
