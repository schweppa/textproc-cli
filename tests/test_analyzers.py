import unittest

from textproc.analyzers import TextAnalyzer

class TestAnalyzer(unittest.TestCase):
    def test_analyzer_updates_data_and_history(self):
        an = TextAnalyzer("текст")
        an(lambda s: s.upper())
        self.assertEqual(an.data, "ТЕКСТ")
        self.assertEqual(an.history(), ["<lambda>"])

    def test_len_and_str(self):
        an = TextAnalyzer("привет")
        self.assertEqual(len(an), 6)
        self.assertIn("TextAnalyzer", str(an))