"""Exercise: Binary search

Read lessons/03_binary_search.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/05_algorithms/exercises/03_binary_search.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/03_binary_search.py.
"""

def binary_search(items, target):
    """Return the index of target in the sorted list items, or -1. Use low/high/mid."""
    pass  # write your code here


def binary_search_recursive(items, target, low=0, high=None):
    """Same as binary_search, but recursive."""
    pass  # write your code here


def integer_sqrt(n):
    """Return the largest whole number r with r * r <= n, using binary search on 0..n."""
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
    data = [1, 3, 5, 7, 9, 11, 13]
    check("binary_search", lambda: binary_search(data, 11), 5)
    check("binary_search missing", lambda: binary_search(data, 4), -1)
    check("binary_search_recursive", lambda: binary_search_recursive(data, 1), 0)
    check("integer_sqrt 50", lambda: integer_sqrt(50), 7)
    check("integer_sqrt 49", lambda: integer_sqrt(49), 7)
