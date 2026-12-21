"""Exercise: Higher order functions

Read lessons/07_higher_order_functions.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/04_functions/exercises/07_higher_order_functions.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/07_higher_order_functions.py.
"""

def apply_to_all(func, items):
    """Return a list with func applied to every item. Use map()."""
    pass  # write your code here


def keep_if(test, items):
    """Return a list of the items for which test(item) is True. Use filter()."""
    pass  # write your code here


def all_positive(numbers):
    """Return True if every number is > 0. Use all()."""
    pass  # write your code here


def compose(f, g):
    """Return a new function that computes f(g(x))."""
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
    check("apply_to_all", lambda: apply_to_all(str.upper, ["a", "b"]), ["A", "B"])
    check("keep_if", lambda: keep_if(lambda n: n > 2, [1, 2, 3, 4]), [3, 4])
    check("all_positive yes", lambda: all_positive([1, 5, 9]), True)
    check("all_positive no", lambda: all_positive([1, -5, 9]), False)
    check("compose", lambda: compose(lambda x: x + 1, lambda x: x * 2)(5), 11)
