"""Exercise: Iterators

Read lessons/01_iterators.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/09_advanced_python/exercises/01_iterators.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/01_iterators.py.
"""

import itertools


def first_two(iterable):
    """Return the first two items as a tuple, using iter() and next() (no indexing)."""
    pass  # write your code here


class EvenNumbers:
    """An iterator over the even numbers from 0 up to (and including) limit."""

    def __init__(self, limit):
        self.limit = limit
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        pass  # write your code here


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
    check("first_two list", lambda: first_two([5, 6, 7]), (5, 6))
    check("first_two string", lambda: first_two("hey"), ("h", "e"))
    # islice stops after 20 items, so an unfinished __next__ cannot loop forever
    check("EvenNumbers", lambda: list(itertools.islice(EvenNumbers(8), 20)), [0, 2, 4, 6, 8])
