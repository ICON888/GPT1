"""Unit tests for src.app."""

import unittest

from src.app import add, divide, greet, multiply, subtract


class AppTests(unittest.TestCase):
    """Simple tests for core functions."""

    def test_greet_returns_expected_message(self) -> None:
        self.assertEqual(greet("Alice"), "Hello, Alice!")

    def test_add_returns_sum(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_subtract_returns_difference(self) -> None:
        self.assertEqual(subtract(7, 2), 5)

    def test_multiply_returns_product(self) -> None:
        self.assertEqual(multiply(4, 3), 12)

    def test_divide_returns_quotient(self) -> None:
        self.assertEqual(divide(8, 2), 4)

    def test_divide_by_zero_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            divide(5, 0)


if __name__ == "__main__":
    unittest.main()
