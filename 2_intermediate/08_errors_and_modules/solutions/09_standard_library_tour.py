"""Solution: Standard library tour

Try exercises/09_standard_library_tour.py yourself before reading this.
"""

import datetime
import math
import random
import string


def days_between(d1, d2):
    """d1 and d2 are 'YYYY-MM-DD' strings. Return the number of days from d1 to d2."""
    a = datetime.date.fromisoformat(d1)
    b = datetime.date.fromisoformat(d2)
    return (b - a).days


def weekday_name(date_text):
    """Return the weekday name, e.g. '2026-12-21' -> 'Monday'. Hint: strftime('%A')."""
    return datetime.date.fromisoformat(date_text).strftime("%A")


def dice_rolls(n, seed):
    """Call random.seed(seed), then return a list of n rolls of a 6-sided die (random.randint)."""
    random.seed(seed)
    return [random.randint(1, 6) for _ in range(n)]


def lcm(a, b):
    """Return the least common multiple using math.gcd."""
    return a * b // math.gcd(a, b)


def is_pangram(text):
    """Return True if text uses every letter of the alphabet. Hint: string.ascii_lowercase."""
    return set(string.ascii_lowercase) <= set(text.lower())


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
    check("days_between", lambda: days_between("2026-01-01", "2026-12-25"), 358)
    check("weekday_name", lambda: weekday_name("2026-12-21"), "Monday")
    check("dice_rolls are repeatable", lambda: dice_rolls(5, 42) == dice_rolls(5, 42) and len(dice_rolls(5, 42)) == 5, True)
    check("lcm", lambda: lcm(4, 6), 12)
    check("is_pangram", lambda: is_pangram("The quick brown fox jumps over the lazy dog"), True)
