import unittest
from triage_tickets import TICKETS, triage

class TicketTests(unittest.TestCase):
    def test_priorities(self):
        self.assertEqual([triage(t)["priority"] for t in TICKETS],
                         ["P1","P2","P3","security-review","P3"])
    def test_security_overrides(self):
        out = triage(dict(TICKETS[0],security_signal=True))
        self.assertEqual(out["route"],"security team")
    def test_invalid_category(self):
        with self.assertRaises(ValueError):
            triage(dict(TICKETS[0],category="unknown"))
    def test_safe_login_checks(self):
        steps = " ".join(triage(TICKETS[1])["initial_checks"])
        self.assertIn("never request passwords",steps)

if __name__ == "__main__":
    unittest.main()
