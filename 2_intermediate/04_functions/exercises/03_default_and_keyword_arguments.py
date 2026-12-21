"""Exercise: Default and keyword arguments

Read lessons/03_default_and_keyword_arguments.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/04_functions/exercises/03_default_and_keyword_arguments.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/03_default_and_keyword_arguments.py.
"""

def power(base, exponent=2):
    """Return base ** exponent; exponent defaults to 2."""
    pass  # write your code here


def make_tag(text, tag="p"):
    """Return '<tag>text</tag>', tag defaults to 'p'."""
    pass  # write your code here


def price_with_tax(price, tax_rate=0.18, discount=0):
    """Subtract discount from price, then add tax. Round to 2 decimals."""
    pass  # write your code here


def collect(item, bucket=None):
    """Add item to bucket (a list) and return it. If no bucket is given, start a NEW empty list each time."""
    pass  # write your code here


def check_collect_twice():
    collect("a")
    return collect("b")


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
    check("power default", lambda: power(5), 25)
    check("power 3", lambda: power(2, 3), 8)
    check("make_tag", lambda: make_tag("hi"), "<p>hi</p>")
    check("make_tag h1", lambda: make_tag("Title", tag="h1"), "<h1>Title</h1>")
    check("price_with_tax", lambda: price_with_tax(100), 118.0)
    check("price_with_tax discount", lambda: price_with_tax(100, discount=20), 94.4)
    check("collect starts fresh", check_collect_twice, ["b"])
