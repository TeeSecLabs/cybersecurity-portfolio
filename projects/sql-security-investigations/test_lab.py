import unittest
from investigate import build_database, run_queries

class InvestigationTests(unittest.TestCase):
    def setUp(self):
        self.db = build_database()
    def tearDown(self):
        self.db.close()
    def test_repeat_failures(self):
        groups = run_queries(self.db)["repeat_failure_groups"]
        self.assertEqual(len(groups), 1)
        self.assertEqual((groups[0]["username"], groups[0]["failures"]), ("demo_ava", 3))
    def test_threshold(self):
        self.assertEqual(run_queries(self.db, 4)["repeat_failure_groups"], [])
    def test_timeline(self):
        rows = run_queries(self.db)["timeline"]
        self.assertEqual(len(rows), 8)
        self.assertIn("access_restricted", [r["event"] for r in rows])
        self.assertEqual([r["ts"] for r in rows], sorted(r["ts"] for r in rows))
    def test_future_filter(self):
        self.assertEqual(run_queries(self.db, since="2027-01-01T00:00:00Z")["timeline"], [])

if __name__ == "__main__":
    unittest.main()
