"""Exercise: Defining functions

Read lessons/01_defining_functions.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/04_functions/exercises/01_defining_functions.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/01_defining_functions.py.
"""

def double(n):
    """Return n times 2."""
    pass  # write your code here


def is_adult(age):
    """Return True if age is 18 or more."""
    pass  # write your code here


def area_of_rectangle(width, height):
    """Return width times height."""
    pass  # write your code here


def describe_number(n):
    """Return 'big' if n > 100, otherwise 'small'. Use double() if it helps you test."""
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
    check("double", lambda: double(21), 42)
    check("is_adult 18", lambda: is_adult(18), True)
    check("is_adult 9", lambda: is_adult(9), False)
    check("area_of_rectangle", lambda: area_of_rectangle(3, 5), 15)
    check("describe_number", lambda: describe_number(500), "big")
