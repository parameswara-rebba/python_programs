"""Exercise: Hashing for speed

Read lessons/09_hashing_for_speed.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/05_algorithms/exercises/09_hashing_for_speed.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/09_hashing_for_speed.py.
"""

def two_sum(numbers, target):
    """Return (i, j) positions of two numbers adding up to target, with i < j, or None. Use a dict."""
    pass  # write your code here


def first_unique_char(text):
    """Return the first character that appears only once, or None."""
    pass  # write your code here


def intersection_count(a, b):
    """Return how many different values appear in both lists. Use sets."""
    pass  # write your code here


def longest_consecutive_run(numbers):
    """Return the length of the longest run of consecutive integers, e.g. [100, 4, 200, 1, 3, 2] -> 4."""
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
    check("two_sum", lambda: two_sum([2, 7, 11, 15], 9), (0, 1))
    check("first_unique_char", lambda: first_unique_char("swiss"), "w")
    check("intersection_count", lambda: intersection_count([1, 2, 2, 3], [2, 3, 4]), 2)
    check("longest_consecutive_run", lambda: longest_consecutive_run([100, 4, 200, 1, 3, 2]), 4)
