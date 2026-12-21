"""Exercise: Sets

Read lessons/05_sets.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/03_collections/exercises/05_sets.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/05_sets.py.
"""

def count_unique(items):
    """Return how many different items there are."""
    pass  # write your code here


def common_items(a, b):
    """Return a sorted list of items in both lists."""
    pass  # write your code here


def only_in_first(a, b):
    """Return a sorted list of items in a but not in b."""
    pass  # write your code here


def has_duplicates(items):
    """Return True if any item appears more than once."""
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
    check("count_unique", lambda: count_unique([1, 2, 2, 3, 3, 3]), 3)
    check("common_items", lambda: common_items([1, 2, 3, 4], [3, 4, 5]), [3, 4])
    check("only_in_first", lambda: only_in_first(["a", "b", "c"], ["b"]), ["a", "c"])
    check("has_duplicates yes", lambda: has_duplicates([1, 2, 1]), True)
    check("has_duplicates no", lambda: has_duplicates([1, 2, 3]), False)
