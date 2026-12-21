"""Solution: Working with folders

Try exercises/07_working_with_folders.py yourself before reading this.
"""

import shutil
import tempfile
from pathlib import Path


def count_files(folder):
    """Return how many files (not folders) are in folder and all its sub-folders."""
    return sum(1 for p in Path(folder).rglob("*") if p.is_file())


def backup_folder(folder):
    """Copy folder to a sibling folder named '<name>_backup' and return the new Path."""
    folder = Path(folder)
    target = folder.with_name(folder.name + "_backup")
    shutil.copytree(folder, target)
    return target


def organise_by_extension(folder):
    """Move each file in folder into a sub-folder named after its extension without the dot
    (e.g. 'txt'). Return a sorted list of the sub-folder names created."""
    folder = Path(folder)
    created = set()
    for p in list(folder.iterdir()):
        if p.is_file() and p.suffix:
            sub = folder / p.suffix[1:]
            sub.mkdir(exist_ok=True)
            shutil.move(str(p), sub / p.name)
            created.add(sub.name)
    return sorted(created)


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
