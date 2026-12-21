"""Solution: Binary search

Try exercises/03_binary_search.py yourself before reading this.
"""

def binary_search(items, target):
    """Return the index of target in the sorted list items, or -1. Use low/high/mid."""
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def binary_search_recursive(items, target, low=0, high=None):
    """Same as binary_search, but recursive."""
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return binary_search_recursive(items, target, mid + 1, high)
    return binary_search_recursive(items, target, low, mid - 1)


def integer_sqrt(n):
    """Return the largest whole number r with r * r <= n, using binary search on 0..n."""
    low, high = 0, n
    while low < high:
        mid = (low + high + 1) // 2
        if mid * mid <= n:
            low = mid
        else:
            high = mid - 1
    return low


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
    data = [1, 3, 5, 7, 9, 11, 13]
    check("binary_search", lambda: binary_search(data, 11), 5)
    check("binary_search missing", lambda: binary_search(data, 4), -1)
    check("binary_search_recursive", lambda: binary_search_recursive(data, 1), 0)
    check("integer_sqrt 50", lambda: integer_sqrt(50), 7)
    check("integer_sqrt 49", lambda: integer_sqrt(49), 7)
