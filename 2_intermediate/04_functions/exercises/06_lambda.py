"""Exercise: Lambda

Read lessons/06_lambda.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/04_functions/exercises/06_lambda.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/06_lambda.py.
"""

def sort_by_last_letter(words):
    """Return words sorted by their last letter, using sorted() with a lambda key."""
    pass  # write your code here


def cheapest(products):
    """products is a list of (name, price). Return the name of the cheapest one, using min() with a lambda."""
    pass  # write your code here


def make_adder(n):
    """Return a lambda that adds n to its argument."""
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
    check("sort_by_last_letter", lambda: sort_by_last_letter(["cab", "abc", "bca"]), ["bca", "cab", "abc"])
    check("cheapest", lambda: cheapest([("pen", 2.5), ("cup", 1.2), ("mug", 4)]), "cup")
    check("make_adder", lambda: make_adder(10)(5), 15)
