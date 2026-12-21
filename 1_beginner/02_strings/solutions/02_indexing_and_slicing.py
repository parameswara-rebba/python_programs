"""Solution: Indexing and slicing

Try exercises/02_indexing_and_slicing.py yourself before reading this.
"""

def first_and_last(text):
    """Return the first and last character joined, e.g. 'python' -> 'pn'."""
    return text[0] + text[-1]


def reverse(text):
    """Return text backwards using a slice."""
    return text[::-1]


def middle(text):
    """Return text without its first and last characters."""
    return text[1:-1]


def hide_card_number(number):
    """Return '************' followed by the last 4 characters of a 16-digit card number string."""
    return "*" * 12 + number[-4:]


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
    check("first_and_last", lambda: first_and_last("python"), "pn")
    check("reverse", lambda: reverse("stressed"), "desserts")
    check("middle", lambda: middle("[hello]"), "hello")
    check("hide_card_number", lambda: hide_card_number("1234567812345678"), "************5678")
