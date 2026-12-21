"""Exercise: While loops

Read lessons/08_while_loops.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/01_basics/exercises/08_while_loops.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/08_while_loops.py.
"""

def count_digits(n):
    """Return how many digits a positive whole number has, using a while loop and // 10."""
    pass  # write your code here


def sum_of_digits(n):
    """Return the sum of the digits of n, e.g. 1234 -> 10. Use % 10 and // 10."""
    pass  # write your code here


def years_to_double(money, rate):
    """Each year money grows by rate (0.1 = 10%). Return how many years until it has at least doubled."""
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
    check("count_digits 7", lambda: count_digits(7), 1)
    check("count_digits 12345", lambda: count_digits(12345), 5)
    check("sum_of_digits", lambda: sum_of_digits(1234), 10)
    check("years_to_double 10%", lambda: years_to_double(1000, 0.1), 8)
