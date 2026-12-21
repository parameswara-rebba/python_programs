"""Solution: Looping over dictionaries

Try exercises/07_looping_over_dictionaries.py yourself before reading this.
"""

def total_value(prices, quantities):
    """prices and quantities are dicts with the same keys. Return the sum of price * quantity."""
    total = 0
    for item, price in prices.items():
        total += price * quantities[item]
    return total


def passed(scores, pass_mark):
    """Return a sorted list of names whose score is at least pass_mark."""
    return sorted(name for name, score in scores.items() if score >= pass_mark)


def best_student(scores):
    """Return the name with the highest score."""
    best_name, best_score = None, None
    for name, score in scores.items():
        if best_score is None or score > best_score:
            best_name, best_score = name, score
    return best_name


def group_by_length(words):
    """Return a dict of word length -> list of words with that length, in the original order."""
    groups = {}
    for word in words:
        groups.setdefault(len(word), []).append(word)
    return groups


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
