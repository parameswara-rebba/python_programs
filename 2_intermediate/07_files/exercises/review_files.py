"""Review exercise: reading and writing files.

Use `with open(...)` in every function. Then run:
    python 2_intermediate/07_files/exercises/review_files.py
The checks write into a temporary folder, so nothing is left behind in the repo.
"""

import tempfile
from pathlib import Path


def write_lines(path, lines):
    """Write each string in lines to the file, one per line."""
    pass


def read_lines(path):
    """Return the lines of the file as a list, without the newline characters."""
    pass


def append_line(path, line):
    """Add one line to the end of the file."""
    pass


def count_words_in_file(path):
    """Return how many words the whole file contains."""
    pass


def check(name, got, expected):
    """Print PASS or FAIL for one result. You do not need to change this."""
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}  {name}: got {got!r}, expected {expected!r}")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "notes.txt"
        write_lines(path, ["first line", "second line"])
        check("read_lines", read_lines(path) if path.exists() else None, ["first line", "second line"])
        append_line(path, "third one here")
        check("after append", read_lines(path) if path.exists() else None, ["first line", "second line", "third one here"])
        check("count_words_in_file", count_words_in_file(path) if path.exists() else None, 7)
