"""Solution: Reading and writing text

Try exercises/01_reading_and_writing_text.py yourself before reading this.
"""

import os
import tempfile


def write_text(path, text):
    """Write text to the file at path (replace anything already there)."""
    f = open(path, "w", encoding="utf-8")
    f.write(text)
    f.close()


def read_text(path):
    """Return the whole content of the file as a string."""
    f = open(path, encoding="utf-8")
    content = f.read()
    f.close()
    return content


def first_line(path):
    """Return the first line of the file without its newline."""
    f = open(path, encoding="utf-8")
    line = f.readline()
    f.close()
    return line.rstrip("\n")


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
