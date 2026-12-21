# Lesson: Reading line by line
# Run it from the repo root:  python 2_intermediate/07_files/lessons/03_reading_line_by_line.py

"""Loop over a file object to read one line at a time. This works even for files bigger than memory."""

import os
import tempfile

path = os.path.join(tempfile.mkdtemp(), "scores.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write("Ana 82\nBen 67\n\nCy 91\n# comment line\nDee 74\n")

total, count = 0, 0
with open(path, encoding="utf-8") as f:
    for line_number, line in enumerate(f, start=1):
        line = line.strip()                 # remove the newline and spaces
        if not line or line.startswith("#"):
            continue                        # skip blank lines and comments
        name, score = line.split()
        total += int(score)
        count += 1
        print(f"line {line_number}: {name} scored {score}")

print("average:", total / count)

with open(path, encoding="utf-8") as f:
    lines = f.read().splitlines()           # all lines, without newlines
print(lines)
