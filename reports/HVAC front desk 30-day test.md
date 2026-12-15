# HVAC front desk: 30-day test

**Question this test answers:** will small heating, cooling and plumbing companies say yes to a 24/7 website booking assistant when they get a cold email with a demo built for them?

**Cost:** about $200. **Time:** 2–3 weeks of inbox warm-up, then 30 days of sending. **No calls, no videos, no visits.**

## What is in the repo

| File | What it does |
|---|---|
| `public/demo/hvac/index.html` | Mock-up of a home-service company site with the chat open. The company name, city and phone come from the link, so each prospect sees their own name. Marked "demo, not your real website", hidden from Google, and nothing typed is sent anywhere. |
| `public/desk/desk.js` | The chat assistant: asks the problem, urgency, details, address, name, phone, text consent and email, then books an arrival window. Flags gas smell, CO alarms, floods and no-heat as urgent and gives only "get safe, call 911 or the gas company" steps. Never gives repair advice. |
| `public/desk/` + `cloudflare/desk.mjs` | Live version for paying companies: one line on their site, settings and job emails handled by our server. |
| `scripts/desk_client.mjs` | Turns a new company's setup answers into the database entry and the line they paste on their site. |
| `scripts/find_prospects.py` | Free list of companies from OpenStreetMap or your own list of websites; finds their email and skips ones that already have chat. |
| `scripts/send_outreach.py` | Free sender: 20 emails a day from your mailbox, threaded follow-ups, stops on reply, honors opt-outs. |
| `scripts/hvac_outreach.py` | Run on your Mac. Reads your prospect CSV and writes a CSV with each prospect's demo link and three filled-in emails, ready to import into the sending tool. Skips bad emails, duplicates and rows you mark `skip`. |

Live demo (GitHub Pages, published from the `gh-pages` branch): `https://murugesh83.github.io/Techprominds/demo/hvac/#n=Keystone%20Comfort%20Heating&c=Allentown&s=PA&p=6105550123`

The outreach script uses this address by default. To update it after changing the demo, copy `public/demo/hvac/index.html` and `public/desk/desk.js` + `desk.css` onto the `gh-pages` branch (same folders) and push. The live version for paying companies (job emails) still runs on the main site's server.

Make the links:

```bash
python3 scripts/hvac_outreach.py ~/Desktop/prospects.csv ~/Desktop/to_send.csv
```

Keep prospect files on your Mac. Never commit them.

## Budget

| Item | Cost |
|---|---|
| 3 sending domains (e.g. techpromindshq.com), never your main domain | ~$35 |
| 6 inboxes (2 per domain), Google Workspace or Zoho | ~$15–45/mo |
| Sending tool with warm-up (Instantly or Smartlead, lowest plan) | ~$37/mo × 2 |
| Prospect list (Google Maps scraper such as Outscraper, ~1,000 rows) | ~$10–30 |
| Postal address for the email footer (PO box or virtual mailbox), required by CAN-SPAM | ~$10–15 |
| **Total** | **~$180–230** |

## $0 version (slower)

Uses only what you already have: the free demo on GitHub Pages, your existing techpromindus.com mailbox, free public company data, and three scripts on your Mac.

| Paid version | $0 version |
|---|---|
| 3 new domains, 6 inboxes | Your existing mailbox (the website already sends through Zoho, so SMTP and IMAP should be on; Zoho's free plan doesn't include them) |
| Sending tool | `scripts/send_outreach.py`: sends 20 a day, follow-ups on day 3 and 7 in the same thread, stops when someone replies, keeps opt-outs and bounces off the list |
| Paid list of companies | `scripts/find_prospects.py`: free OpenStreetMap data plus each company's own website; or paste websites you copy from Google Maps |
| PO box | A postal address you already have (CAN-SPAM requires a real one in every email) |
| ~800 companies in 30 days | ~150 companies a month (20 emails a day, 3 per company) |

Run on your Mac, in the Techprominds folder:

```bash
python3 scripts/find_prospects.py PA NJ OH --out ~/Desktop/prospects.csv
```

```bash
python3 scripts/hvac_outreach.py ~/Desktop/prospects.csv ~/Desktop/to_send.csv --sender "Murugesh"
```

```bash
python3 scripts/send_outreach.py ~/Desktop/to_send.csv --dry-run
```

Then every weekday (it asks for a Zoho app password, which it never saves):

```bash
SMTP_USER=you@techpromindus.com python3 scripts/send_outreach.py ~/Desktop/to_send.csv
```

It prints `ANSWER:` for each company that replied. Answer those by hand, using the reply rules below.

**Fully automatic (recommended):** one command on your Mac does all of the above and then sends by itself every weekday at 9:37 AM. Your app password goes into the Mac Keychain, and you get a notification when a company replies.

```bash
bash scripts/start_outreach.sh PA NJ OH
```

Check progress with `bash scripts/setup_mac_autosend.sh --status`; stop with `bash scripts/setup_mac_autosend.sh --stop`.

Risks of the free version:
- You send from your main domain. Spam complaints could push all techpromindus.com email, including customer confirmations, into spam. Keep to 20 a day, plain text, well-targeted companies, and remove opt-outs at once.
- It's slower. Judge after ~300 companies (2 months): 3+ positive replies means keep going; 0–1 means stop.
- The OpenStreetMap search couldn't be tested live from the cloud session (the connection kept dropping), and small trades are patchily mapped. If it finds too few companies, copy websites from Google Maps into `sites.txt` and run `find_prospects.py --sites sites.txt`.

## Steps

| When | Do |
|---|---|
| Day 1 | Buy 3 sending domains. Set up 2 inboxes each. Add SPF, DKIM and DMARC. |
| Day 1 | Connect the 6 inboxes to the sending tool and turn on warm-up. |
| Day 1 | Open one demo link on your phone to check it (already live on GitHub Pages). |
| Day 2–10 | Build the list: HVAC and plumbing companies in PA, NJ, OH, NY, MD. Keep companies with a website, 10–300 Google reviews (about 1–10 staff), and a findable email. Open each site; mark `skip` if it already has a chat box or AI assistant. Target 800 prospects. |
| Day 14–21 | Warm-up done. Run the script, import `to_send.csv`, set the 3-email sequence (day 0, day 3, day 7). |
| Next 30 days | Send at most 25 emails per inbox per day (150/day). About 800 prospects and 2,000 emails in total. Plain text, no images, no open tracking. |
| Daily, 15 min | Answer replies (rules below). Log everything in the tracking sheet. |

## The emails

The script fills these in. Edit the wording in `scripts/hvac_outreach.py`, then add your real postal address in the footer.

**Email 1, subject "{Company} after 5 PM":** someone with no heat at 9 PM who gets voicemail calls the next company; here is a working demo on a mock-up of your site; it flags urgent jobs and books a window; it never gives repair advice; free for 30 days.

**Email 2, day 3:** home-service companies miss about 1 in 4 calls; the demo is still there; reply "yes" and it's set up in about 10 minutes, all by email.

**Email 3, day 7:** last note; no worries if it's not a problem; the link.

Every email has your name, "Techpro Minds", your postal address, and "Reply no and I won't email again". Remove anyone who says no, unsubscribe or stop within a day.

## The offer

| | |
|---|---|
| Trial | Free for 30 days, no card needed |
| After the trial | $197/month founding price for the first 10 companies, then $297/month. No contract. Cancel by email. |
| What they get now | 24/7 website chat that takes the job, flags emergencies, books an arrival window, and emails them the job details instantly |
| What comes later | Missed-call text-back (needs 10DLC text registration first, so don't promise it yet) |

At $197–297/month, $10K/month means about 34–51 paying companies.

## Answering replies

You can have AI draft every reply. Read it before sending.

Rules:

- Keep it all in writing. If they ask for a call: "I keep everything in email so you have it to forward to your team. Happy to answer anything here."
- Promise only what exists. It is website chat today. It does not answer phones and does not plug into ServiceTitan, Housecall Pro or Jobber yet; it emails the job to them.
- The assistant never gives repair advice, and you never say it does.
- Answer within one business day.

| They say | Reply with |
|---|---|
| "How much?" | Free for 30 days, then $197/month founding price, no contract. |
| "We answer our phones." | Good. This catches the people who visit your site at night and won't call, and books them before they try someone else. |
| "We already have a chat." | Thanks, sorry for the email. Mark them done. |
| "Does it work with our software?" | Today it emails you each job with all details, and you add it to your schedule. |
| "Is it safe? Will it tell people to fix things?" | No. It never gives repair advice. For gas, CO or floods it tells them to get safe and call 911 or the gas company, and marks the job urgent. |
| "Who are you?" | A small studio in Pennsylvania that builds this for home-service companies. |
| "Yes" / "Send it" | Send the setup form (below). |
| "No" / "Stop" | Remove right away. No reply needed. |

## When someone says yes

The live version is built: the chat loads the company's settings from our server, and each finished chat is saved and emailed to the company's job inbox (retried every 10 minutes if email fails). Homeowner details are deleted after 30 days.

1. Send a short form (Google Forms or Tally): company name, phone, service ZIP codes, office hours, services, emergency policy, diagnostic fee wording, brands, the email that should receive jobs, their website address, and who edits it (WordPress, Wix, Squarespace, or a web person).
2. Save the answers as `answers.json` on your Mac (example in `scripts/desk_client.mjs`), then:

```bash
node scripts/desk_client.mjs answers.json > client.sql
```

```bash
npx wrangler d1 execute techpro-minds-inquiries --remote --file client.sql
```

3. Open `https://techpromindus.com/desk/test.html?c=THEIR-ID`, finish one chat, and check that the job email arrives.
4. Email them the one line the script prints, to paste before `</body>` on their site (or into their site builder's "custom code" box).
5. Day 25 of the trial: send a Stripe Payment Link for $197/month.

One-time setup before the first client (run once when deploying this branch):

```bash
npx wrangler d1 migrations apply techpro-minds-inquiries --remote
```

## Pass or fail

| After ~800 prospects | Means | Do |
|---|---|---|
| 8+ positive replies and 2+ companies install the trial | People want it | Keep going, add inboxes, plan for 34–51 paying companies |
| 3–7 positive replies | Some interest | Change the subject line or offer, or try plumbing only, then run another 800 |
| 0–2 positive replies | Not working by cold email | Stop. Total loss about $200 |

Also watch: bounce rate under 3% (above that, clean the list); spam complaints near zero.

A positive reply means they ask a question, ask the price, or say yes. "No thanks" and out-of-office replies don't count.

## Tracking sheet columns

`company, email, state, sent_date, replied (Y/N), positive (Y/N), reply_type (price / question / yes / no), trial_started, installed, paid, notes`

## Rules to stay legal and fair

- CAN-SPAM: real postal address, honest subject line, clear opt-out, remove opt-outs within 10 business days (do it within 1).
- Send only to business email addresses.
- Never text or call prospects.
- The demo is only sent to that company. It says it's a demo and not their real site, uses no logos or photos from their site, and is hidden from search engines.
- After install, text messages to their customers go only to people who asked to be texted in the chat.
