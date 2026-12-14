import unittest

from textproc.factories import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
    create_pipeline,
)

class TestFactories(unittest.TestCase):
    def test_replacer(self):
        f = create_replacer("a", "b")
        self.assertEqual(f("aaa"), "bbb")

    def test_prefix_adder(self):
        f = create_prefix_adder("» ")
        self.assertEqual(f("a\nb"), "» a\n» b")

    def test_word_filter(self):
        f = create_word_filter(3)
        self.assertEqual(f("я иду домой"), "иду домой")

    def test_pipeline(self):
        p = create_pipeline([
            create_replacer("a", "b"),
            create_prefix_adder("» "),
        ])
        self.assertEqual(p("aa"), "» bb")

    def test_empty_input(self):
        self.assertEqual(create_word_filter(3)(""), "")