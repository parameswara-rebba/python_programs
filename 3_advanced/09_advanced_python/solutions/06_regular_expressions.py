"""Solution: Regular expressions

Try exercises/06_regular_expressions.py yourself before reading this.
"""

import re


def find_numbers(text):
    """Return every whole number in text as an int, e.g. 'a1b22' -> [1, 22]."""
    return [int(n) for n in re.findall(r"\d+", text)]


def is_valid_email(email):
    """Simple rule: something@something.letters, no spaces. Use re.fullmatch."""
    return re.fullmatch(r"[^@\s]+@[^@\s]+\.[A-Za-z]+", email) is not None


def hashtags(text):
    """Return the hashtags without '#': 'I love #python and #code' -> ['python', 'code']."""
    return re.findall(r"#(\w+)", text)


def tidy_spaces(text):
    """Replace every run of whitespace with one space and strip the ends."""
    return re.sub(r"\s+", " ", text).strip()


def parse_log_line(line):
    """'2026-12-21 ERROR Disk full' -> ('2026-12-21', 'ERROR', 'Disk full'), or None if it does not match."""
    m = re.fullmatch(r"(\d{4}-\d{2}-\d{2}) (\w+) (.+)", line)
    return m.groups() if m else None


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
