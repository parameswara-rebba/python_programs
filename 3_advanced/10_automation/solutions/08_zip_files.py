"""Solution: Zip files

Try exercises/08_zip_files.py yourself before reading this.
"""

import tempfile
import zipfile
from pathlib import Path


def zip_folder(folder, zip_path):
    """Put every file under folder into zip_path, with names relative to folder ('a/b.txt')."""
    folder = Path(folder)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for p in folder.rglob("*"):
            if p.is_file():
                zf.write(p, p.relative_to(folder).as_posix())


def list_zip(zip_path):
    """Return the sorted file names inside the zip."""
    with zipfile.ZipFile(zip_path) as zf:
        return sorted(zf.namelist())


def read_from_zip(zip_path, name):
    """Return the text of one file inside the zip."""
    with zipfile.ZipFile(zip_path) as zf:
        return zf.read(name).decode("utf-8")


def demo():
    base = Path(tempfile.mkdtemp())
    (base / "data" / "sub").mkdir(parents=True)
    (base / "data" / "a.txt").write_text("alpha", encoding="utf-8")
    (base / "data" / "sub" / "b.txt").write_text("beta", encoding="utf-8")
    zip_folder(base / "data", base / "data.zip")
    return list_zip(base / "data.zip"), read_from_zip(base / "data.zip", "sub/b.txt")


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
    check("zip, list and read", demo, (["a.txt", "sub/b.txt"], "beta"))
