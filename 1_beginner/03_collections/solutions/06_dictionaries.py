"""Solution: Dictionaries

Try exercises/06_dictionaries.py yourself before reading this.
"""

def phone_lookup(book, name):
    """Return the number for name, or 'unknown' if name is not in book."""
    return book.get(name, "unknown")


def add_score(scores, name, points):
    """Add points to name's score (start from 0 if new). Return the dict."""
    scores[name] = scores.get(name, 0) + points
    return scores


def letter_counts(word):
    """Return a dict of letter -> how many times it appears."""
    counts = {}
    for ch in word:
        counts[ch] = counts.get(ch, 0) + 1
    return counts


def invert(d):
    """Swap keys and values: {'a': 1} -> {1: 'a'}."""
    return {value: key for key, value in d.items()}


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
    book = {"Ada": "555-0101"}
    check("phone_lookup found", lambda: phone_lookup(book, "Ada"), "555-0101")
    check("phone_lookup missing", lambda: phone_lookup(book, "Bob"), "unknown")
    check("add_score", lambda: add_score({"Ada": 5}, "Ada", 3), {"Ada": 8})
    check("add_score new", lambda: add_score({}, "Bob", 2), {"Bob": 2})
    check("letter_counts", lambda: letter_counts("hello"), {"h": 1, "e": 1, "l": 2, "o": 1})
    check("invert", lambda: invert({"a": 1, "b": 2}), {1: "a", 2: "b"})
