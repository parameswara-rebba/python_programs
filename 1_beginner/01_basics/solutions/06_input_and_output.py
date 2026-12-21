"""Solution: Input and output

Try exercises/06_input_and_output.py yourself before reading this.
"""

def introduce(name, city):
    """Return 'My name is <name> and I live in <city>.' using an f-string."""
    return f"My name is {name} and I live in {city}."


def money(amount):
    """Return amount with a $ sign and exactly 2 decimals, e.g. 5 -> '$5.00'."""
    return f"${amount:.2f}"


def double_typed_number(typed):
    """typed is what a user typed into input(), like '21'. Return the number doubled as an int."""
    return int(typed) * 2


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
    check("introduce", lambda: introduce("Ravi", "Hyderabad"), "My name is Ravi and I live in Hyderabad.")
    check("money 5", lambda: money(5), "$5.00")
    check("money 3.14159", lambda: money(3.14159), "$3.14")
    check("double_typed_number", lambda: double_typed_number("21"), 42)
