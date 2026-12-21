"""Solution: With and file modes

Try exercises/02_with_and_file_modes.py yourself before reading this.
"""

import os
import tempfile


def save_lines(path, lines):
    """Write each string in lines on its own line, using with."""
    with open(path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")


def add_line(path, line):
    """Append one line to the end of the file (do not erase it)."""
    with open(path, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def read_or_default(path, default=""):
    """Return the file's text, or default if the file does not exist."""
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return default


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
