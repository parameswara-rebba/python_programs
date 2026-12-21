# Lesson: Assertion methods
# Run it from the repo root:  python 3_advanced/11_testing/lessons/03_assertion_methods.py

"""TestCase has an assert method for every kind of check. Each gives a clear message when it fails."""

import unittest


class AssertionExamples(unittest.TestCase):
    def test_equality(self):
        self.assertEqual(2 + 2, 4)
        self.assertNotEqual("a", "b")

    def test_truth(self):
        self.assertTrue("python".startswith("py"))
        self.assertFalse([])
        self.assertIsNone(None)
        self.assertIsNotNone(0)

    def test_membership_and_types(self):
        self.assertIn("b", ["a", "b"])
        self.assertNotIn(5, {1, 2})
        self.assertIsInstance(3.0, float)

    def test_numbers(self):
        self.assertAlmostEqual(0.1 + 0.2, 0.3)          # for floats, never assertEqual
        self.assertGreater(10, 3)
        self.assertLessEqual(3, 3)

    def test_collections(self):
        self.assertCountEqual([3, 1, 2], [1, 2, 3])     # same items, any order
        self.assertDictEqual({"a": 1}, {"a": 1})

    def test_with_subtests(self):
        for n in [2, 4, 6]:
            with self.subTest(n=n):                     # each value reported separately
                self.assertEqual(n % 2, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
