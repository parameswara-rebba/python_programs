"""Solution: Selection and insertion sort

Try exercises/05_selection_and_insertion_sort.py yourself before reading this.
"""

def selection_sort(items):
    """Return a new sorted list using selection sort."""
    items = items.copy()
    for i in range(len(items)):
        smallest = i
        for j in range(i + 1, len(items)):
            if items[j] < items[smallest]:
                smallest = j
        items[i], items[smallest] = items[smallest], items[i]
    return items


def insertion_sort(items):
    """Return a new sorted list using insertion sort."""
    items = items.copy()
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1
        while j >= 0 and items[j] > current:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = current
    return items


def insert_sorted(sorted_items, value):
    """Return a new list with value inserted into the already-sorted list at the right place."""
    result = sorted_items.copy()
    i = 0
    while i < len(result) and result[i] < value:
        i += 1
    result.insert(i, value)
    return result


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
