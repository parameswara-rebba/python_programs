"""Exercise: Print and comments

Read lessons/01_print_and_comments.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/01_basics/exercises/01_print_and_comments.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/01_print_and_comments.py.
"""

def greeting(name):
    """Return the text 'Hello, <name>!'. Hint: + joins strings."""
    pass  # write your code here


def stars(n):
    """Return a string of n stars, e.g. stars(3) -> '***'. Hint: '*' * 3."""
    pass  # write your code here


def two_lines(first, second):
    """Return first and second joined by a newline character."""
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
    check("greeting", lambda: greeting("Ada"), "Hello, Ada!")
    check("stars", lambda: stars(5), "*****")
    check("two_lines", lambda: two_lines("up", "down"), "up\ndown")
