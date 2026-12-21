"""Solution: Type conversion

Try exercises/04_type_conversion.py yourself before reading this.
"""

def add_texts_as_numbers(a, b):
    """a and b are numbers written as text, like '2' and '3'. Return their sum as an int."""
    return int(a) + int(b)


def price_label(amount):
    """Return a label like 'Price: 12' from the number 12. Hint: str()."""
    return "Price: " + str(amount)


def to_whole_number(text):
    """text is a decimal number like '7.8'. Return it as an int, rounded to the nearest whole number."""
    return round(float(text))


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
