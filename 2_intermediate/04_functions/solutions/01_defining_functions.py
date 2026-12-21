"""Solution: Defining functions

Try exercises/01_defining_functions.py yourself before reading this.
"""

def double(n):
    """Return n times 2."""
    return n * 2


def is_adult(age):
    """Return True if age is 18 or more."""
    return age >= 18


def area_of_rectangle(width, height):
    """Return width times height."""
    return width * height


def describe_number(n):
    """Return 'big' if n > 100, otherwise 'small'. Use double() if it helps you test."""
    return "big" if n > 100 else "small"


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
    check("double", lambda: double(21), 42)
    check("is_adult 18", lambda: is_adult(18), True)
    check("is_adult 9", lambda: is_adult(9), False)
    check("area_of_rectangle", lambda: area_of_rectangle(3, 5), 15)
    check("describe_number", lambda: describe_number(500), "big")
