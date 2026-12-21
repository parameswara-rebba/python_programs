"""Exercise: Data types

Read lessons/03_data_types.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/01_basics/exercises/03_data_types.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/03_data_types.py.
"""

def type_name(value):
    """Return the name of the value's type as a string, e.g. 3 -> 'int'."""
    pass  # write your code here


def is_number(value):
    """Return True if value is an int or a float (but not a bool)."""
    pass  # write your code here


def is_empty(value):
    """Return True if value counts as False (like 0, '' or None). Hint: bool()."""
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
    check("type_name int", lambda: type_name(3), "int")
    check("type_name str", lambda: type_name("hi"), "str")
    check("type_name float", lambda: type_name(2.5), "float")
    check("is_number 4.2", lambda: is_number(4.2), True)
    check("is_number '4'", lambda: is_number("4"), False)
    check("is_number True", lambda: is_number(True), False)
    check("is_empty ''", lambda: is_empty(""), True)
    check("is_empty 'x'", lambda: is_empty("x"), False)
