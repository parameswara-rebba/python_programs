"""Solution: Functools and itertools

Try exercises/07_functools_and_itertools.py yourself before reading this.
"""

import functools
import itertools


def product_of(numbers):
    """Multiply all numbers together using functools.reduce."""
    return functools.reduce(lambda a, b: a * b, numbers, 1)


def all_pairs(items):
    """Return every pair (order does not matter) as a list of tuples, using itertools.combinations."""
    return list(itertools.combinations(items, 2))


def run_lengths(text):
    """'aaabbc' -> [('a', 3), ('b', 2), ('c', 1)] using itertools.groupby."""
    return [(key, len(list(group))) for key, group in itertools.groupby(text)]


def make_greeter(greeting):
    """Return functools.partial of the function greet below, with greeting fixed."""
    return functools.partial(greet, greeting)


def greet(greeting, name):
    return f"{greeting}, {name}!"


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
    check("product_of", lambda: product_of([2, 3, 4]), 24)
    check("all_pairs", lambda: all_pairs("abc"), [("a", "b"), ("a", "c"), ("b", "c")])
    check("run_lengths", lambda: run_lengths("aaabbc"), [("a", 3), ("b", 2), ("c", 1)])
    check("make_greeter", lambda: make_greeter("Hi")("Ada"), "Hi, Ada!")
