"""Exercise: Importing modules

Read lessons/06_importing_modules.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/08_errors_and_modules/exercises/06_importing_modules.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/06_importing_modules.py.
"""

import math
from statistics import mean, median


def circle_area(radius):
    """Return the area rounded to 2 decimals using math.pi."""
    pass  # write your code here


def hypotenuse(a, b):
    """Return the hypotenuse using math.hypot (or math.sqrt)."""
    pass  # write your code here


def summary(numbers):
    """Return (mean, median) of numbers using the statistics module imported above."""
    pass  # write your code here


def round_up(x):
    """Return x rounded UP to the next whole number. Hint: math.ceil."""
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
    check("circle_area", lambda: circle_area(3), 28.27)
    check("hypotenuse", lambda: hypotenuse(5, 12), 13.0)
    check("summary", lambda: summary([1, 2, 3, 10]), (4, 2.5))
    check("round_up", lambda: round_up(4.1), 5)
