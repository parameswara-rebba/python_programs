"""Exercise: Copying and slicing lists

Read lessons/03_copying_and_slicing_lists.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/03_collections/exercises/03_copying_and_slicing_lists.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/03_copying_and_slicing_lists.py.
"""

def without_first_and_last(items):
    """Return a new list without the first and last items."""
    pass  # write your code here


def safe_append(items, value):
    """Return a NEW list with value added at the end. The original list must not change."""
    pass  # write your code here


def rotate_left(items, n):
    """Move the first n items to the end: ([1,2,3,4,5], 2) -> [3,4,5,1,2]."""
    pass  # write your code here


def every_other(items):
    """Return items at positions 0, 2, 4, ..."""
    pass  # write your code here


def check_safe_append():
    original = [1, 2]
    result = safe_append(original, 3)
    return original, result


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
    check("without_first_and_last", lambda: without_first_and_last([1, 2, 3, 4]), [2, 3])
    check("safe_append keeps original", check_safe_append, ([1, 2], [1, 2, 3]))
    check("rotate_left", lambda: rotate_left([1, 2, 3, 4, 5], 2), [3, 4, 5, 1, 2])
    check("every_other", lambda: every_other(["a", "b", "c", "d", "e"]), ["a", "c", "e"])
