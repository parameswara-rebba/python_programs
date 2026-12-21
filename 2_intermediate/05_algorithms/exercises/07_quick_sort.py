"""Exercise: Quick sort

Read lessons/07_quick_sort.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/05_algorithms/exercises/07_quick_sort.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/07_quick_sort.py.
"""

def partition(items, pivot):
    """Return (smaller, equal, bigger): three lists of the items compared with pivot."""
    pass  # write your code here


def quick_sort(items):
    """Return a new sorted list using quick sort (use partition())."""
    pass  # write your code here


def kth_smallest(items, k):
    """Return the k-th smallest item (k=1 is the smallest) using partition, without sorting everything."""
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
    check("partition", lambda: partition([5, 1, 5, 9, 3], 5), ([1, 3], [5, 5], [9]))
    check("quick_sort", lambda: quick_sort([3, 6, 8, 10, 1, 2, 1]), [1, 1, 2, 3, 6, 8, 10])
    check("kth_smallest", lambda: kth_smallest([7, 10, 4, 3, 20, 15], 3), 7)
