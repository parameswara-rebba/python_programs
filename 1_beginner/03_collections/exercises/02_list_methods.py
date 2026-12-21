"""Exercise: List methods

Read lessons/02_list_methods.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/03_collections/exercises/02_list_methods.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/02_list_methods.py.
"""

def add_and_sort(items, new_item):
    """Append new_item, sort the list in place and return it."""
    pass  # write your code here


def remove_all(items, value):
    """Return a new list without any copies of value."""
    pass  # write your code here


def top_three(scores):
    """Return the three highest scores, highest first. Do not change the original list."""
    pass  # write your code here


def longest_first(words):
    """Return the words sorted by length, longest first."""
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
    check("add_and_sort", lambda: add_and_sort([5, 1, 3], 2), [1, 2, 3, 5])
    check("remove_all", lambda: remove_all([1, 2, 1, 3, 1], 1), [2, 3])
    check("top_three", lambda: top_three([40, 95, 70, 88, 12]), [95, 88, 70])
    check("longest_first", lambda: longest_first(["a", "abc", "ab"]), ["abc", "ab", "a"])
