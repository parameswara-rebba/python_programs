"""Solution: Tuples and unpacking

Try exercises/04_tuples_and_unpacking.py yourself before reading this.
"""

def min_max(numbers):
    """Return (smallest, largest) as a tuple."""
    return min(numbers), max(numbers)


def swap_pair(pair):
    """(a, b) -> (b, a)."""
    a, b = pair
    return b, a


def distance_from_origin(point):
    """point is (x, y). Return the distance from (0, 0), rounded to 2 decimals."""
    x, y = point
    return round((x ** 2 + y ** 2) ** 0.5, 2)


def head_and_tail(items):
    """Return (first item, list of the rest) using star unpacking."""
    first, *rest = items
    return first, rest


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
