"""Exercise: The collections module

Read lessons/10_collections_module.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/03_collections/exercises/10_collections_module.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/10_collections_module.py.
"""

from collections import Counter, defaultdict, deque


def most_common_word(text):
    """Return the word that appears most often in text. Use Counter."""
    pass  # write your code here


def group_by_first_letter(words):
    """Return a normal dict of first letter -> list of words. Use defaultdict(list)."""
    pass  # write your code here


def last_n(items, n):
    """Return a list of the last n items. Use deque(items, maxlen=n)."""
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
    check("most_common_word", lambda: most_common_word("a b a c a b"), "a")
    check("group_by_first_letter", lambda: group_by_first_letter(["ant", "bee", "ape"]), {"a": ["ant", "ape"], "b": ["bee"]})
    check("last_n", lambda: last_n([1, 2, 3, 4, 5], 2), [4, 5])
