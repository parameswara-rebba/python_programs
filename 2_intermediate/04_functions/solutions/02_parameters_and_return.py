"""Solution: Parameters and return

Try exercises/02_parameters_and_return.py yourself before reading this.
"""

def bmi(weight_kg, height_m):
    """Return weight / height squared, rounded to 1 decimal."""
    return round(weight_kg / height_m ** 2, 1)


def safe_sqrt(n):
    """Return the square root of n, or None if n is negative."""
    if n < 0:
        return None
    return n ** 0.5


def split_name(full_name):
    """Return (first name, last name) from 'First Last'."""
    first, last = full_name.split()
    return first, last


def hypotenuse(a, b):
    """Return the long side of a right-angled triangle. Call safe_sqrt() inside."""
    return safe_sqrt(a * a + b * b)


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
    check("bmi", lambda: bmi(70, 1.75), 22.9)
    check("safe_sqrt 9", lambda: safe_sqrt(9), 3.0)
    check("safe_sqrt -1", lambda: safe_sqrt(-1), None)
    check("split_name", lambda: split_name("Ada Lovelace"), ("Ada", "Lovelace"))
    check("hypotenuse", lambda: hypotenuse(3, 4), 5.0)
