"""Review exercise: write your own tests with unittest.

The function below already works. Your job is to finish the TestCase:
one test is written for you as an example; write the ones marked TODO.
Then run:
    python 3_advanced/11_testing/exercises/review_testing.py
"""

import unittest


def grade(score):
    """Return a letter grade for a score from 0 to 100."""
    if not 0 <= score <= 100:
        raise ValueError("score must be between 0 and 100")
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 50:
        return "C"
    return "F"


class GradeTests(unittest.TestCase):
    def test_top_score_is_a(self):
        self.assertEqual(grade(95), "A")

    # TODO: test that 75 gives "B" (a boundary value)
    # TODO: test that 49 gives "F"
    # TODO: test that 101 raises ValueError (use: with self.assertRaises(ValueError): ...)


if __name__ == "__main__":
    unittest.main()
