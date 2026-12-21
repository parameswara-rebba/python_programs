"""Solution: Else and finally

Try exercises/03_else_and_finally.py yourself before reading this.
"""

def divide_with_log(a, b, log):
    """Append 'error' to log if b is 0, else append 'ok'. Always append 'done' at the end.
    Return a / b, or None on error. Use try / except / else / finally."""
    try:
        result = a / b
    except ZeroDivisionError:
        log.append("error")
        return None
    else:
        log.append("ok")
        return result
    finally:
        log.append("done")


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
