# Lesson: Batch renaming
# Run it from the repo root:  python 3_advanced/10_automation/lessons/03_batch_renaming.py

"""Rename many files at once. Always do a dry run first: print what WOULD happen, then do it."""

import tempfile
from pathlib import Path

folder = Path(tempfile.mkdtemp())
for name in ["IMG 001.JPG", "IMG 002.JPG", "Holiday Notes.TXT"]:
    (folder / name).write_text("x", encoding="utf-8")


def tidy_name(name):
    """lower case, spaces to underscores, lower-case extension."""
    stem, dot, ext = name.rpartition(".")
    return stem.lower().replace(" ", "_") + dot + ext.lower()


def rename_all(folder, dry_run=True):
    for path in sorted(folder.iterdir()):
        new_path = path.with_name(tidy_name(path.name))
        if new_path == path:
            continue
        if new_path.exists():
            print("  skip, already exists:", new_path.name)
            continue
        print(f"  {'would rename' if dry_run else 'renaming'}: {path.name} -> {new_path.name}")
        if not dry_run:
            path.rename(new_path)


print("Dry run:")
rename_all(folder, dry_run=True)
print("For real:")
rename_all(folder, dry_run=False)
print(sorted(p.name for p in folder.iterdir()))
