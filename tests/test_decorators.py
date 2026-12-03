import unittest
from src.musiclibrarycli.decorators import log_calls, count_calls, retry

class TestDecorators(unittest.TestCase):
    def test_log_calls(self):
        @log_calls
        def add(a, b):
            return a + b
        self.assertEqual(add(2, 3), 5)

    def test_count_calls(self):
        @count_calls
        def greet():
            return "Hello"
        greet()
        greet()
        greet()
        self.assertEqual(greet.call_count, 3)

    def test_retry(self):
        attempts = 0
        @retry(times=3)
        def unstable_function():
            nonlocal attempts
            attempts += 1
            if attempts < 3:
                raise ValueError("Temporary error")
            return "Success"
        result = unstable_function()
        self.assertEqual(result, "Success")
        self.assertEqual(attempts, 3)
