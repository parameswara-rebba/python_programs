"""Exercise: Linear search

Read lessons/02_linear_search.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/05_algorithms/exercises/02_linear_search.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/02_linear_search.py.
"""

def linear_search(items, target):
    """Return the index of target, or -1. Write the loop yourself (no .index or in)."""
    pass  # write your code here


def find_max(numbers):
    """Return the largest number by checking each one (no max())."""
    pass  # write your code here


def last_index(items, target):
    """Return the index of the LAST occurrence of target, or -1."""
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
    check("linear_search", lambda: linear_search([5, 3, 8, 1], 8), 2)
    check("linear_search missing", lambda: linear_search([5, 3], 9), -1)
    check("find_max", lambda: find_max([3, 17, 4, 9]), 17)
    check("last_index", lambda: last_index([1, 2, 1, 3], 1), 2)
