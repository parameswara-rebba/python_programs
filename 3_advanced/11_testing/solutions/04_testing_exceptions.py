"""Solution: Testing exceptions

Try exercises/04_testing_exceptions.py yourself before reading this.
"""

import unittest


def parse_age(text):
    """Turn text into an age. Raises ValueError for non-numbers and for ages outside 0-150."""
    age = int(text)
    if not 0 <= age <= 150:
        raise ValueError("age out of range")
    return age


class ParseAgeTests(unittest.TestCase):
    """Write tests that: '42' gives 42; 'abc' raises ValueError; '-1' raises ValueError whose message
    contains 'range'; '151' raises ValueError."""
    def test_valid(self):
        self.assertEqual(parse_age("42"), 42)

    def test_not_a_number(self):
        with self.assertRaises(ValueError):
            parse_age("abc")

    def test_negative(self):
        with self.assertRaisesRegex(ValueError, "range"):
            parse_age("-1")

    def test_too_old(self):
        with self.assertRaises(ValueError):
            parse_age("151")

def run_tests(case, replace=None):
    """Run a TestCase and return (tests run, problems). replace={"name": func} swaps a function first."""
    import unittest
    saved = {}
    for name, func in (replace or {}).items():
        saved[name] = globals()[name]
        globals()[name] = func
    try:
        result = unittest.TestResult()
        unittest.defaultTestLoader.loadTestsFromTestCase(case).run(result)
        return result.testsRun, len(result.failures) + len(result.errors)
    finally:
        globals().update(saved)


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
    check("you wrote at least 3 tests", lambda: run_tests(ParseAgeTests)[0] >= 3, True)
    check("they pass on the real function", lambda: run_tests(ParseAgeTests)[1], 0)
    check("they catch a missing range check", lambda: run_tests(ParseAgeTests, {"parse_age": int})[1] > 0, True)
