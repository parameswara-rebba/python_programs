"""Solution: Batch renaming

Try exercises/03_batch_renaming.py yourself before reading this.
"""

import tempfile
from pathlib import Path


def numbered_name(index, extension, prefix="photo"):
    """(3, '.jpg') -> 'photo_003.jpg'."""
    return f"{prefix}_{index:03}{extension}"


def plan_renames(names, prefix="photo"):
    """Given file names (in order), return a list of (old, new) pairs numbering them from 1 and
    keeping each extension in lower case. Do not touch any files."""
    plan = []
    for i, name in enumerate(names, start=1):
        new = numbered_name(i, Path(name).suffix.lower(), prefix)
        plan.append((name, new))
    return plan


def apply_renames(folder, plan):
    """Rename folder/old to folder/new for each pair. Return the sorted names now in the folder."""
    folder = Path(folder)
    for old, new in plan:
        (folder / old).rename(folder / new)
    return sorted(p.name for p in folder.iterdir())


def demo():
    folder = Path(tempfile.mkdtemp())
    names = ["beach.JPG", "dog.png"]
    for n in names:
        (folder / n).write_text("x", encoding="utf-8")
    return apply_renames(folder, plan_renames(names))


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
    check("numbered_name", lambda: numbered_name(3, ".jpg"), "photo_003.jpg")
    check("plan_renames", lambda: plan_renames(["a.JPG", "b.png"]), [("a.JPG", "photo_001.jpg"), ("b.png", "photo_002.png")])
    check("apply_renames", demo, ["photo_001.jpg", "photo_002.png"])
