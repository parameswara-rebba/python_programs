"""Exercise: Reading tracebacks

Read lessons/01_reading_tracebacks.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/08_errors_and_modules/exercises/01_reading_tracebacks.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/01_reading_tracebacks.py.
"""

def error_name(func):
    """Call func(). If it raises, return the error's class name (e.g. 'KeyError'). Otherwise return None."""
    pass  # write your code here


def fix_me_type():
    """This should return 'Age: 30' but raises TypeError. Fix it."""
    age = 30
    pass  # write your code here


def fix_me_index():
    """This should return the last item but raises IndexError. Fix it."""
    items = [10, 20, 30]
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
    check("error_name KeyError", lambda: error_name(lambda: {}["x"]), "KeyError")
    check("error_name ValueError", lambda: error_name(lambda: int("x")), "ValueError")
    check("error_name none", lambda: error_name(lambda: 1 + 1), None)
    check("fix_me_type", fix_me_type, "Age: 30")
    check("fix_me_index", fix_me_index, 30)
