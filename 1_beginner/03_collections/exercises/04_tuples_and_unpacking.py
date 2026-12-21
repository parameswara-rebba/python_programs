"""Exercise: Tuples and unpacking

Read lessons/04_tuples_and_unpacking.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/03_collections/exercises/04_tuples_and_unpacking.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/04_tuples_and_unpacking.py.
"""

def min_max(numbers):
    """Return (smallest, largest) as a tuple."""
    pass  # write your code here


def swap_pair(pair):
    """(a, b) -> (b, a)."""
    pass  # write your code here


def distance_from_origin(point):
    """point is (x, y). Return the distance from (0, 0), rounded to 2 decimals."""
    pass  # write your code here


def head_and_tail(items):
    """Return (first item, list of the rest) using star unpacking."""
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
    check("min_max", lambda: min_max([7, 2, 9]), (2, 9))
    check("swap_pair", lambda: swap_pair(("x", "y")), ("y", "x"))
    check("distance_from_origin", lambda: distance_from_origin((3, 4)), 5.0)
    check("head_and_tail", lambda: head_and_tail([1, 2, 3]), (1, [2, 3]))
