"""Solution: Recursion and backtracking

Try exercises/10_recursion_and_backtracking.py yourself before reading this.
"""

def subsets(items):
    """Return every subset of items as a list of lists (any order is fine; checks sort them)."""
    if not items:
        return [[]]
    rest = subsets(items[1:])
    return rest + [[items[0]] + s for s in rest]


def permutations(text):
    """Return every ordering of the characters of text, as a list of strings."""
    if len(text) <= 1:
        return [text]
    result = []
    for i, ch in enumerate(text):
        for p in permutations(text[:i] + text[i + 1:]):
            result.append(ch + p)
    return result


def binary_strings(n):
    """Return every string of 0s and 1s of length n, in increasing order."""
    if n == 0:
        return [""]
    shorter = binary_strings(n - 1)
    return ["0" + s for s in shorter] + ["1" + s for s in shorter]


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
