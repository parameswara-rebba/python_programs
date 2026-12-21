"""Solution: Variables

Try exercises/02_variables.py yourself before reading this.
"""

def swap(a, b):
    """Return the two values swapped, as a tuple (b, a)."""
    a, b = b, a
    return a, b


def total_cost(price, quantity):
    """Store price * quantity in a variable called total, then return it."""
    total = price * quantity
    return total


def add_ten_three_times(start):
    """Start from start, use += 10 three times, return the result."""
    value = start
    value += 10
    value += 10
    value += 10
    return value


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
