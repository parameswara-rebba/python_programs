"""Exercise: Lists

Read lessons/01_lists.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/03_collections/exercises/01_lists.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/01_lists.py.
"""

def first_and_last(items):
    """Return a new list with only the first and last items."""
    pass  # write your code here


def average(numbers):
    """Return the average of a non-empty list of numbers."""
    pass  # write your code here


def replace_first(items, new_value):
    """Change the first item of the list to new_value (in place) and return the list."""
    pass  # write your code here


def count_greater_than(numbers, limit):
    """Return how many numbers are greater than limit."""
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
    check("first_and_last", lambda: first_and_last([3, 5, 7, 9]), [3, 9])
    check("average", lambda: average([2, 4, 6]), 4)
    check("replace_first", lambda: replace_first(["a", "b"], "z"), ["z", "b"])
    check("count_greater_than", lambda: count_greater_than([1, 8, 3, 10], 5), 2)
