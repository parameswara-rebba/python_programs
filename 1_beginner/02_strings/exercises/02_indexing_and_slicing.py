"""Exercise: Indexing and slicing

Read lessons/02_indexing_and_slicing.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/02_strings/exercises/02_indexing_and_slicing.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/02_indexing_and_slicing.py.
"""

def first_and_last(text):
    """Return the first and last character joined, e.g. 'python' -> 'pn'."""
    pass  # write your code here


def reverse(text):
    """Return text backwards using a slice."""
    pass  # write your code here


def middle(text):
    """Return text without its first and last characters."""
    pass  # write your code here


def hide_card_number(number):
    """Return '************' followed by the last 4 characters of a 16-digit card number string."""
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
    check("first_and_last", lambda: first_and_last("python"), "pn")
    check("reverse", lambda: reverse("stressed"), "desserts")
    check("middle", lambda: middle("[hello]"), "hello")
    check("hide_card_number", lambda: hide_card_number("1234567812345678"), "************5678")
