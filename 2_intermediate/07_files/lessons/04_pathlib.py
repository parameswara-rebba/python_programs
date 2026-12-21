# Lesson: Pathlib
# Run it from the repo root:  python 2_intermediate/07_files/lessons/04_pathlib.py

"""pathlib.Path is the modern way to work with file paths. It works on Windows, Mac and Linux."""

import tempfile
from pathlib import Path

base = Path(tempfile.mkdtemp())
report = base / "reports" / "2026" / "summary.txt"   # build paths with /
print(report.name)          # summary.txt
print(report.stem)          # summary
print(report.suffix)        # .txt
print(report.parent.name)   # 2026

report.parent.mkdir(parents=True, exist_ok=True)     # create folders
report.write_text("all good\n", encoding="utf-8")    # quick write
print(report.read_text(encoding="utf-8"))            # quick read
print(report.exists(), report.is_file(), report.parent.is_dir())

(base / "reports" / "a.csv").write_text("x", encoding="utf-8")
for p in sorted((base / "reports").iterdir()):       # list a folder
    print("  ", p.name, "(folder)" if p.is_dir() else "(file)")
print([p.name for p in base.rglob("*.txt")])         # search all sub-folders

renamed = report.with_suffix(".md")
report.rename(renamed)
print(renamed.exists(), report.exists())
print("current folder:", Path.cwd().name, "| home:", Path.home().name != "")
