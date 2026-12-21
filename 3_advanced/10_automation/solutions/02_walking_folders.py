"""Solution: Walking folders

Try exercises/02_walking_folders.py yourself before reading this.
"""

import tempfile
from pathlib import Path


def find_files(folder, pattern):
    """Return the sorted relative paths (as 'a/b.txt' strings) of files under folder matching pattern."""
    base = Path(folder)
    return sorted(p.relative_to(base).as_posix() for p in base.rglob(pattern) if p.is_file())


def folder_size(folder):
    """Return the total size in bytes of every file under folder."""
    return sum(p.stat().st_size for p in Path(folder).rglob("*") if p.is_file())


def count_by_extension(folder):
    """Return a dict of extension -> number of files under folder."""
    counts = {}
    for p in Path(folder).rglob("*"):
        if p.is_file():
            counts[p.suffix] = counts.get(p.suffix, 0) + 1
    return counts


def make_tree():
    base = Path(tempfile.mkdtemp())
    for name, size in [("a.txt", 5), ("docs/b.txt", 10), ("docs/c.pdf", 20)]:
        path = base / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("x" * size, encoding="utf-8")
    return base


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
    tree = make_tree()
    check("find_files", lambda: find_files(tree, "*.txt"), ["a.txt", "docs/b.txt"])
    check("folder_size", lambda: folder_size(tree), 35)
    check("count_by_extension", lambda: count_by_extension(tree), {".txt": 2, ".pdf": 1})
