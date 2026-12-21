"""Exercise: Selection and insertion sort

Read lessons/05_selection_and_insertion_sort.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/05_algorithms/exercises/05_selection_and_insertion_sort.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/05_selection_and_insertion_sort.py.
"""

def selection_sort(items):
    """Return a new sorted list using selection sort."""
    pass  # write your code here


def insertion_sort(items):
    """Return a new sorted list using insertion sort."""
    pass  # write your code here


def insert_sorted(sorted_items, value):
    """Return a new list with value inserted into the already-sorted list at the right place."""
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
    check("selection_sort", lambda: selection_sort([29, 10, 14, 37, 13]), [10, 13, 14, 29, 37])
    check("insertion_sort", lambda: insertion_sort([4, 3, 2, 10, 12, 1]), [1, 2, 3, 4, 10, 12])
    check("insert_sorted", lambda: insert_sorted([1, 3, 5, 7], 4), [1, 3, 4, 5, 7])
