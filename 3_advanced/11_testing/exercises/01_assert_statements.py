"""Exercise: Assert statements

Read lessons/01_assert_statements.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/11_testing/exercises/01_assert_statements.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/01_assert_statements.py.
"""

def is_even(n):
    return n % 2 == 0


def check_is_even():
    """Write at least three assert statements that check is_even (even, odd, zero or negative).
    Return True at the end."""
    pass  # write your code here


def asserts_catch_bug():
    """Your asserts should FAIL for a buggy is_even. Returns True if they do."""
    global is_even
    real = is_even
    is_even = lambda n: True        # a bug: says every number is even
    try:
        result = check_is_even()
        return False
    except AssertionError:
        return True
    finally:
        is_even = real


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
    check("your asserts pass on the real function", check_is_even, True)
    check("your asserts catch a bug", asserts_catch_bug, True)
