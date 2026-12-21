"""Solution: Raising exceptions

Try exercises/04_raising_exceptions.py yourself before reading this.
"""

def withdraw(balance, amount):
    """Return balance - amount. Raise ValueError if amount <= 0 or amount > balance."""
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise ValueError("not enough money")
    return balance - amount


def make_username(name):
    """Return name in lower case. Raise TypeError if name is not a str,
    and ValueError if it is empty or longer than 12 characters."""
    if not isinstance(name, str):
        raise TypeError("name must be a string")
    if not name or len(name) > 12:
        raise ValueError("name must be 1 to 12 characters")
    return name.lower()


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


def check_raises(name, func, error_type):
    """Run func() and print PASS if it raises error_type."""
    try:
        func()
    except error_type:
        print(f"PASS  {name}: raised {error_type.__name__}")
    except Exception as error:
        print(f"FAIL  {name}: raised {type(error).__name__} instead of {error_type.__name__}")
    else:
        print(f"FAIL  {name}: expected {error_type.__name__}, nothing was raised")


if __name__ == "__main__":
    check("withdraw", lambda: withdraw(100, 30), 70)
    check_raises("withdraw too much", lambda: withdraw(10, 50), ValueError)
    check_raises("withdraw negative", lambda: withdraw(10, -5), ValueError)
    check("make_username", lambda: make_username("Ada"), "ada")
    check_raises("make_username number", lambda: make_username(42), TypeError)
    check_raises("make_username empty", lambda: make_username(""), ValueError)
