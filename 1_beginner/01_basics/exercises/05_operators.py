"""Exercise: Operators

Read lessons/05_operators.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/01_basics/exercises/05_operators.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/05_operators.py.
"""

def last_digit(n):
    """Return the last digit of a positive whole number. Hint: % 10."""
    pass  # write your code here


def minutes_to_hours(minutes):
    """Return (hours, minutes_left), e.g. 135 -> (2, 15). Hint: // and %."""
    pass  # write your code here


def can_vote(age, is_citizen):
    """Return True if age is at least 18 and is_citizen is True."""
    pass  # write your code here


def is_weekend(day):
    """Return True if day is 'Saturday' or 'Sunday'. Hint: in."""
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
    check("last_digit", lambda: last_digit(1234), 4)
    check("minutes_to_hours", lambda: minutes_to_hours(135), (2, 15))
    check("can_vote yes", lambda: can_vote(20, True), True)
    check("can_vote too young", lambda: can_vote(16, True), False)
    check("is_weekend Sunday", lambda: is_weekend("Sunday"), True)
    check("is_weekend Monday", lambda: is_weekend("Monday"), False)
