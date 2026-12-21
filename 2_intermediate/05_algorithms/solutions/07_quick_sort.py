"""Solution: Quick sort

Try exercises/07_quick_sort.py yourself before reading this.
"""

def partition(items, pivot):
    """Return (smaller, equal, bigger): three lists of the items compared with pivot."""
    smaller = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    bigger = [x for x in items if x > pivot]
    return smaller, equal, bigger


def quick_sort(items):
    """Return a new sorted list using quick sort (use partition())."""
    if len(items) <= 1:
        return items[:]
    smaller, equal, bigger = partition(items, items[len(items) // 2])
    return quick_sort(smaller) + equal + quick_sort(bigger)


def kth_smallest(items, k):
    """Return the k-th smallest item (k=1 is the smallest) using partition, without sorting everything."""
    pivot = items[len(items) // 2]
    smaller, equal, bigger = partition(items, pivot)
    if k <= len(smaller):
        return kth_smallest(smaller, k)
    if k <= len(smaller) + len(equal):
        return pivot
    return kth_smallest(bigger, k - len(smaller) - len(equal))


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
    check("partition", lambda: partition([5, 1, 5, 9, 3], 5), ([1, 3], [5, 5], [9]))
    check("quick_sort", lambda: quick_sort([3, 6, 8, 10, 1, 2, 1]), [1, 1, 2, 3, 6, 8, 10])
    check("kth_smallest", lambda: kth_smallest([7, 10, 4, 3, 20, 15], 3), 7)
