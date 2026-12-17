import json
import tempfile
import unittest
from pathlib import Path
from soc_triage import detect, load_events

HERE = Path(__file__).resolve().parent

class SocTests(unittest.TestCase):
    def test_sample_alerts(self):
        events = load_events(HERE / "sample_events.jsonl")
        self.assertEqual(len(events), 9)
        alerts = detect(events)
        self.assertEqual([a["rule"] for a in alerts],
                         ["repeated_auth_failures", "success_after_failure_burst"])
        self.assertEqual(alerts[0]["evidence_ids"], ["E01", "E02", "E03"])
        self.assertEqual(alerts[1]["evidence_ids"], ["E01", "E02", "E03", "E04"])
        self.assertTrue(alerts[1]["same_account_in_failures"])

    def test_no_alert_at_higher_threshold(self):
        self.assertEqual(detect(load_events(HERE / "sample_events.jsonl"), 4), [])

    def test_invalid_threshold(self):
        with self.assertRaises(ValueError):
            detect([], 0)

    def test_invalid_event(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.jsonl"
            path.write_text(json.dumps({"event_id": "E10"}), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_events(path)

if __name__ == "__main__":
    unittest.main()
