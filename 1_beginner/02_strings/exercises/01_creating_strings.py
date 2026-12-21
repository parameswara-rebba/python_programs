"""Exercise: Creating strings

Read lessons/01_creating_strings.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/02_strings/exercises/01_creating_strings.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/01_creating_strings.py.
"""

def full_name(first, last):
    """Return first and last joined with one space."""
    pass  # write your code here


def repeat_word(word, times):
    """Return word repeated times times, separated by nothing: ('ab', 3) -> 'ababab'."""
    pass  # write your code here


def quote(text):
    """Return text wrapped in double quote characters: hi -> "hi"."""
    pass  # write your code here


def length_message(text):
    """Return '<text> has <n> characters'."""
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
    check("full_name", lambda: full_name("Ada", "Lovelace"), "Ada Lovelace")
    check("repeat_word", lambda: repeat_word("ab", 3), "ababab")
    check("quote", lambda: quote("hi"), '"hi"')
    check("length_message", lambda: length_message("cat"), "cat has 3 characters")
