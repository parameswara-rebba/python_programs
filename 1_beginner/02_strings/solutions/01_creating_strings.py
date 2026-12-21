"""Solution: Creating strings

Try exercises/01_creating_strings.py yourself before reading this.
"""

def full_name(first, last):
    """Return first and last joined with one space."""
    return first + " " + last


def repeat_word(word, times):
    """Return word repeated times times, separated by nothing: ('ab', 3) -> 'ababab'."""
    return word * times


def quote(text):
    """Return text wrapped in double quote characters: hi -> "hi"."""
    return '"' + text + '"'


def length_message(text):
    """Return '<text> has <n> characters'."""
    return f"{text} has {len(text)} characters"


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
