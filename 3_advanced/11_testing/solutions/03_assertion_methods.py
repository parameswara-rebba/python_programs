"""Solution: Assertion methods

Try exercises/03_assertion_methods.py yourself before reading this.
"""

import unittest


def stats(numbers):
    """Return a dict with the min, max and mean of numbers."""
    return {"min": min(numbers), "max": max(numbers), "mean": sum(numbers) / len(numbers)}


class StatsTests(unittest.TestCase):
    """Write tests using: assertEqual (min, max), assertAlmostEqual (mean of [0.1, 0.2]),
    assertIn (the key 'mean' is in the result) and a subTest loop over a few lists."""
    def test_min_and_max(self):
        result = stats([4, 1, 9])
        self.assertEqual(result["min"], 1)
        self.assertEqual(result["max"], 9)

    def test_mean_float(self):
        self.assertAlmostEqual(stats([0.1, 0.2])["mean"], 0.15)

    def test_keys(self):
        self.assertIn("mean", stats([1]))

    def test_single_item(self):
        for numbers in ([5], [2, 2], [-1, 1]):
            with self.subTest(numbers=numbers):
                result = stats(numbers)
                self.assertLessEqual(result["min"], result["mean"])
                self.assertLessEqual(result["mean"], result["max"])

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


def buggy_stats(numbers):
    return {"min": max(numbers), "max": min(numbers), "mean": sum(numbers) / len(numbers)}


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
    check("you wrote at least 3 tests", lambda: run_tests(StatsTests)[0] >= 3, True)
    check("they pass on the real function", lambda: run_tests(StatsTests)[1], 0)
    check("they catch swapped min/max", lambda: run_tests(StatsTests, {"stats": buggy_stats})[1] > 0, True)
