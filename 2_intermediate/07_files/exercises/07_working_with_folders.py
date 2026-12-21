"""Exercise: Working with folders

Read lessons/07_working_with_folders.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/07_files/exercises/07_working_with_folders.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/07_working_with_folders.py.
"""

import shutil
import tempfile
from pathlib import Path


def count_files(folder):
    """Return how many files (not folders) are in folder and all its sub-folders."""
    pass  # write your code here


def backup_folder(folder):
    """Copy folder to a sibling folder named '<name>_backup' and return the new Path."""
    pass  # write your code here


def organise_by_extension(folder):
    """Move each file in folder into a sub-folder named after its extension without the dot
    (e.g. 'txt'). Return a sorted list of the sub-folder names created."""
    pass  # write your code here


def make_folder():
    folder = Path(tempfile.mkdtemp()) / "stuff"
    (folder / "inner").mkdir(parents=True)
    for name in ["a.txt", "b.txt", "c.jpg", "inner/d.txt"]:
        (folder / name).write_text("x", encoding="utf-8")
    return folder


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
    check("count_files", lambda: count_files(make_folder()), 4)
    check("backup_folder", lambda: count_files(backup_folder(make_folder())), 4)
    check("organise_by_extension", lambda: organise_by_extension(make_folder()), ["jpg", "txt"])
