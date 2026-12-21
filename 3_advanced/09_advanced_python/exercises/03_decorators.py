"""Exercise: Decorators

Read lessons/03_decorators.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/09_advanced_python/exercises/03_decorators.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/03_decorators.py.
"""

import functools


def double_result(func):
    """A decorator that doubles whatever the wrapped function returns."""
    pass  # write your code here


def count_calls(func):
    """A decorator that counts calls in wrapper.calls (start at 0)."""
    pass  # write your code here


def only_positive(func):
    """A decorator that raises ValueError if any positional argument is negative."""
    pass  # write your code here


@double_result
def add(a, b):
    return a + b


@count_calls
def hello():
    return "hi"


@only_positive
def area(w, h):
    return w * h


def call_hello_three_times():
    hello(); hello(); hello()
    return hello.calls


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


def check_raises(name, func, error_type):
    """Run func() and print PASS if it raises error_type."""
    try:
        func()
    except error_type:
        print(f"PASS  {name}: raised {error_type.__name__}")
    except Exception as error:
        print(f"FAIL  {name}: raised {type(error).__name__} instead of {error_type.__name__}")
    else:
        print(f"FAIL  {name}: expected {error_type.__name__}, nothing was raised")


if __name__ == "__main__":
    check("double_result", lambda: add(2, 3), 10)
    check("count_calls", call_hello_three_times, 3)
    check("only_positive ok", lambda: area(2, 3), 6)
    check_raises("only_positive negative", lambda: area(-2, 3), ValueError)
    check("wraps keeps the name", lambda: add.__name__, "add")
