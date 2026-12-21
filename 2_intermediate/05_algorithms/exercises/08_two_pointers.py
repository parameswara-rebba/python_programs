"""Exercise: Two pointers

Read lessons/08_two_pointers.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/05_algorithms/exercises/08_two_pointers.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/08_two_pointers.py.
"""

def reverse_in_place(items):
    """Reverse the list in place by swapping from both ends. Return the list."""
    pass  # write your code here


def pair_with_sum(sorted_numbers, target):
    """Return a tuple of two numbers from the sorted list that add up to target, or None."""
    pass  # write your code here


def merge_sorted(a, b):
    """Merge two sorted lists into one sorted list with one pointer in each list."""
    pass  # write your code here


def remove_duplicates_sorted(items):
    """Return a list of the sorted items without repeats, e.g. [1,1,2,3,3] -> [1,2,3]."""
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
    check("reverse_in_place", lambda: reverse_in_place([1, 2, 3, 4]), [4, 3, 2, 1])
    check("pair_with_sum", lambda: pair_with_sum([1, 2, 4, 7, 11, 15], 15), (4, 11))
    check("pair_with_sum none", lambda: pair_with_sum([1, 2, 3], 10), None)
    check("merge_sorted", lambda: merge_sorted([1, 5, 9], [2, 3]), [1, 2, 3, 5, 9])
    check("remove_duplicates_sorted", lambda: remove_duplicates_sorted([1, 1, 2, 3, 3]), [1, 2, 3])
