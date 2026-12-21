# Lesson: CSV files
# Run it from the repo root:  python 2_intermediate/07_files/lessons/05_csv_files.py

"""CSV (comma-separated values) files hold tables. The csv module reads and writes them correctly."""

import csv
import tempfile
from pathlib import Path

path = Path(tempfile.mkdtemp()) / "people.csv"

rows = [
    {"name": "Ana", "city": "Pune", "age": 31},
    {"name": "Ben", "city": "New York, NY", "age": 25},   # a comma inside a value is handled
]
with open(path, "w", newline="", encoding="utf-8") as f:    # newline="" is needed for csv
    writer = csv.DictWriter(f, fieldnames=["name", "city", "age"])
    writer.writeheader()
    writer.writerows(rows)

print(path.read_text(encoding="utf-8"))

with open(path, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):                   # each row is a dict
        print(row["name"], "is", row["age"])         # note: every value is read back as a str

with open(path, newline="", encoding="utf-8") as f:
    reader = csv.reader(f)                           # rows as plain lists
    header = next(reader)
    print("header:", header)
    ages = [int(row[2]) for row in reader]
print("average age:", sum(ages) / len(ages))
