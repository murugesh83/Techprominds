# Card scanner and Get Paid smoke test

A one-week test of real demand before building either app. Each app gets a sign-up page, short videos, and pass/fail numbers. All thresholds below are our proposals, not industry benchmarks.

## 1. The pages

| App | Page (after deploy) | Form name in Netlify |
|---|---|---|
| Card Value Tracker | `/try/card-scanner/` | `card-scanner-waitlist` |
| Get Paid | `/try/get-paid/` | `get-paid-waitlist` |
| Thank-you page | `/try/thanks/` | — |

- Files: `public/try/card-scanner/index.html`, `public/try/get-paid/index.html`, `public/try/thanks/index.html`.
- They go live when this branch is deployed to the Netlify site (merge, or a branch deploy).
- Sign-ups appear in Netlify → Forms. They do **not** trigger the demo confirmation email (that code only handles `restaurant-demo`).
- Pages are marked `noindex`, so they stay out of Google.
- **Track which video works:** link each video with `?src=` + a short tag, for example `/try/card-scanner/?src=tt-v3`. The tag is saved with each sign-up.
- Each page asks one willingness-to-pay question ($5.99/month and $15/month).

## 2. Card Value Tracker: videos (TikTok, Reels, Shorts)

Make 2–3 faceless accounts (for example "card value daily"). Post 2 videos a day per account for 7 days. Keep each video 10–20 seconds. Link in bio with the `?src=` tag.

1. **“What’s it worth?” reveal.** Hand pulls a card from a pack → screen shows “$38.50, 14 sales this month”. Text: “Stop guessing what your pulls are worth.”
2. **Binder total.** Flip through a binder → number counts up to “$2,412”. Text: “I finally know what my collection is worth.”
3. **Scanner gave me the wrong price.** Two prices side by side: “App said $120. It actually sells for $45.” Text: “Real sold prices, not asking prices.”
4. **Surprise charge rant.** Text-only slideshow: “Scanned 3 cards, got charged $39.99.” → “No surprise charges. Clear trial.”
5. **Price alert.** Phone notification: “Your Charizard is up 22% this week.” Text: “Get told when to sell.”

**Use real cards and real recent sold prices** in every video. Never show fake app screens as if the app exists; label them “coming soon”.

## 3. Get Paid: videos plus direct outreach

**Videos** (1 account, 1–2 a day):
1. “My client owes me $850. Here’s how I stopped chasing.” → WhatsApp reminder bubbles.
2. “Awkward money texts, written for you.” → before (rude) vs after (friendly, firm).
3. “Snap any invoice, even paper.” → photo of a paper invoice → reminder schedule.

**Direct outreach (the stronger channel):** message 30 of your current clients:

> “Quick question: do clients ever pay you late? We’re testing a tool that sends polite payment reminders from your own WhatsApp. If you want early access, sign up here (30 seconds): [link]?src=client”

## 4. Pass / fail after 7 days

| Check | Card Value Tracker | Get Paid |
|---|---|---|
| Sign-ups | **Pass** ≥ 300 · **Kill** < 50 | **Pass** ≥ 25 (incl. ≥ 10 from your clients) · **Kill** < 8 |
| Page visitors who sign up | **Pass** ≥ 15% · **Kill** < 5% | **Pass** ≥ 15% · **Kill** < 5% |
| Say “Yes” to the price | **Pass** ≥ 35% · **Kill** < 15% | **Pass** ≥ 30% · **Kill** < 10% |
| Best video | **Pass** ≥ 50K views | Not required |

- **Both pass:** build the card scanner first (bigger market), and offer Get Paid to clients as an add-on.
- **One passes:** build that one.
- **Neither passes:** don’t build; try the next idea from the simulation.

## 5. What we can’t do from here
- Post the videos or run ads: that needs your TikTok/Instagram accounts.
- Deploy: merge this branch, or turn on branch deploys in Netlify.
- Read results: send me the Netlify form export (CSV) after 7 days and I’ll score it.
