"""Exercise: With and file modes

Read lessons/02_with_and_file_modes.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/07_files/exercises/02_with_and_file_modes.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/02_with_and_file_modes.py.
"""

import os
import tempfile


def save_lines(path, lines):
    """Write each string in lines on its own line, using with."""
    pass  # write your code here


def add_line(path, line):
    """Append one line to the end of the file (do not erase it)."""
    pass  # write your code here


def read_or_default(path, default=""):
    """Return the file's text, or default if the file does not exist."""
    pass  # write your code here


def demo():
    path = os.path.join(tempfile.mkdtemp(), "list.txt")
    save_lines(path, ["eggs", "milk"])
    add_line(path, "bread")
    return read_or_default(path)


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
    check("save, append, read", demo, "eggs\nmilk\nbread\n")
    check("missing file", lambda: read_or_default("no_such_file.txt", "none"), "none")
