"""Review exercise: functions (default arguments, *args, functions as values, recursion).

Replace each `pass` with your own code, then run:
    python 2_intermediate/04_functions/exercises/review_functions.py
"""


def greet(name, greeting="Hello"):
    """Return '<greeting>, <name>!'. greet('Sam') -> 'Hello, Sam!'."""
    pass


def total(*numbers):
    """Return the sum of any number of arguments: total(1, 2, 3) -> 6."""
    pass


def apply_twice(func, value):
    """Call func on value, then call func again on the result."""
    pass


def make_multiplier(n):
    """Return a new function that multiplies its argument by n."""
    pass


def power(base, exponent):
    """Return base ** exponent using recursion (no ** and no loops)."""
    pass


def check(name, got, expected):
    """Print PASS or FAIL for one result. You do not need to change this."""
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}  {name}: got {got!r}, expected {expected!r}")


if __name__ == "__main__":
    check("greet default", greet("Sam"), "Hello, Sam!")
    check("greet custom", greet("Sam", "Hi"), "Hi, Sam!")
    check("total", total(1, 2, 3, 4), 10)
    check("total empty", total(), 0)
    check("apply_twice", apply_twice(lambda x: x + 3, 1), 7)
    triple = make_multiplier(3)
    check("make_multiplier", triple(5) if callable(triple) else triple, 15)
    check("power", power(2, 10), 1024)
