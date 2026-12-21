"""Review exercise: exceptions and modules.

Replace each `pass` with your own code, then run:
    python 2_intermediate/08_errors_and_modules/exercises/review_errors_and_modules.py
"""

import math  # a module from the standard library; you may need it below


def safe_divide(a, b):
    """Return a / b, or None when b is 0. Use try/except ZeroDivisionError."""
    pass


def parse_int(text, default=0):
    """Return int(text), or default when text is not a whole number. Catch ValueError."""
    pass


def validate_age(age):
    """Return age if 0 <= age <= 150, otherwise raise ValueError('invalid age')."""
    pass


def circle_area(radius):
    """Return the area of a circle rounded to 2 decimals. Use math.pi."""
    pass


def check(name, got, expected):
    """Print PASS or FAIL for one result. You do not need to change this."""
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}  {name}: got {got!r}, expected {expected!r}")



def check_raises(name, func, *args):
    """PASS if func(*args) raises ValueError."""
    try:
        func(*args)
    except ValueError:
        print(f"PASS  {name}: raised ValueError")
    else:
        print(f"FAIL  {name}: expected a ValueError")


if __name__ == "__main__":
    check("safe_divide", safe_divide(10, 4), 2.5)
    check("safe_divide by zero", safe_divide(1, 0), None)
    check("parse_int good", parse_int("42"), 42)
    check("parse_int bad", parse_int("abc", -1), -1)
    check("validate_age ok", validate_age(30), 30)
    check_raises("validate_age negative", validate_age, -5)
    check("circle_area", circle_area(2), 12.57)
