#!/usr/bin/env python3
"""Send the 3-email sequence from your existing mailbox, a few a day, for free.

Run once each weekday on your Mac:

    python3 scripts/send_outreach.py to_send.csv            # sends today's batch
    python3 scripts/send_outreach.py to_send.csv --dry-run  # shows what it would send

to_send.csv comes from scripts/hvac_outreach.py. Progress is kept in outreach_state.csv next to it.

Before each batch it reads your inbox (IMAP). Anyone who replied gets no more emails, and
"unsubscribe / stop / remove / not interested" replies go on a do-not-email list. Bounces are
marked too. Follow-ups go 3 and 7 days after the first email, in the same thread.

Settings (environment variables or the prompt):
    SMTP_USER   your mailbox, e.g. murugesan.sagadevan@techpromindus.com
    SMTP_PASS   an app-specific password (Zoho: My Account > Security > App Passwords).
                Asked for if not set; never saved.
    SMTP_HOST   default smtp.zoho.com     IMAP_HOST   default imap.zoho.com
    FROM_NAME   default "Murugesh, Techpro Minds"

Keep it small: the default is 20 emails a day from one mailbox, with a pause between each.
"""
import argparse
import csv
import datetime as dt
import email.utils
import getpass
import imaplib
import os
import random
import re
import smtplib
import subprocess
import sys
import time
from email.message import EmailMessage
from email import message_from_bytes

FOLLOW_UP_DAYS = {2: 3, 3: 4}  # step 2 goes 3 days after step 1; step 3 goes 4 days after step 2
OPT_OUT = re.compile(r"\b(unsubscribe|stop|remove me|take me off|not interested|no thanks|don'?t email|do not email)\b", re.I)
STATE_FIELDS = ["email", "company", "step", "last_sent", "first_message_id", "status", "note"]


KEYCHAIN_SERVICE = "techpro-outreach"


def keychain_password(account):
    """On a Mac, read the app password saved by scripts/setup_mac_autosend.sh (never stored in a file)."""
    if sys.platform != "darwin":
        return ""
    r = subprocess.run(["security", "find-generic-password", "-s", KEYCHAIN_SERVICE, "-a", account, "-w"],
                       capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def notify(text):
    """Show a Mac notification (used when someone replies)."""
    if sys.platform == "darwin":
        safe = text.replace("\\", "").replace('"', "'")[:200]
        subprocess.run(["osascript", "-e", f'display notification "{safe}" with title "Techpro outreach" sound name "Glass"'],
                       capture_output=True)


def now():
    return dt.datetime.now().astimezone()


def load_state(path):
    if not os.path.exists(path):
        return {}
    with open(path, newline="", encoding="utf-8") as f:
        return {r["email"]: r for r in csv.DictReader(f)}


def save_state(path, state):
    tmp = path + ".tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=STATE_FIELDS)
        w.writeheader()
        w.writerows(state.values())
    os.replace(tmp, path)


def plan(prospects, state, cap, today):
    """Return [(prospect, step)] to send today: due follow-ups first, then new prospects."""
    todo = []
    for p in prospects:
        s = state.get(p["email"])
        if not s or s["status"] != "active":
            continue
        step = int(s["step"]) + 1
        if step > 3:
            continue
        last = dt.date.fromisoformat(s["last_sent"][:10])
        if (today - last).days >= FOLLOW_UP_DAYS[step]:
            todo.append((p, step))
    for p in prospects:
        if p["email"] not in state:
            todo.append((p, 1))
    return todo[:cap]


def build(p, step, sender, from_name, first_message_id):
    m = EmailMessage()
    m["From"] = email.utils.formataddr((from_name, sender))
    m["To"] = p["email"]
    subject = p["subject_1"]
    m["Subject"] = subject if step == 1 else "Re: " + subject
    m["Date"] = email.utils.formatdate(localtime=True)
    m["Message-ID"] = email.utils.make_msgid(domain=sender.split("@")[1])
    if step > 1 and first_message_id:
        m["In-Reply-To"] = first_message_id
        m["References"] = first_message_id
    m["List-Unsubscribe"] = f"<mailto:{sender}?subject=unsubscribe>"
    m.set_content(p[f"email_{step}"])
    return m


def scan_inbox(imap, state, since):
    """Mark prospects who replied, opted out or bounced. Returns counts."""
    counts = {"replied": 0, "optout": 0, "bounced": 0}
    imap.select("INBOX", readonly=True)
    typ, data = imap.search(None, "SINCE", since.strftime("%d-%b-%Y"))
    if typ != "OK":
        return counts
    for num in data[0].split():
        typ, msg_data = imap.fetch(num, "(BODY.PEEK[])")
        if typ != "OK" or not msg_data or not isinstance(msg_data[0], tuple):
            continue
        msg = message_from_bytes(msg_data[0][1])
        sender = email.utils.parseaddr(msg.get("From", ""))[1].lower()
        body = ""
        for part in (msg.walk() if msg.is_multipart() else [msg]):
            if part.get_content_type() == "text/plain":
                body += (part.get_payload(decode=True) or b"").decode(part.get_content_charset() or "utf-8", "ignore")
        if re.search(r"mailer-daemon|postmaster", sender):
            for addr, s in state.items():
                if s["status"] == "active" and addr in body.lower():
                    s["status"], s["note"] = "bounced", "bounce notice"
                    counts["bounced"] += 1
            continue
        s = state.get(sender)
        if not s or s["status"] not in ("active", "done"):
            continue
        first_lines = "\n".join(l for l in body.splitlines() if not l.startswith(">"))[:500]
        if OPT_OUT.search(first_lines) or OPT_OUT.search(msg.get("Subject", "")) or re.fullmatch(r"\s*no\.?\s*", first_lines or "x", re.I):
            s["status"], s["note"] = "optout", "asked not to be emailed"
            counts["optout"] += 1
        else:
            s["status"], s["note"] = "replied", "replied: answer by hand"
            counts["replied"] += 1
    return counts


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("to_send")
    ap.add_argument("--state", help="progress file (default: outreach_state.csv next to to_send)")
    ap.add_argument("--cap", type=int, default=20, help="most emails per run (default 20)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check", action="store_true", help="only test the mailbox login (SMTP and IMAP), send nothing")
    ap.add_argument("--weekend", action="store_true", help="allow sending on Saturday/Sunday")
    ap.add_argument("--min-gap", type=int, default=60, help="seconds between emails (randomized up to 2x)")
    a = ap.parse_args()

    state_path = a.state or os.path.join(os.path.dirname(os.path.abspath(a.to_send)), "outreach_state.csv")
    with open(a.to_send, newline="", encoding="utf-8") as f:
        prospects = [r for r in csv.DictReader(f) if r.get("email") and r.get("email_1")]
    state = load_state(state_path)
    today = now().date()
    if today.weekday() >= 5 and not a.weekend and not a.dry_run and not a.check:
        sys.exit("It's the weekend; business owners read Monday. Run again on a weekday (or pass --weekend).")

    sender = os.environ.get("SMTP_USER") or input("Mailbox to send from: ").strip()
    from_name = os.environ.get("FROM_NAME", "Murugesh, Techpro Minds")
    password = None if a.dry_run else (os.environ.get("SMTP_PASS") or keychain_password(sender)
                                       or getpass.getpass(f"App password for {sender}: "))

    if a.check:
        smtp = smtplib.SMTP_SSL(os.environ.get("SMTP_HOST", "smtp.zoho.com"), 465, timeout=30)
        smtp.login(sender, password)
        smtp.quit()
        imap = imaplib.IMAP4_SSL(os.environ.get("IMAP_HOST", "imap.zoho.com"))
        imap.login(sender, password)
        imap.logout()
        print(f"Mailbox login works for {sender} (sending and reading).")
        return

    if not a.dry_run and state:
        imap = imaplib.IMAP4_SSL(os.environ.get("IMAP_HOST", "imap.zoho.com"))
        imap.login(sender, password)
        firsts = [dt.date.fromisoformat(s["last_sent"][:10]) for s in state.values() if s.get("last_sent")]
        counts = scan_inbox(imap, state, min(firsts) - dt.timedelta(days=1) if firsts else today)
        imap.logout()
        save_state(state_path, state)
        print("Inbox: {replied} new replies, {optout} opt-outs, {bounced} bounces".format(**counts))
        if counts["replied"]:
            notify(f"{counts['replied']} compan{'y' if counts['replied'] == 1 else 'ies'} replied. Check your inbox and answer today.")
        for s in state.values():
            if s["status"] == "replied" and s["note"].startswith("replied"):
                print(f"  ANSWER: {s['company']} <{s['email']}>")

    todo = plan(prospects, state, a.cap, today)
    if not todo:
        print("Nothing to send today.")
        return
    print(f"{'Would send' if a.dry_run else 'Sending'} {len(todo)} emails:")
    smtp = None
    if not a.dry_run:
        smtp = smtplib.SMTP_SSL(os.environ.get("SMTP_HOST", "smtp.zoho.com"), 465, timeout=30)
        smtp.login(sender, password)
    try:
        for i, (p, step) in enumerate(todo):
            s = state.get(p["email"], {})
            m = build(p, step, sender, from_name, s.get("first_message_id", ""))
            print(f"  step {step}  {p['company']} <{p['email']}>  “{m['Subject']}”")
            if a.dry_run:
                continue
            try:
                smtp.send_message(m)
            except smtplib.SMTPRecipientsRefused:
                state[p["email"]] = {**{k: "" for k in STATE_FIELDS}, **s, "email": p["email"], "company": p["company"],
                                     "status": "bounced", "note": "address refused"}
                save_state(state_path, state)
                continue
            state[p["email"]] = {
                "email": p["email"], "company": p["company"], "step": str(step), "last_sent": now().isoformat(timespec="seconds"),
                "first_message_id": s.get("first_message_id") or m["Message-ID"],
                "status": "active" if step < 3 else "done", "note": "",
            }
            save_state(state_path, state)  # saved after every email, so a crash never double-sends
            if i < len(todo) - 1:
                time.sleep(random.uniform(a.min_gap, a.min_gap * 2))
    finally:
        if smtp:
            smtp.quit()
    if not a.dry_run:
        print(f"Done. Progress saved in {state_path}")


if __name__ == "__main__":
    main()
