import unittest
from experiments.arithmetic import evaluate

class Arithmetic(unittest.TestCase):
    def test_cases(self):
        for text,status in [('391','PASS'),('427','WRONG_VALUE'),('17*23=391','FORMAT_ONLY'),('17 * 23 = 391\n\nResultado: 391','FORMAT_ONLY'),('17*23=391\nResultado: 427','WRONG_VALUE'),('unknown','UNPARSED')]:
            self.assertEqual(evaluate(text,391),status)
