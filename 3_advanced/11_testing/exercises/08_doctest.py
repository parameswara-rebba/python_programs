"""Exercise: Doctest

Read lessons/08_doctest.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/11_testing/exercises/08_doctest.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/08_doctest.py.
"""

import doctest


def is_palindrome(word):
    """Return True if word reads the same backwards, ignoring case.

    Add at least three doctest examples below this line (a palindrome, a non-palindrome and a mixed-case one):
    (write your examples here)
    """
    return word.lower() == word.lower()[::-1]


def doctest_results():
    """Return (examples tried >= 3, examples failed)."""
    finder = doctest.DocTestFinder()
    runner = doctest.DocTestRunner(verbose=False)
    for test in finder.find(is_palindrome, "is_palindrome", globs={"is_palindrome": is_palindrome}):
        runner.run(test, out=lambda s: None)
    return runner.tries >= 3, runner.failures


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
    check("doctests written and passing", doctest_results, (True, 0))
