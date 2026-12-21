"""Solution: Comprehensions

Try exercises/08_comprehensions.py yourself before reading this.
"""

def squares_of_odds(numbers):
    """Return the squares of the odd numbers, using a list comprehension."""
    return [n * n for n in numbers if n % 2 == 1]


def lengths(words):
    """Return a dict of word -> length, using a dict comprehension."""
    return {w: len(w) for w in words}


def initials(names):
    """Return the set of first letters (upper case), using a set comprehension."""
    return {name[0].upper() for name in names}


def flatten(grid):
    """[[1, 2], [3, 4]] -> [1, 2, 3, 4] with a comprehension that has two for parts."""
    return [item for row in grid for item in row]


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
