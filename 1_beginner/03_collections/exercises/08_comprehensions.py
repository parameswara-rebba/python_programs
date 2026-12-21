"""Exercise: Comprehensions

Read lessons/08_comprehensions.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/03_collections/exercises/08_comprehensions.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/08_comprehensions.py.
"""

def squares_of_odds(numbers):
    """Return the squares of the odd numbers, using a list comprehension."""
    pass  # write your code here


def lengths(words):
    """Return a dict of word -> length, using a dict comprehension."""
    pass  # write your code here


def initials(names):
    """Return the set of first letters (upper case), using a set comprehension."""
    pass  # write your code here


def flatten(grid):
    """[[1, 2], [3, 4]] -> [1, 2, 3, 4] with a comprehension that has two for parts."""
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
    check("squares_of_odds", lambda: squares_of_odds([1, 2, 3, 4, 5]), [1, 9, 25])
    check("lengths", lambda: lengths(["hi", "hello"]), {"hi": 2, "hello": 5})
    check("initials", lambda: initials(["ana", "Ben", "amy"]), {"A", "B"})
    check("flatten", lambda: flatten([[1, 2], [3, 4]]), [1, 2, 3, 4])
