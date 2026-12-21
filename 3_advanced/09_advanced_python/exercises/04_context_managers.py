"""Exercise: Context managers

Read lessons/04_context_managers.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/09_advanced_python/exercises/04_context_managers.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/04_context_managers.py.
"""

from contextlib import contextmanager


class Recorder:
    """A context manager that appends 'enter' to log on entry and 'exit' on exit."""

    def __init__(self, log):
        self.log = log

    def __enter__(self):
        pass  # write your code here

    def __exit__(self, exc_type, exc, tb):
        pass  # write your code here


@contextmanager
def temporary_value(data, key, value):
    """Set data[key] = value inside the with block, then put back the old value (or remove the key
    if it was not there before), even if an error happens."""
    pass  # write your code here


def use_recorder():
    log = []
    with Recorder(log):
        log.append("inside")
    return log


def use_temporary_value():
    settings = {"debug": False}
    with temporary_value(settings, "debug", True):
        inside = settings["debug"]
    return inside, settings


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
    check("Recorder", use_recorder, ["enter", "inside", "exit"])
    check("temporary_value", use_temporary_value, (True, {"debug": False}))
