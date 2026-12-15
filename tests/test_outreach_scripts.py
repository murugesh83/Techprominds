"""Run: python3 -m unittest tests/test_outreach_scripts.py"""
import datetime as dt
import os
import sys
import unittest
from email.message import EmailMessage

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import find_prospects as fp  # noqa: E402
import send_outreach as so  # noqa: E402


def prospect(email, company="Acme Air"):
    return {"email": email, "company": company, "subject_1": f"{company} after 5 PM",
            "email_1": "first", "email_2": "second", "email_3": "third"}


class FakeImap:
    def __init__(self, messages):
        self.messages = messages

    def select(self, *a, **k):
        return "OK", [b"1"]

    def search(self, *a):
        return "OK", [" ".join(str(i + 1) for i in range(len(self.messages))).encode()]

    def fetch(self, num, what):
        return "OK", [(b"x", self.messages[int(num) - 1].as_bytes())]


def mail(frm, body, subject="Re: Acme Air after 5 PM"):
    m = EmailMessage()
    m["From"], m["Subject"] = frm, subject
    m.set_content(body)
    return m


class FindProspects(unittest.TestCase):
    def test_businesses_dedupes_skips_chains_and_fixes_urls(self):
        els = [
            {"tags": {"name": "Keystone Comfort", "website": "keystone.example", "addr:city": "Allentown", "phone": "610"}},
            {"tags": {"name": "Keystone Comfort LLC", "contact:website": "https://www.keystone.example/"}},
            {"tags": {"name": "Roto-Rooter Plumbing", "website": "https://rr.example"}},
            {"tags": {"name": "", "website": "https://noname.example"}},
            {"tags": {"name": "Smith Plumbing", "email": "office@smith.example"}},
        ]
        bs = fp.businesses(els, "PA")
        self.assertEqual([b["company"] for b in bs], ["Keystone Comfort", "Smith Plumbing"])
        self.assertEqual(bs[0]["website"], "https://keystone.example")
        self.assertEqual(bs[0]["state"], "PA")
        self.assertEqual(bs[1]["email"], "office@smith.example")

    def test_pick_email_prefers_own_domain_and_generic_inbox(self):
        found = ["photo@2x.png", "jane@gmail.com", "info@keystone.example", "noreply@keystone.example", "abc@sentry.io"]
        self.assertEqual(fp.pick_email(found, "https://www.keystone.example"), "info@keystone.example")
        self.assertEqual(fp.pick_email(["user@example.com"], "https://x.example"), "")

    def test_sites_file(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("# my list\nkeystone-comfort.example, Keystone Comfort, Allentown, pa\nhttps://www.keystone-comfort.example\nsmith.example\n\n")
        bs = fp.sites_from_file(f.name)
        os.unlink(f.name)
        self.assertEqual([(b["company"], b["state"]) for b in bs], [("Keystone Comfort", "PA"), ("Smith", "")])

    def test_chat_detection(self):
        self.assertEqual(fp.chat_on('<script src="https://widget.podium.com/x.js">'), "Podium")
        self.assertEqual(fp.chat_on("<p>We fix furnaces</p>"), "")

    def test_check_site_marks_chat_and_finds_email(self):
        pages = {"https://a.example": '<a href="mailto:office@a.example">Email</a>',
                 "https://b.example": '<script src="//code.tidio.co/x.js"></script> info@b.example'}
        orig = fp.fetch
        fp.fetch = lambda url: pages.get(url, "")
        try:
            a = fp.check_site({"website": "https://a.example", "email": "", "skip": "", "skip_reason": ""})
            b = fp.check_site({"website": "https://b.example", "email": "", "skip": "", "skip_reason": ""})
            c = fp.check_site({"website": "https://c.example", "email": "", "skip": "", "skip_reason": ""})
        finally:
            fp.fetch = orig
        self.assertEqual((a["email"], a["skip"]), ("office@a.example", ""))
        self.assertEqual((b["skip"], b["skip_reason"]), ("yes", "already has Tidio"))
        self.assertEqual((c["skip"], c["skip_reason"]), ("yes", "website not reachable"))


class SendOutreach(unittest.TestCase):
    today = dt.date(2026, 12, 16)

    def state_row(self, email, step, days_ago, status="active"):
        sent = (dt.datetime(2026, 12, 16, 9) - dt.timedelta(days=days_ago)).isoformat()
        return {"email": email, "company": "X", "step": str(step), "last_sent": sent,
                "first_message_id": "<m1@x>", "status": status, "note": ""}

    def test_plan_sends_due_follow_ups_first_then_new_and_respects_cap(self):
        ps = [prospect(f"p{i}@x.example") for i in range(6)]
        state = {
            "p0@x.example": self.state_row("p0@x.example", 1, 3),            # due step 2
            "p1@x.example": self.state_row("p1@x.example", 1, 2),            # not due yet
            "p2@x.example": self.state_row("p2@x.example", 2, 4),            # due step 3
            "p3@x.example": self.state_row("p3@x.example", 1, 9, "optout"),  # never again
        }
        todo = so.plan(ps, state, cap=3, today=self.today)
        self.assertEqual([(p["email"], s) for p, s in todo],
                         [("p0@x.example", 2), ("p2@x.example", 3), ("p4@x.example", 1)])

    def test_follow_up_is_threaded_with_unsubscribe_header(self):
        m = so.build(prospect("a@x.example"), 2, "me@techpromindus.com", "Me", "<m1@x>")
        self.assertEqual(m["Subject"], "Re: Acme Air after 5 PM")
        self.assertEqual(m["In-Reply-To"], "<m1@x>")
        self.assertIn("unsubscribe", m["List-Unsubscribe"])
        self.assertEqual(m.get_content().strip(), "second")

    def test_inbox_scan_stops_on_reply_optout_and_bounce(self):
        state = {e: self.state_row(e, 1, 1) for e in ["yes@a.example", "no@b.example", "gone@c.example", "quiet@d.example"]}
        imap = FakeImap([
            mail("Owner <yes@a.example>", "How much is it?\n\n> quoted text stop"),
            mail("no@b.example", "Please remove me from your list"),
            mail("MAILER-DAEMON@zoho.com", "Delivery failed for gone@c.example", "Undelivered"),
            mail("stranger@z.example", "hello"),
        ])
        counts = so.scan_inbox(imap, state, dt.date(2026, 12, 1))
        self.assertEqual(counts, {"replied": 1, "optout": 1, "bounced": 1})
        self.assertEqual(state["yes@a.example"]["status"], "replied")
        self.assertEqual(state["no@b.example"]["status"], "optout")
        self.assertEqual(state["gone@c.example"]["status"], "bounced")
        self.assertEqual(state["quiet@d.example"]["status"], "active")


if __name__ == "__main__":
    unittest.main()
