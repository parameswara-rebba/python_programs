"""Exercise: Zip files

Read lessons/08_zip_files.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/10_automation/exercises/08_zip_files.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/08_zip_files.py.
"""

import tempfile
import zipfile
from pathlib import Path


def zip_folder(folder, zip_path):
    """Put every file under folder into zip_path, with names relative to folder ('a/b.txt')."""
    pass  # write your code here


def list_zip(zip_path):
    """Return the sorted file names inside the zip."""
    pass  # write your code here


def read_from_zip(zip_path, name):
    """Return the text of one file inside the zip."""
    pass  # write your code here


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
