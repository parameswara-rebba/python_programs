# Lesson: Walking folders
# Run it from the repo root:  python 3_advanced/10_automation/lessons/02_walking_folders.py

"""Go through every file in a folder tree: Path.rglob or os.walk."""

import os
import tempfile
from pathlib import Path

base = Path(tempfile.mkdtemp())
for name in ["a.txt", "docs/b.txt", "docs/c.pdf", "docs/old/d.txt", "img/e.png"]:
    path = base / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("x" * len(name), encoding="utf-8")

print("All .txt files:")
for path in sorted(base.rglob("*.txt")):
    print("  ", path.relative_to(base).as_posix(), path.stat().st_size, "bytes")

print("os.walk, folder by folder:")
for folder, subfolders, files in os.walk(base):
    depth = len(Path(folder).relative_to(base).parts)
    print("  " * depth + (Path(folder).name + "/"), sorted(files))

total = sum(p.stat().st_size for p in base.rglob("*") if p.is_file())
print("Total size:", total, "bytes")

biggest = max((p for p in base.rglob("*") if p.is_file()), key=lambda p: p.stat().st_size)
print("Biggest file:", biggest.name)
