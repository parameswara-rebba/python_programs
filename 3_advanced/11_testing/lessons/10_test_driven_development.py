# Lesson: Test driven development
# Run it from the repo root:  python 3_advanced/11_testing/lessons/10_test_driven_development.py

"""Test-driven development (TDD): write a failing test FIRST, then the simplest code that passes,
then tidy up. Repeat in small steps: red -> green -> refactor.

Below is the finished result of a TDD session building a password checker, one rule at a time.
Each test was written before the code that makes it pass.
"""

import unittest


def password_problems(pw):
    problems = []
    if len(pw) < 8:                                 # step 1: test_too_short came first
        problems.append("too short")
    if not any(c.isdigit() for c in pw):            # step 2: test_needs_digit
        problems.append("needs a digit")
    if pw.lower() == pw:                            # step 3: test_needs_upper
        problems.append("needs an upper-case letter")
    return problems


class PasswordTests(unittest.TestCase):
    def test_too_short(self):                       # step 1
        self.assertIn("too short", password_problems("Ab1"))

    def test_needs_digit(self):                     # step 2
        self.assertIn("needs a digit", password_problems("Abcdefgh"))

    def test_needs_upper(self):                     # step 3
        self.assertIn("needs an upper-case letter", password_problems("abcdefg1"))

    def test_good_password(self):                   # finally: all rules together
        self.assertEqual(password_problems("Secret123"), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
