"""Exercise: Recursion and backtracking

Read lessons/10_recursion_and_backtracking.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/05_algorithms/exercises/10_recursion_and_backtracking.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/10_recursion_and_backtracking.py.
"""

def subsets(items):
    """Return every subset of items as a list of lists (any order is fine; checks sort them)."""
    pass  # write your code here


def permutations(text):
    """Return every ordering of the characters of text, as a list of strings."""
    pass  # write your code here


def binary_strings(n):
    """Return every string of 0s and 1s of length n, in increasing order."""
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
    check("subsets", lambda: sorted(subsets([1, 2])), [[], [1], [1, 2], [2]])
    check("permutations", lambda: sorted(permutations("abc")), ["abc", "acb", "bac", "bca", "cab", "cba"])
    check("binary_strings", lambda: binary_strings(2), ["00", "01", "10", "11"])
