"""Exercise: Scope

Read lessons/05_scope.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/04_functions/exercises/05_scope.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/05_scope.py.
"""

TOTAL = 0


def add_to_total(amount):
    """Add amount to the global TOTAL and return the new TOTAL. Hint: global."""
    pass  # write your code here


def add_pure(total, amount):
    """The better way: return total + amount without touching any global."""
    pass  # write your code here


def count_calls():
    """Return a list of the values an inner function returns when called 3 times.
    The inner function adds 1 to a variable of count_calls each time (use nonlocal)."""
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
    check("add_to_total", lambda: (add_to_total(5), add_to_total(10)), (5, 15))
    check("add_pure", lambda: add_pure(10, 5), 15)
    check("count_calls", count_calls, [1, 2, 3])
