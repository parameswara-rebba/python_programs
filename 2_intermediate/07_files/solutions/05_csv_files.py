"""Solution: CSV files

Try exercises/05_csv_files.py yourself before reading this.
"""

import csv
import tempfile
from pathlib import Path


def write_scores(path, scores):
    """scores is a dict name -> score. Write a CSV with header 'name,score' and one row per name."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "score"])
        for name, score in scores.items():
            writer.writerow([name, score])


def read_scores(path):
    """Read that CSV back into a dict name -> score (score as an int)."""
    with open(path, newline="", encoding="utf-8") as f:
        return {row["name"]: int(row["score"]) for row in csv.DictReader(f)}


def column_total(path, column):
    """Return the sum of a numeric column (by header name) in a CSV file."""
    with open(path, newline="", encoding="utf-8") as f:
        return sum(float(row[column]) for row in csv.DictReader(f))


def demo():
    path = Path(tempfile.mkdtemp()) / "scores.csv"
    write_scores(path, {"Ana": 82, "Ben": 67})
    return read_scores(path), column_total(path, "score")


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
    check("write, read and total", demo, ({"Ana": 82, "Ben": 67}, 149.0))
