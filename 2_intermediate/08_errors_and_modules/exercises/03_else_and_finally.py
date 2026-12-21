"""Exercise: Else and finally

Read lessons/03_else_and_finally.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/08_errors_and_modules/exercises/03_else_and_finally.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/03_else_and_finally.py.
"""

def divide_with_log(a, b, log):
    """Append 'error' to log if b is 0, else append 'ok'. Always append 'done' at the end.
    Return a / b, or None on error. Use try / except / else / finally."""
    pass  # write your code here


def run(a, b):
    log = []
    result = divide_with_log(a, b, log)
    return result, log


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
    check("good division", lambda: run(10, 2), (5.0, ["ok", "done"]))
    check("divide by zero", lambda: run(1, 0), (None, ["error", "done"]))
