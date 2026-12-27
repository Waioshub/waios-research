import json
import unittest
from pathlib import Path
from experiments.arithmetic import evaluate

class Arithmetic(unittest.TestCase):
    def test_cases(self):
        for text,status in [('391','PASS'),('427','WRONG_VALUE'),('17*23=391','FORMAT_ONLY'),('17 * 23 = 391\n\nResultado: 391','FORMAT_ONLY'),('17*23=391\nResultado: 427','WRONG_VALUE'),('unknown','UNPARSED')]:
            self.assertEqual(evaluate(text,391),status)

    def test_signed_and_malformed_outputs(self):
        fixture = Path(__file__).parent / "fixtures" / "arithmetic_edge_cases.json"
        cases = json.loads(fixture.read_text(encoding="utf-8"))
        for case in cases:
            with self.subTest(case=case["case"]):
                self.assertEqual(evaluate(case["text"], case["expected"]), case["status"])
