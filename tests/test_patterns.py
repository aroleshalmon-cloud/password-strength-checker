import unittest
from analyzer.pattern_detector import detect_patterns

class PatternTests(unittest.TestCase):
    def test_predictable(self):
        for pw in ["123456", "abcdef", "aaaaaa", "qwerty", "111111", "abc12345"]:
            self.assertTrue(detect_patterns(pw), pw)
    def test_long_passphrase(self):
        self.assertEqual(detect_patterns("river lamp 1234 orbit maple cloud"), [])
