"""Solution: Two pointers

Try exercises/08_two_pointers.py yourself before reading this.
"""

def reverse_in_place(items):
    """Reverse the list in place by swapping from both ends. Return the list."""
    left, right = 0, len(items) - 1
    while left < right:
        items[left], items[right] = items[right], items[left]
        left += 1
        right -= 1
    return items


def pair_with_sum(sorted_numbers, target):
    """Return a tuple of two numbers from the sorted list that add up to target, or None."""
    left, right = 0, len(sorted_numbers) - 1
    while left < right:
        total = sorted_numbers[left] + sorted_numbers[right]
        if total == target:
            return sorted_numbers[left], sorted_numbers[right]
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def merge_sorted(a, b):
    """Merge two sorted lists into one sorted list with one pointer in each list."""
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    return result + a[i:] + b[j:]


def remove_duplicates_sorted(items):
    """Return a list of the sorted items without repeats, e.g. [1,1,2,3,3] -> [1,2,3]."""
    result = []
    for item in items:
        if not result or result[-1] != item:
            result.append(item)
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
    check("reverse_in_place", lambda: reverse_in_place([1, 2, 3, 4]), [4, 3, 2, 1])
    check("pair_with_sum", lambda: pair_with_sum([1, 2, 4, 7, 11, 15], 15), (4, 11))
    check("pair_with_sum none", lambda: pair_with_sum([1, 2, 3], 10), None)
    check("merge_sorted", lambda: merge_sorted([1, 5, 9], [2, 3]), [1, 2, 3, 5, 9])
    check("remove_duplicates_sorted", lambda: remove_duplicates_sorted([1, 1, 2, 3, 3]), [1, 2, 3])
