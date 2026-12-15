#!/usr/bin/env python3
"""Make a personalized demo link and filled-in emails for each HVAC/plumbing prospect.

Run on your own Mac. Prospect lists stay on your computer: never commit them.

    python3 scripts/hvac_outreach.py prospects.csv out.csv
    python3 scripts/hvac_outreach.py prospects.csv out.csv --base https://techpromindus.com/demo/hvac/   (once the main site serves it)

Input CSV columns (header row required; extra columns are kept and ignored):
    company, first_name, email, city, state, phone, website
Only company and email are required.

Output CSV: the input columns plus demo_link, subject_1, email_1, email_2, email_3,
ready to import into a cold-email tool (Instantly, Smartlead, etc.).
Rows are skipped (and listed) when the email is missing, the address is a duplicate,
or the 'skip' column says yes (use it for sites that already have chat or AI).
"""
import argparse
import csv
import re
import sys
from urllib.parse import quote

DEFAULT_BASE = "https://murugesh83.github.io/Techprominds/demo/hvac/"
SENDER = "Murugesh"  # change to the name on your sending inboxes
FOOTER = (
    "\n\n--\n{sender}, Techpro Minds\n"
    "[YOUR MAILING ADDRESS]\n"
    "Not interested? Reply \"no\" and I won't email again."
)

SUBJECT_1 = "{company} after 5 PM"

EMAIL_1 = """Hi {first},

When someone in {place} has no heat at 9 PM and gets voicemail, most of them call the next company on Google.

I set up a working example of a 24/7 booking assistant on a mock-up of your site, so you can try it as a customer:
{link}

It asks the right questions, flags no-heat and gas-smell jobs as urgent, books an arrival window and sends you the job details right away. It never gives repair advice.

Worth a try on your real site? Free for the first 30 days.{footer}"""

EMAIL_2 = """Hi {first},

Quick follow-up. Home-service companies miss roughly 1 in 4 calls, mostly after hours and when techs are on a job.

The demo built for {company} is still here: {link}

If you reply "yes", I'll set it up on your website. It takes about 10 minutes of your time, all by email.{footer}"""

EMAIL_3 = """Hi {first},

Last note from me. If after-hours bookings aren't a problem for {company}, no worries at all.

If they are, the demo is here: {link}{footer}"""

EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]{2,}$")


def clean(v, n):
    return re.sub(r"\s+", " ", (v or "")).strip()[:n]


def link_for(base, company, city, state, phone):
    parts = [("n", company)]
    if city:
        parts.append(("c", city))
    if state:
        parts.append(("s", state[:2].upper()))
    digits = re.sub(r"\D", "", phone or "")
    if len(digits) in (10, 11):
        parts.append(("p", digits[-10:]))
    return base + "#" + "&".join(k + "=" + quote(v, safe="") for k, v in parts)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("prospects")
    ap.add_argument("out")
    ap.add_argument("--base", default=DEFAULT_BASE)
    ap.add_argument("--sender", default=SENDER)
    ap.add_argument("--address", help="your postal address for the footer (required by CAN-SPAM)")
    a = ap.parse_args()

    with open(a.prospects, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        sys.exit("No rows found.")
    rows = [{(k or "").strip().lower(): v for k, v in r.items()} for r in rows]

    seen, out, skipped = set(), [], []
    footer = FOOTER.format(sender=a.sender)
    if a.address:
        footer = footer.replace("[YOUR MAILING ADDRESS]", " ".join(a.address.split())[:200])
    for i, r in enumerate(rows, start=2):
        email = clean(r.get("email"), 200).lower()
        company = clean(r.get("company"), 60)
        if (r.get("skip") or "").strip().lower() in ("y", "yes", "1", "true"):
            skipped.append((i, company, "marked skip"))
            continue
        if not company or not EMAIL_RE.match(email):
            skipped.append((i, company, "missing company or bad email"))
            continue
        if email in seen:
            skipped.append((i, company, "duplicate email"))
            continue
        seen.add(email)
        city, state = clean(r.get("city"), 40), clean(r.get("state"), 2)
        link = link_for(a.base, company, city, state, r.get("phone"))
        v = {
            "first": clean(r.get("first_name"), 40) or "there",
            "company": company,
            "place": city or "your area",
            "link": link,
            "footer": footer,
        }
        r.update({
            "email": email,
            "demo_link": link,
            "subject_1": SUBJECT_1.format(**v),
            "email_1": EMAIL_1.format(**v),
            "email_2": EMAIL_2.format(**v),
            "email_3": EMAIL_3.format(**v),
        })
        out.append(r)

    if not out:
        sys.exit("Nothing to write: every row was skipped.")
    fields = list(dict.fromkeys(k for r in out for k in r))
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(out)

    print(f"Wrote {len(out)} prospects to {a.out}")
    for line, company, why in skipped:
        print(f"  skipped row {line} ({company or 'no company'}): {why}")
    if "[YOUR MAILING ADDRESS]" in footer:
        print("Reminder: replace [YOUR MAILING ADDRESS] (CAN-SPAM needs a real postal address or PO box).")


if __name__ == "__main__":
    main()
