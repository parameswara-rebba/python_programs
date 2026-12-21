# Lesson: Working with folders
# Run it from the repo root:  python 2_intermediate/07_files/lessons/07_working_with_folders.py

"""Create, list, copy, move and delete files and folders with pathlib and shutil."""

import shutil
import tempfile
from pathlib import Path

base = Path(tempfile.mkdtemp())
src = base / "source"
src.mkdir()
for name in ["a.txt", "b.txt", "photo.jpg"]:
    (src / name).write_text(name, encoding="utf-8")

print("files:", sorted(p.name for p in src.iterdir()))

backup = base / "backup"
shutil.copytree(src, backup)                    # copy a whole folder
shutil.copy(src / "a.txt", base / "a_copy.txt") # copy one file
shutil.move(str(src / "photo.jpg"), base / "photo.jpg")   # move (or rename)
(src / "b.txt").unlink()                        # delete one file
print("source now:", sorted(p.name for p in src.iterdir()))
print("backup:", sorted(p.name for p in backup.iterdir()))

for path in sorted(base.rglob("*")):            # walk every file and folder
    kind = "dir " if path.is_dir() else "file"
    print(kind, path.relative_to(base))

shutil.rmtree(backup)                           # delete a folder and everything in it: careful!
print("backup exists:", backup.exists())
shutil.rmtree(base)                             # clean up the lesson's temp folder
