"""Solution: Unittest basics

Try exercises/02_unittest_basics.py yourself before reading this.
"""

import unittest


def initials(name):
    return "".join(part[0].upper() for part in name.split())


class InitialsTests(unittest.TestCase):
    """Write at least three test methods for initials(): a two-word name, a lower-case name and a
    single name. Use self.assertEqual."""
    def test_two_words(self):
        self.assertEqual(initials("Ada Lovelace"), "AL")

    def test_lower_case(self):
        self.assertEqual(initials("grace hopper"), "GH")

    def test_single_name(self):
        self.assertEqual(initials("Plato"), "P")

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


def count_tests():
    return run_tests(InitialsTests)[0] >= 3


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
    check("you wrote at least 3 tests", count_tests, True)
    check("they pass on the real function", lambda: run_tests(InitialsTests)[1], 0)
    check("they catch a bug (no upper())", lambda: run_tests(InitialsTests, {"initials": lambda n: "".join(p[0] for p in n.split())})[1] > 0, True)
