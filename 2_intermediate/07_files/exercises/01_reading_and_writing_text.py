"""Exercise: Reading and writing text

Read lessons/01_reading_and_writing_text.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/07_files/exercises/01_reading_and_writing_text.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/01_reading_and_writing_text.py.
"""

import os
import tempfile


def write_text(path, text):
    """Write text to the file at path (replace anything already there)."""
    pass  # write your code here


def read_text(path):
    """Return the whole content of the file as a string."""
    pass  # write your code here


def first_line(path):
    """Return the first line of the file without its newline."""
    pass  # write your code here


def round_trip():
    path = os.path.join(tempfile.mkdtemp(), "test.txt")
    write_text(path, "hello\nworld\n")
    return read_text(path), first_line(path)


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
    check("write then read", round_trip, ("hello\nworld\n", "hello"))
