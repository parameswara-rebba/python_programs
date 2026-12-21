"""Exercise: Type conversion

Read lessons/04_type_conversion.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/01_basics/exercises/04_type_conversion.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/04_type_conversion.py.
"""

def add_texts_as_numbers(a, b):
    """a and b are numbers written as text, like '2' and '3'. Return their sum as an int."""
    pass  # write your code here


def price_label(amount):
    """Return a label like 'Price: 12' from the number 12. Hint: str()."""
    pass  # write your code here


def to_whole_number(text):
    """text is a decimal number like '7.8'. Return it as an int, rounded to the nearest whole number."""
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
    check("add_texts_as_numbers", lambda: add_texts_as_numbers("2", "3"), 5)
    check("price_label", lambda: price_label(12), "Price: 12")
    check("to_whole_number 7.8", lambda: to_whole_number("7.8"), 8)
    check("to_whole_number 2.2", lambda: to_whole_number("2.2"), 2)
