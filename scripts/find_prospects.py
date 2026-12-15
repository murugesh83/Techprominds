#!/usr/bin/env python3
"""Find heating, cooling and plumbing companies for free, and their contact emails.

Run on your own Mac (it visits company websites, so it needs normal internet):

    python3 scripts/find_prospects.py PA NJ OH --out prospects.csv
    python3 scripts/find_prospects.py --sites sites.txt --out prospects.csv   # websites you copied from Google Maps

sites.txt: one line per company, "website" or "website, company name, city, state".

How it works:
1. Asks OpenStreetMap (free, public data) for businesses tagged as HVAC or plumbers in each state.
2. Opens each company's website (home page plus a contact page), politely and respecting robots.txt.
3. Collects business email addresses shown on the site, and marks companies that already have
   a chat box or AI assistant as skip (no point pitching them).
4. Writes a CSV that scripts/hvac_outreach.py reads.

Prospect files hold business contact details: keep them on your Mac and never commit them.
OpenStreetMap data is © OpenStreetMap contributors (ODbL).
"""
import argparse
import csv
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from concurrent.futures import ThreadPoolExecutor
from html import unescape

OVERPASS = "https://overpass-api.de/api/interpreter"
UA = "Mozilla/5.0 (compatible; business-contact-check/1.0)"
MAX_BYTES = 400_000
CONTACT_PATHS = ["/contact", "/contact-us", "/contact.html", "/about", "/about-us"]

# Chat boxes and AI assistants already on the site -> skip the company.
CHAT_SIGNS = {
    "intercom": "Intercom", "drift.com": "Drift", "tawk.to": "Tawk", "livechatinc": "LiveChat",
    "podium.com": "Podium", "birdeye": "Birdeye", "js.hs-scripts.com": "HubSpot", "tidio": "Tidio",
    "crisp.chat": "Crisp", "zopim": "Zendesk chat", "zdassets.com": "Zendesk", "olark": "Olark",
    "smith.ai": "Smith.ai", "ruby.com": "Ruby", "servicetitan.com/chat": "ServiceTitan chat",
    "scheduler.servicetitan": "ServiceTitan scheduler", "housecallpro.com": "Housecall Pro booking",
    "getjobber.com": "Jobber booking", "chatbot": "chatbot", "ai assistant": "AI assistant",
    "leadconnectorhq": "GoHighLevel chat", "widgets.leadconnector": "GoHighLevel chat",
    "webchat": "web chat", "callrail.com/form": "CallRail", "nicejob": "NiceJob",
}
# National brands and franchises: corporate offices rarely buy from cold email.
CHAINS = re.compile(r"\b(home depot|lowe'?s|sears|roto-?rooter|mr\.? rooter|one hour|ars\b|rescue rooter|"
                    r"benjamin franklin plumbing|aire serv|service experts)\b", re.I)
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,24}")
BAD_EMAIL = re.compile(r"(example\.|sentry|wixpress|godaddy|domain\.com|yourdomain|email\.com|\.png|\.jpg|\.gif|\.webp|"
                       r"\.svg|noreply|no-reply|donotreply|privacy@|abuse@|webmaster@|wordpress)", re.I)
GOOD_LOCAL = ("info", "office", "service", "contact", "hello", "sales", "admin", "support", "schedule", "booking")


def overpass_query(state):
    q = f"""[out:json][timeout:240];
area["ISO3166-2"="US-{state}"][admin_level=4]->.a;
(
  nwr["craft"~"^(hvac|plumber|heating_engineer)$"](area.a);
  nwr["shop"="hvac"](area.a);
  nwr["trade"~"^(hvac|plumbing)$"](area.a);
);
out center tags;"""
    data = urllib.parse.urlencode({"data": q}).encode()
    req = urllib.request.Request(OVERPASS, data=data, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return json.load(r).get("elements", [])
        except (urllib.error.URLError, TimeoutError) as e:
            print(f"  OpenStreetMap busy ({e}); retrying…", file=sys.stderr)
            time.sleep(20 * (attempt + 1))
    return []


def businesses(elements, state):
    out = {}
    for el in elements:
        t = el.get("tags", {})
        name = (t.get("name") or "").strip()
        if not name or CHAINS.search(name):
            continue
        site = (t.get("website") or t.get("contact:website") or t.get("url") or "").strip()
        if site and not site.startswith(("http://", "https://")):
            site = "https://" + site
        email = (t.get("email") or t.get("contact:email") or "").strip().lower()
        key = (urllib.parse.urlsplit(site).netloc.lower().removeprefix("www.") if site else name.lower())
        if key in out:
            continue
        out[key] = {
            "company": name[:60], "first_name": "", "email": email if EMAIL_RE.fullmatch(email or "-") else "",
            "city": (t.get("addr:city") or "").strip(), "state": (t.get("addr:state") or state).strip()[:2].upper(),
            "phone": (t.get("phone") or t.get("contact:phone") or "").strip(), "website": site,
            "skip": "", "skip_reason": "", "source": "OpenStreetMap",
        }
    return list(out.values())


def sites_from_file(path):
    out, seen = [], set()
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = [x.strip() for x in line.split(",")]
            if not parts[0] or parts[0].startswith("#"):
                continue
            site = parts[0] if parts[0].startswith(("http://", "https://")) else "https://" + parts[0]
            host = urllib.parse.urlsplit(site).netloc.lower().removeprefix("www.")
            if not host or host in seen:
                continue
            seen.add(host)
            name = parts[1] if len(parts) > 1 and parts[1] else host.split(".")[0].replace("-", " ").title()
            out.append({"company": name[:60], "first_name": "", "email": "", "city": parts[2] if len(parts) > 2 else "",
                        "state": (parts[3] if len(parts) > 3 else "")[:2].upper(), "phone": "", "website": site,
                        "skip": "", "skip_reason": "", "source": "your list"})
    return out


_robots = {}


def allowed(url):
    parts = urllib.parse.urlsplit(url)
    base = f"{parts.scheme}://{parts.netloc}"
    if base not in _robots:
        rp = urllib.robotparser.RobotFileParser()
        try:
            req = urllib.request.Request(base + "/robots.txt", headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=8) as r:
                rp.parse(r.read(50_000).decode("utf-8", "ignore").splitlines())
        except Exception:
            rp.parse([])  # no robots.txt: allowed
        _robots[base] = rp
    return _robots[base].can_fetch(UA, url)


def fetch(url):
    if not allowed(url):
        return ""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    try:
        with urllib.request.urlopen(req, timeout=12) as r:
            if "html" not in (r.headers.get("Content-Type") or "html"):
                return ""
            return r.read(MAX_BYTES).decode("utf-8", "ignore")
    except Exception:
        return ""


def pick_email(found, site):
    domain = urllib.parse.urlsplit(site).netloc.lower().removeprefix("www.")
    emails = []
    for e in found:
        e = e.lower().strip(".")
        if BAD_EMAIL.search(e) or e in emails:
            continue
        emails.append(e)
    if not emails:
        return ""
    def score(e):
        local, _, dom = e.partition("@")
        return (dom.endswith(domain) if domain else False, local in GOOD_LOCAL, -len(e))
    return max(emails, key=score)


def chat_on(html):
    low = html.lower()
    for sign, label in CHAT_SIGNS.items():
        if sign in low:
            return label
    return ""


def check_site(b):
    site = b["website"]
    if not site:
        if not b["email"]:
            b["skip"], b["skip_reason"] = "yes", "no website or email"
        return b
    pages = [fetch(site)]
    if not pages[0] and site.startswith("https://"):
        pages[0] = fetch("http://" + site[8:])
    if not pages[0]:
        b["skip"], b["skip_reason"] = ("yes", "website not reachable") if not b["email"] else ("", "")
        return b
    chat = chat_on(pages[0])
    if chat:
        b["skip"], b["skip_reason"] = "yes", f"already has {chat}"
        return b
    found = re.findall(r"mailto:([^\"'?>\s]+)", pages[0], re.I) + EMAIL_RE.findall(unescape(pages[0]))
    if not found and not b["email"]:
        root = "{0.scheme}://{0.netloc}".format(urllib.parse.urlsplit(site))
        for path in CONTACT_PATHS:
            html = fetch(root + path)
            if html:
                found += re.findall(r"mailto:([^\"'?>\s]+)", html, re.I) + EMAIL_RE.findall(unescape(html))
                if found:
                    break
    best = pick_email([urllib.parse.unquote(f) for f in found], site)
    b["email"] = b["email"] or best
    if not b["email"]:
        b["skip"], b["skip_reason"] = "yes", "no email on website"
    return b


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("states", nargs="*", help="two-letter state codes, e.g. PA NJ OH")
    ap.add_argument("--sites", help="text file of company websites, one per line")
    ap.add_argument("--out", default="prospects.csv")
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()

    if not a.states and not a.sites:
        ap.error("give state codes, --sites FILE, or both")
    found = sites_from_file(a.sites) if a.sites else []
    for st in (s.upper() for s in a.states):
        if not re.fullmatch(r"[A-Z]{2}", st):
            sys.exit(f"Not a state code: {st}")
        print(f"{st}: asking OpenStreetMap…")
        bs = businesses(overpass_query(st), st)
        print(f"{st}: {len(bs)} independent companies")
        found += bs
        time.sleep(5)  # be gentle with the free OpenStreetMap server

    print(f"Checking {len(found)} websites (a few minutes)…")
    with ThreadPoolExecutor(max_workers=a.workers) as pool:
        checked = list(pool.map(check_site, found))

    fields = ["company", "first_name", "email", "city", "state", "phone", "website", "skip", "skip_reason", "source"]
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(checked)
    ready = sum(1 for b in checked if b["email"] and not b["skip"])
    reasons = {}
    for b in checked:
        if b["skip"]:
            reasons[b["skip_reason"]] = reasons.get(b["skip_reason"], 0) + 1
    print(f"\nWrote {a.out}: {ready} ready to email, {len(checked) - ready} skipped")
    for r, n in sorted(reasons.items(), key=lambda x: -x[1]):
        print(f"  {n:4d}  {r}")
    print("\nNext: python3 scripts/hvac_outreach.py", a.out, "to_send.csv")


if __name__ == "__main__":
    main()
