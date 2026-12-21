# Lesson: Unittest basics
# Run it from the repo root:  python 3_advanced/11_testing/lessons/02_unittest_basics.py

"""unittest is Python's built-in test framework. Tests are methods starting with test_ inside a TestCase class.

Run this file and read the report: one dot per passing test, F for a failure, E for an error.
"""

import unittest


def word_count(text):
    return len(text.split())


class WordCountTests(unittest.TestCase):
    def test_simple_sentence(self):
        self.assertEqual(word_count("one two three"), 3)

    def test_empty_string(self):
        self.assertEqual(word_count(""), 0)

    def test_extra_spaces(self):
        self.assertEqual(word_count("  lots   of   space  "), 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)

# To run every test file in a folder from the repo root:
#     python -m unittest discover tests
