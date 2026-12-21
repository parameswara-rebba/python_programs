"""Exercise: Regular expressions

Read lessons/06_regular_expressions.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/09_advanced_python/exercises/06_regular_expressions.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/06_regular_expressions.py.
"""

import re


def find_numbers(text):
    """Return every whole number in text as an int, e.g. 'a1b22' -> [1, 22]."""
    pass  # write your code here


def is_valid_email(email):
    """Simple rule: something@something.letters, no spaces. Use re.fullmatch."""
    pass  # write your code here


def hashtags(text):
    """Return the hashtags without '#': 'I love #python and #code' -> ['python', 'code']."""
    pass  # write your code here


def tidy_spaces(text):
    """Replace every run of whitespace with one space and strip the ends."""
    pass  # write your code here


def parse_log_line(line):
    """'2026-12-21 ERROR Disk full' -> ('2026-12-21', 'ERROR', 'Disk full'), or None if it does not match."""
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
    check("find_numbers", lambda: find_numbers("I have 3 cats and 12 fish"), [3, 12])
    check("is_valid_email yes", lambda: is_valid_email("ada@example.com"), True)
    check("is_valid_email no", lambda: is_valid_email("ada at example"), False)
    check("hashtags", lambda: hashtags("I love #python and #code"), ["python", "code"])
    check("tidy_spaces", lambda: tidy_spaces("  too   many \n spaces "), "too many spaces")
    check("parse_log_line", lambda: parse_log_line("2026-12-21 ERROR Disk full"), ("2026-12-21", "ERROR", "Disk full"))
