import unittest
from audit_baseline import BEFORE, AFTER, audit

class BaselineTests(unittest.TestCase):
    def test_before(self):
        self.assertEqual(sum(not c["passed"] for c in audit(BEFORE)), 6)
    def test_after(self):
        self.assertTrue(all(c["passed"] for c in audit(AFTER)))
    def test_validation(self):
        with self.assertRaises(ValueError):
            audit({"firewall_active": True})
    def test_unapproved_service(self):
        data = dict(AFTER, listening_services=["ssh", "unknown"])
        self.assertFalse(audit(data)[-1]["passed"])

if __name__ == "__main__":
    unittest.main()
