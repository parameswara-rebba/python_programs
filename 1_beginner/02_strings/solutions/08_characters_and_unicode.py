"""Solution: Characters and unicode

Try exercises/08_characters_and_unicode.py yourself before reading this.
"""

def next_letter(ch):
    """Return the letter after ch; 'z' wraps around to 'a'. ch is a lower-case letter."""
    return chr((ord(ch) - ord("a") + 1) % 26 + ord("a"))


def alphabet_position(ch):
    """Return the position of a letter in the alphabet: 'a' or 'A' -> 1, 'z' -> 26."""
    return ord(ch.lower()) - ord("a") + 1


def caesar(text, shift):
    """Shift every lower-case letter by shift places (wrapping around). Leave other characters alone."""
    result = ""
    for ch in text:
        if "a" <= ch <= "z":
            result += chr((ord(ch) - ord("a") + shift) % 26 + ord("a"))
        else:
            result += ch
    return result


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
