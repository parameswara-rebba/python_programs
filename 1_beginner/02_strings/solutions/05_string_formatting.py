"""Solution: String formatting

Try exercises/05_string_formatting.py yourself before reading this.
"""

def receipt_line(item, price):
    """Return item left-aligned in 10 characters, then price right-aligned in 8 with 2 decimals."""
    return f"{item:<10}{price:>8.2f}"


def percent(part, whole):
    """Return part/whole as a percentage with one decimal, e.g. (1, 3) -> '33.3%'."""
    return f"{part / whole:.1%}"


def order_number(n):
    """Return 'ORDER-' followed by n padded with zeros to 5 digits, e.g. 42 -> 'ORDER-00042'."""
    return f"ORDER-{n:05}"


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
    check("receipt_line", lambda: receipt_line("Tea", 2.5), "Tea           2.50")
    check("percent", lambda: percent(1, 3), "33.3%")
    check("order_number", lambda: order_number(42), "ORDER-00042")
