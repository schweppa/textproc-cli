import unittest

from textproc.decorators import count_calls, retry

class TestDecorators(unittest.TestCase):
    def test_count_calls(self):
        @count_calls
        def greet(name):
            return f"Привет, {name}!"

        greet("Мир")
        greet("Python")
        self.assertEqual(greet.call_count, 2)

    def test_retry_success_after_failures(self):
        attempts = {"n": 0}

        @retry(times=3)
        def flaky():
            attempts["n"] += 1
            if attempts["n"] < 3:
                raise ValueError("не готово")
            return "ok"

        self.assertEqual(flaky(), "ok")
        self.assertEqual(attempts["n"], 3)

    def test_retry_raises_after_all_attempts(self):
        @retry(times=3)
        def always_fail():
            raise ValueError("сбой")

        with self.assertRaises(ValueError):
            always_fail()