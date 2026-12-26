import unittest
from analyzer.password_checker import analyze

class CheckerTests(unittest.TestCase):
    def test_empty(self):
        with self.assertRaises(ValueError):
            analyze("")
    def test_weak(self):
        for pw in ["123456", "password", "admin123", "x7#Q"]:
            self.assertEqual(analyze(pw)["rating"], "Weak", pw)
    def test_strong(self):
        self.assertEqual(analyze("G7#kLp9!vQz2@xTm")["rating"], "Strong")
    def test_character_analysis(self):
        r = analyze("Hello@123")
        self.assertEqual(r["length"], 9)
        self.assertTrue(r["uppercase"] and r["lowercase"] and r["numbers"] and r["special"])
    def test_unicode_and_spaces(self):
        self.assertEqual(analyze("नमस्ते दुनिया")["length"], 13)
