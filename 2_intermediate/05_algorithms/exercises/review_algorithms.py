"""Review exercise: searching, sorting and recursion.

Do not use the built-in sorted(), list.sort() or list.index() here: write the loops yourself.
Replace each `pass` with your own code, then run:
    python 2_intermediate/05_algorithms/exercises/review_algorithms.py
"""


def linear_search(items, target):
    """Return the index of target in items, or -1 if it is not there."""
    pass


def is_sorted(items):
    """Return True if every item is <= the next one."""
    pass


def bubble_sort(items):
    """Return a new sorted list using bubble sort. Do not change items."""
    pass


def binary_search(sorted_items, target):
    """Return the index of target in a sorted list, or -1. Halve the range each step."""
    pass


def reverse_recursive(items):
    """Return the list reversed, using recursion."""
    pass


def check(name, got, expected):
    """Print PASS or FAIL for one result. You do not need to change this."""
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}  {name}: got {got!r}, expected {expected!r}")


if __name__ == "__main__":
    check("linear_search found", linear_search([5, 3, 8], 8), 2)
    check("linear_search missing", linear_search([5, 3, 8], 4), -1)
    check("is_sorted yes", is_sorted([1, 2, 2, 5]), True)
    check("is_sorted no", is_sorted([3, 1]), False)
    check("bubble_sort", bubble_sort([5, 2, 9, 1, 5]), [1, 2, 5, 5, 9])
    check("binary_search", binary_search([1, 3, 5, 7, 9, 11], 9), 4)
    check("binary_search missing", binary_search([1, 3, 5], 4), -1)
    check("reverse_recursive", reverse_recursive([1, 2, 3]), [3, 2, 1])
