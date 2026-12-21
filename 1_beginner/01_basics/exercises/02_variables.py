"""Exercise: Variables

Read lessons/02_variables.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/01_basics/exercises/02_variables.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/02_variables.py.
"""

def swap(a, b):
    """Return the two values swapped, as a tuple (b, a)."""
    pass  # write your code here


def total_cost(price, quantity):
    """Store price * quantity in a variable called total, then return it."""
    pass  # write your code here


def add_ten_three_times(start):
    """Start from start, use += 10 three times, return the result."""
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
    check("swap", lambda: swap(1, 2), (2, 1))
    check("total_cost", lambda: total_cost(25, 4), 100)
    check("add_ten_three_times", lambda: add_ten_three_times(5), 35)
