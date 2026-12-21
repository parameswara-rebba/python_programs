"""Solution: Try except

Try exercises/02_try_except.py yourself before reading this.
"""

def to_int(text, default=0):
    """Return int(text), or default if it cannot be converted."""
    try:
        return int(text)
    except (ValueError, TypeError):
        return default


def get_item(items, index):
    """Return items[index], or None if the index is out of range."""
    try:
        return items[index]
    except IndexError:
        return None


def sum_valid(values):
    """Add up every value that can be turned into a float; skip the rest."""
    total = 0
    for v in values:
        try:
            total += float(v)
        except (ValueError, TypeError):
            continue
    return total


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
    check("to_int ok", lambda: to_int("12"), 12)
    check("to_int bad", lambda: to_int("twelve", -1), -1)
    check("get_item ok", lambda: get_item([1, 2], 1), 2)
    check("get_item bad", lambda: get_item([1, 2], 9), None)
    check("sum_valid", lambda: sum_valid(["1", "two", 3, None, "4.5"]), 8.5)
