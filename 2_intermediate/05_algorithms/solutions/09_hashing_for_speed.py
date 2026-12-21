"""Solution: Hashing for speed

Try exercises/09_hashing_for_speed.py yourself before reading this.
"""

def two_sum(numbers, target):
    """Return (i, j) positions of two numbers adding up to target, with i < j, or None. Use a dict."""
    seen = {}
    for i, n in enumerate(numbers):
        if target - n in seen:
            return seen[target - n], i
        seen[n] = i
    return None


def first_unique_char(text):
    """Return the first character that appears only once, or None."""
    counts = {}
    for ch in text:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in text:
        if counts[ch] == 1:
            return ch
    return None


def intersection_count(a, b):
    """Return how many different values appear in both lists. Use sets."""
    return len(set(a) & set(b))


def longest_consecutive_run(numbers):
    """Return the length of the longest run of consecutive integers, e.g. [100, 4, 200, 1, 3, 2] -> 4."""
    values = set(numbers)
    best = 0
    for n in values:
        if n - 1 not in values:
            length = 1
            while n + length in values:
                length += 1
            best = max(best, length)
    return best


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
    check("two_sum", lambda: two_sum([2, 7, 11, 15], 9), (0, 1))
    check("first_unique_char", lambda: first_unique_char("swiss"), "w")
    check("intersection_count", lambda: intersection_count([1, 2, 2, 3], [2, 3, 4]), 2)
    check("longest_consecutive_run", lambda: longest_consecutive_run([100, 4, 200, 1, 3, 2]), 4)
