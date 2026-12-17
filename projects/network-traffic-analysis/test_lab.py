import unittest
from analyze_flows import SAMPLE, analyze

class FlowTests(unittest.TestCase):
    def test_expected(self):
        output = analyze(SAMPLE)
        self.assertEqual(output["flows"], 4)
        self.assertEqual([(f["id"], f["rule"]) for f in output["findings"]],
                         [("F2","unexpected_outbound_port"), ("F3","large_outbound_flow")])
    def test_threshold(self):
        self.assertEqual(len(analyze(SAMPLE, 3000000)["findings"]), 1)
    def test_internal_ignored(self):
        self.assertEqual(analyze([SAMPLE[3]])["findings"], [])
    def test_invalid_port(self):
        with self.assertRaises(ValueError):
            analyze([dict(SAMPLE[0],port=99999)])

if __name__ == "__main__":
    unittest.main()
