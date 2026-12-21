"""Checks that every solution file in the course prints only PASS lines.

Run from the repository root with:

    python -m unittest discover tests
"""

import contextlib
import io
import runpy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS = sorted(ROOT.glob("*/*/solutions/*.py"))


class SolutionTests(unittest.TestCase):
    def test_every_solution_passes(self):
        self.assertGreater(len(SOLUTIONS), 100)
        for path in SOLUTIONS:
            with self.subTest(solution=path.relative_to(ROOT).as_posix()):
                output = io.StringIO()
                old_path = list(sys.path)
                try:
                    with contextlib.redirect_stdout(output):
                        runpy.run_path(str(path), run_name="__main__")
                finally:
                    sys.path[:] = old_path
                text = output.getvalue()
                self.assertIn("PASS", text)
                self.assertNotIn("FAIL", text, text)


if __name__ == "__main__":
    unittest.main()
