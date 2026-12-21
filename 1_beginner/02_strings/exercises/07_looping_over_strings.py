"""Exercise: Looping over strings

Read lessons/07_looping_over_strings.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/02_strings/exercises/07_looping_over_strings.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/07_looping_over_strings.py.
"""

def count_vowels(text):
    """Return how many vowels (a, e, i, o, u, any case) are in text."""
    pass  # write your code here


def remove_digits(text):
    """Return text with every digit removed."""
    pass  # write your code here


def alternate_case(text):
    """Make characters at even positions upper case and odd positions lower case: 'python' -> 'PyThOn'."""
    pass  # write your code here


def compress(text):
    """Run-length encode: 'aaabcc' -> 'a3b1c2'."""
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
    check("count_vowels", lambda: count_vowels("Programming Is Fun"), 5)
    check("remove_digits", lambda: remove_digits("r2d2 c3po"), "rd cpo")
    check("alternate_case", lambda: alternate_case("python"), "PyThOn")
    check("compress", lambda: compress("aaabcc"), "a3b1c2")
