"""Solution: Pathlib

Try exercises/04_pathlib.py yourself before reading this.
"""

import tempfile
from pathlib import Path


def file_info(path_text):
    """Return (name, stem, suffix) of a path string, e.g. 'docs/report.pdf' -> ('report.pdf', 'report', '.pdf')."""
    p = Path(path_text)
    return p.name, p.stem, p.suffix


def create_note(folder, name, text):
    """Create folder (and parents) if needed, write text into folder/name, return the Path."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_text(text, encoding="utf-8")
    return path


def list_files_with_suffix(folder, suffix):
    """Return sorted names of files in folder (not sub-folders) ending with suffix, e.g. '.txt'."""
    return sorted(p.name for p in Path(folder).iterdir() if p.is_file() and p.suffix == suffix)


def demo():
    base = Path(tempfile.mkdtemp())
    create_note(base / "notes", "b.txt", "B")
    create_note(base / "notes", "a.txt", "A")
    create_note(base / "notes", "c.md", "C")
    return list_files_with_suffix(base / "notes", ".txt")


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
    check("file_info", lambda: file_info("docs/report.pdf"), ("report.pdf", "report", ".pdf"))
    check("create_note", lambda: create_note(Path(tempfile.mkdtemp()) / "x", "n.txt", "hi").read_text(encoding="utf-8"), "hi")
    check("list_files_with_suffix", demo, ["a.txt", "b.txt"])
