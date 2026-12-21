"""Exercise: if / elif / else

Read lessons/07_if_elif_else.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/01_basics/exercises/07_if_elif_else.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/07_if_elif_else.py.
"""

def sign(n):
    """Return 'positive', 'negative' or 'zero'."""
    pass  # write your code here


def grade(score):
    """Return 'A' for 90+, 'B' for 75-89, 'C' for 50-74, otherwise 'F'."""
    pass  # write your code here


def ticket_price(age):
    """Children under 12 pay 50, people 60 and over pay 70, everyone else pays 100."""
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
    check("sign 5", lambda: sign(5), "positive")
    check("sign -2", lambda: sign(-2), "negative")
    check("sign 0", lambda: sign(0), "zero")
    check("grade 95", lambda: grade(95), "A")
    check("grade 75", lambda: grade(75), "B")
    check("grade 40", lambda: grade(40), "F")
    check("ticket child", lambda: ticket_price(8), 50)
    check("ticket senior", lambda: ticket_price(65), 70)
    check("ticket adult", lambda: ticket_price(30), 100)
