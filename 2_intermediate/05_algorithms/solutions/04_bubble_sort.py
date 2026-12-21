"""Solution: Bubble sort

Try exercises/04_bubble_sort.py yourself before reading this.
"""

def bubble_sort(items):
    """Return a new list sorted ascending with bubble sort (no sorted() or .sort())."""
    items = items.copy()
    for end in range(len(items) - 1, 0, -1):
        for i in range(end):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
    return items


def bubble_sort_descending(items):
    """Same as bubble_sort but largest first."""
    items = items.copy()
    for end in range(len(items) - 1, 0, -1):
        for i in range(end):
            if items[i] < items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
    return items


def count_swaps(items):
    """Return how many swaps bubble sort makes to sort items."""
    items = items.copy()
    swaps = 0
    for end in range(len(items) - 1, 0, -1):
        for i in range(end):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swaps += 1
    return swaps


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
    check("bubble_sort", lambda: bubble_sort([5, 1, 4, 2, 8]), [1, 2, 4, 5, 8])
    check("bubble_sort_descending", lambda: bubble_sort_descending([3, 1, 2]), [3, 2, 1])
    check("count_swaps", lambda: count_swaps([3, 2, 1]), 3)
    check("count_swaps sorted", lambda: count_swaps([1, 2, 3]), 0)
