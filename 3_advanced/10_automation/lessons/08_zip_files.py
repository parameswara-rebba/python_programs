# Lesson: Zip files
# Run it from the repo root:  python 3_advanced/10_automation/lessons/08_zip_files.py

"""zipfile and shutil create and extract .zip archives: handy for backups."""

import shutil
import tempfile
import zipfile
from pathlib import Path

base = Path(tempfile.mkdtemp())
project = base / "project"
(project / "src").mkdir(parents=True)
(project / "README.md").write_text("# demo\n" * 50, encoding="utf-8")
(project / "src" / "main.py").write_text("print('hi')\n" * 50, encoding="utf-8")

archive = base / "backup.zip"
with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as zf:
    for path in project.rglob("*"):
        if path.is_file():
            zf.write(path, path.relative_to(project))       # second argument: the name inside the zip

with zipfile.ZipFile(archive) as zf:
    for info in zf.infolist():
        print(f"  {info.filename:<15} {info.file_size:>5} -> {info.compress_size:>4} bytes")
    print("README starts:", zf.read("README.md").decode("utf-8").splitlines()[0])
    zf.extractall(base / "restored")

print("restored:", sorted(p.relative_to(base / "restored").as_posix() for p in (base / "restored").rglob("*")))

made = shutil.make_archive(str(base / "quick"), "zip", project)   # one-line alternative
print("made", Path(made).name)
