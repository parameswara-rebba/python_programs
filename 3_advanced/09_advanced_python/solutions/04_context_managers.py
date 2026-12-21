"""Solution: Context managers

Try exercises/04_context_managers.py yourself before reading this.
"""

from contextlib import contextmanager


class Recorder:
    """A context manager that appends 'enter' to log on entry and 'exit' on exit."""

    def __init__(self, log):
        self.log = log

    def __enter__(self):
        self.log.append("enter")
        return self

    def __exit__(self, exc_type, exc, tb):
        self.log.append("exit")
        return False


@contextmanager
def temporary_value(data, key, value):
    """Set data[key] = value inside the with block, then put back the old value (or remove the key
    if it was not there before), even if an error happens."""
    missing = object()
    old = data.get(key, missing)
    data[key] = value
    try:
        yield data
    finally:
        if old is missing:
            del data[key]
        else:
            data[key] = old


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
