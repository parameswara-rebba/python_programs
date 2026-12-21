"""Solution: if / elif / else

Try exercises/07_if_elif_else.py yourself before reading this.
"""

def sign(n):
    """Return 'positive', 'negative' or 'zero'."""
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    else:
        return "zero"


def grade(score):
    """Return 'A' for 90+, 'B' for 75-89, 'C' for 50-74, otherwise 'F'."""
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 50:
        return "C"
    return "F"


def ticket_price(age):
    """Children under 12 pay 50, people 60 and over pay 70, everyone else pays 100."""
    if age < 12:
        return 50
    if age >= 60:
        return 70
    return 100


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
    check("sign 5", lambda: sign(5), "positive")
    check("sign -2", lambda: sign(-2), "negative")
    check("sign 0", lambda: sign(0), "zero")
    check("grade 95", lambda: grade(95), "A")
    check("grade 75", lambda: grade(75), "B")
    check("grade 40", lambda: grade(40), "F")
    check("ticket child", lambda: ticket_price(8), 50)
    check("ticket senior", lambda: ticket_price(65), 70)
    check("ticket adult", lambda: ticket_price(30), 100)
