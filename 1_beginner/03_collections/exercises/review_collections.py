"""Review exercise: lists, tuples, dictionaries and sets.

Replace each `pass` with your own code, then run:
    python 1_beginner/03_collections/exercises/review_collections.py
"""


def unique(items):
    """Return the items without duplicates, keeping the first-seen order."""
    pass


def count_items(items):
    """Return a dict of item -> how many times it appears."""
    pass


def second_largest(numbers):
    """Return the second largest distinct number in the list."""
    pass


def merge_dicts(a, b):
    """Return a new dict with the keys of both; b wins when a key is in both."""
    pass


def flatten(list_of_lists):
    """Turn [[1, 2], [3], []] into [1, 2, 3]."""
    pass


def check(name, got, expected):
    """Print PASS or FAIL for one result. You do not need to change this."""
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}  {name}: got {got!r}, expected {expected!r}")


if __name__ == "__main__":
    check("unique", unique([3, 1, 3, 2, 1]), [3, 1, 2])
    check("count_items", count_items(["a", "b", "a"]), {"a": 2, "b": 1})
    check("second_largest", second_largest([4, 9, 9, 7, 1]), 7)
    check("merge_dicts", merge_dicts({"x": 1, "y": 2}, {"y": 5, "z": 3}), {"x": 1, "y": 5, "z": 3})
    check("flatten", flatten([[1, 2], [3], []]), [1, 2, 3])
