# Lesson: With and file modes
# Run it from the repo root:  python 2_intermediate/07_files/lessons/02_with_and_file_modes.py

"""with open(...) closes the file for you, even if an error happens. Modes choose what you can do.

"r"  read (error if missing)      "w"  write (creates / EMPTIES the file)
"a"  append to the end            "x"  create, error if it already exists
"rb"/"wb"  binary (bytes, for images etc.)
"""

import os
import tempfile

path = os.path.join(tempfile.mkdtemp(), "log.txt")

with open(path, "w", encoding="utf-8") as f:
    f.write("first\n")
# the file is closed here automatically

with open(path, "a", encoding="utf-8") as f:   # add without erasing
    f.write("second\n")
    print("third", file=f)                     # print() can write to a file too

with open(path, encoding="utf-8") as f:
    print(f.read())

try:
    with open(path, "x", encoding="utf-8") as f:
        pass
except FileExistsError:
    print("'x' refuses to overwrite an existing file")

try:
    with open(path + ".missing", encoding="utf-8") as f:
        pass
except FileNotFoundError as e:
    print("FileNotFoundError:", type(e).__name__)

with open(path, "rb") as f:                     # binary mode gives bytes
    print(f.read()[:10])
