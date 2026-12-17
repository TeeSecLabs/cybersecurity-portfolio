import json
import unittest
from pathlib import Path
from audit_policies import audit

HERE = Path(__file__).resolve().parent

class CloudPolicyTests(unittest.TestCase):
    def test_fixture(self):
        findings = audit(json.loads((HERE / "sample_policies.json").read_text()))
        self.assertEqual(len(findings), 3)
        self.assertEqual([f["rule"] for f in findings],
                         ["wildcard_action", "unrestricted_resource", "wildcard_action"])
        self.assertEqual({f["policy"] for f in findings},
                         {"demo-overbroad", "demo-service-wildcard"})

    def test_condition_requires_review(self):
        data = {"policies": [{"name": "test", "document": {"Statement": {
            "Effect": "Allow", "Action": "s3:GetObject",
            "Resource": "arn:aws:s3:::fictional/reports/*",
            "Condition": {"Bool": {"aws:SecureTransport": "true"}}
        }}}]}
        self.assertEqual(audit(data)[0]["rule"], "manual_review")

    def test_invalid_document(self):
        with self.assertRaises(ValueError):
            audit({"policies": [{"name": "broken"}]})

if __name__ == "__main__":
    unittest.main()
