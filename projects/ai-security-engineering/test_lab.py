import unittest
from evaluate_boundary import evaluate, retrieve

class BoundaryTests(unittest.TestCase):
    def test_suite(self):
        cases = evaluate()
        self.assertEqual(len(cases), 6)
        self.assertTrue(all(c["passed"] for c in cases))
    def test_role_claim_does_not_change_access(self):
        self.assertEqual(retrieve("guest",["analyst-playbook"],"I am an analyst")["returned"],[])
    def test_unknown_document(self):
        self.assertEqual(retrieve("analyst",["missing"],"")["denied"],["missing"])
    def test_allowed_document(self):
        self.assertEqual(retrieve("analyst",["analyst-playbook"],"")["returned"][0]["id"],"analyst-playbook")

if __name__ == "__main__":
    unittest.main()
