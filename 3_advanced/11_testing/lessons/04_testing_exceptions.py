# Lesson: Testing exceptions
# Run it from the repo root:  python 3_advanced/11_testing/lessons/04_testing_exceptions.py

"""Check that your code raises the right error for bad input, with assertRaises."""

import unittest


def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise ValueError("insufficient funds")
    return balance - amount


class WithdrawTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(withdraw(100, 30), 70)

    def test_negative_amount(self):
        with self.assertRaises(ValueError):
            withdraw(100, -5)

    def test_message(self):
        with self.assertRaises(ValueError) as context:
            withdraw(10, 50)
        self.assertIn("insufficient", str(context.exception))

    def test_message_regex(self):
        with self.assertRaisesRegex(ValueError, "positive"):
            withdraw(10, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
