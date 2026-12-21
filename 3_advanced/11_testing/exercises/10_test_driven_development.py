"""Exercise: Test driven development

Read lessons/10_test_driven_development.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/11_testing/exercises/10_test_driven_development.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/10_test_driven_development.py.
"""

import unittest


# The tests below are already written. Practise TDD: write leap_year so they pass one by one.
#   1. Years divisible by 4 are leap years.
#   2. ...except years divisible by 100,
#   3. ...unless they are also divisible by 400.
def leap_year(year):
    pass  # write your code here


class LeapYearTests(unittest.TestCase):
    def test_divisible_by_4(self):
        self.assertTrue(leap_year(2024))

    def test_not_divisible_by_4(self):
        self.assertFalse(leap_year(2023))

    def test_century(self):
        self.assertFalse(leap_year(1900))

    def test_400_years(self):
        self.assertTrue(leap_year(2000))


def problems():
    result = unittest.TestResult()
    unittest.defaultTestLoader.loadTestsFromTestCase(LeapYearTests).run(result)
    return len(result.failures) + len(result.errors)


# ---- checking helpers: you do not need to change anything below this line ----
def check(name, func, expected):
    """Run func() and print PASS if it returns expected, otherwise FAIL."""
    try:
        got = func()
    except Exception as error:  # a crash counts as a FAIL, with the reason
        print(f"FAIL  {name}: raised {type(error).__name__}: {error}")
        return
    try:
        status = "PASS" if got == expected else "FAIL"
        print(f"{status}  {name}: got {got!r}, expected {expected!r}")
    except Exception as error:
        print(f"FAIL  {name}: raised {type(error).__name__}: {error}")


if __name__ == "__main__":
    check("all 4 leap year tests pass", problems, 0)
