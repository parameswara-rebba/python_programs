"""Review exercise: small automation helpers (os, pathlib, collections, random).

Replace each `pass` with your own code, then run:
    python 3_advanced/10_automation/exercises/review_automation.py
"""

import string
import tempfile
from pathlib import Path


def count_extensions(filenames):
    """Return a dict of extension -> count. ['a.py', 'b.txt', 'c.py'] -> {'.py': 2, '.txt': 1}."""
    pass


def backup_name(filename):
    """Return the backup name of a file: 'notes.txt' -> 'notes_backup.txt'. Hint: Path.stem, Path.suffix."""
    pass


def list_python_files(folder):
    """Return the sorted names (not full paths) of the .py files directly inside folder."""
    pass


def make_password(length):
    """Return a random password of the given length using letters and digits.
    Hint: the random module and the string module."""
    pass


def check(name, got, expected):
    """Print PASS or FAIL for one result. You do not need to change this."""
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}  {name}: got {got!r}, expected {expected!r}")


if __name__ == "__main__":
    check("count_extensions", count_extensions(["a.py", "b.txt", "c.py"]), {".py": 2, ".txt": 1})
    check("backup_name", backup_name("notes.txt"), "notes_backup.txt")
    with tempfile.TemporaryDirectory() as folder:
        for name in ["b.py", "a.py", "readme.md"]:
            (Path(folder) / name).write_text("")
        check("list_python_files", list_python_files(folder), ["a.py", "b.py"])
    pw = make_password(12)
    check("password length", len(pw) if pw else None, 12)
    allowed = set(string.ascii_letters + string.digits)
    check("password characters", bool(pw) and set(pw) <= allowed, True)
