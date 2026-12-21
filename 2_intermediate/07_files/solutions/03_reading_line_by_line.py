"""Solution: Reading line by line

Try exercises/03_reading_line_by_line.py yourself before reading this.
"""

import os
import tempfile


def count_lines(path):
    """Return how many lines the file has."""
    with open(path, encoding="utf-8") as f:
        return sum(1 for _ in f)


def non_empty_lines(path):
    """Return a list of the lines that are not blank, stripped of spaces and newlines."""
    with open(path, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def lines_containing(path, word):
    """Return the 1-based line numbers of lines that contain word."""
    with open(path, encoding="utf-8") as f:
        return [n for n, line in enumerate(f, start=1) if word in line]


def make_file():
    path = os.path.join(tempfile.mkdtemp(), "notes.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("python is fun\n\nI like python\nthe end\n")
    return path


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
    p = make_file()
    check("count_lines", lambda: count_lines(p), 4)
    check("non_empty_lines", lambda: non_empty_lines(p), ["python is fun", "I like python", "the end"])
    check("lines_containing", lambda: lines_containing(p, "python"), [1, 3])
