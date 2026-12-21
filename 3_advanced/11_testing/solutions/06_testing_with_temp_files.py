"""Solution: Testing with temp files

Try exercises/06_testing_with_temp_files.py yourself before reading this.
"""

import tempfile
import unittest
from pathlib import Path


def count_lines(path):
    with open(path, encoding="utf-8") as f:
        return sum(1 for _ in f)


class CountLinesTests(unittest.TestCase):
    """Use a TemporaryDirectory in setUp/tearDown. Write tests for a 3-line file and an empty file."""
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.folder = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def test_three_lines(self):
        path = self.folder / "three.txt"
        path.write_text("a\nb\nc\n", encoding="utf-8")
        self.assertEqual(count_lines(path), 3)

    def test_empty_file(self):
        path = self.folder / "empty.txt"
        path.write_text("", encoding="utf-8")
        self.assertEqual(count_lines(path), 0)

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


def off_by_one(path):
    with open(path, encoding="utf-8") as f:
        return sum(1 for _ in f) + 1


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
    check("you wrote at least 2 tests", lambda: run_tests(CountLinesTests)[0] >= 2, True)
    check("they pass on the real function", lambda: run_tests(CountLinesTests)[1], 0)
    check("they catch an off-by-one bug", lambda: run_tests(CountLinesTests, {"count_lines": off_by_one})[1] > 0, True)
