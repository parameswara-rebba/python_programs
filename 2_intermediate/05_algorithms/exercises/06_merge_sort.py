"""Exercise: Merge sort

Read lessons/06_merge_sort.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/05_algorithms/exercises/06_merge_sort.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/06_merge_sort.py.
"""

def merge(left, right):
    """Merge two sorted lists into one sorted list."""
    pass  # write your code here


def merge_sort(items):
    """Return a new sorted list using merge sort (use merge())."""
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
    check("merge", lambda: merge([1, 4, 9], [2, 3, 10]), [1, 2, 3, 4, 9, 10])
    check("merge empty", lambda: merge([], [5]), [5])
    check("merge_sort", lambda: merge_sort([38, 27, 43, 3, 9, 82, 10]), [3, 9, 10, 27, 38, 43, 82])
