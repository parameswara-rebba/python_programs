"""Exercise: Characters and unicode

Read lessons/08_characters_and_unicode.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/02_strings/exercises/08_characters_and_unicode.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/08_characters_and_unicode.py.
"""

def next_letter(ch):
    """Return the letter after ch; 'z' wraps around to 'a'. ch is a lower-case letter."""
    pass  # write your code here


def alphabet_position(ch):
    """Return the position of a letter in the alphabet: 'a' or 'A' -> 1, 'z' -> 26."""
    pass  # write your code here


def caesar(text, shift):
    """Shift every lower-case letter by shift places (wrapping around). Leave other characters alone."""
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
    check("next_letter c", lambda: next_letter("c"), "d")
    check("next_letter z", lambda: next_letter("z"), "a")
    check("alphabet_position", lambda: alphabet_position("E"), 5)
    check("caesar", lambda: caesar("hello, world", 3), "khoor, zruog")
