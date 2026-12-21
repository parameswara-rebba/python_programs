"""Exercise: Looping over dictionaries

Read lessons/07_looping_over_dictionaries.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/03_collections/exercises/07_looping_over_dictionaries.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/07_looping_over_dictionaries.py.
"""

def total_value(prices, quantities):
    """prices and quantities are dicts with the same keys. Return the sum of price * quantity."""
    pass  # write your code here


def passed(scores, pass_mark):
    """Return a sorted list of names whose score is at least pass_mark."""
    pass  # write your code here


def best_student(scores):
    """Return the name with the highest score."""
    pass  # write your code here


def group_by_length(words):
    """Return a dict of word length -> list of words with that length, in the original order."""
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
    check("total_value", lambda: total_value({"pen": 2, "book": 10}, {"pen": 3, "book": 2}), 26)
    check("passed", lambda: passed({"Ana": 70, "Bo": 40, "Cy": 50}, 50), ["Ana", "Cy"])
    check("best_student", lambda: best_student({"Ana": 70, "Bo": 90, "Cy": 50}), "Bo")
    check("group_by_length", lambda: group_by_length(["hi", "cat", "yo", "dog"]), {2: ["hi", "yo"], 3: ["cat", "dog"]})
