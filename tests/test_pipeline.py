import unittest

from textproc.pipeline import TextProcessor

class TestProcessor(unittest.TestCase):
    def test_process_applies_in_order(self):
        tp = TextProcessor([
            lambda s: s.strip(),
            lambda s: s.upper(),
        ])
        self.assertEqual(tp.process("  привет  "), "ПРИВЕТ")

    def test_len_and_iter(self):
        funcs = [lambda s: s, lambda s: s.upper()]
        tp = TextProcessor(funcs)
        self.assertEqual(len(tp), 2)
        self.assertEqual(list(tp), funcs)