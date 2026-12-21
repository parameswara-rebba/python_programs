"""Exercise: JSON files

Read lessons/06_json_files.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/07_files/exercises/06_json_files.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/06_json_files.py.
"""

import json
import tempfile
from pathlib import Path


def save_json(path, data):
    """Save data to path as JSON (indent=2)."""
    pass  # write your code here


def load_json(path, default=None):
    """Load JSON from path; return default if the file does not exist."""
    pass  # write your code here


def add_todo(path, task):
    """The file holds a JSON list of tasks (or does not exist yet). Add task and save. Return the list."""
    pass  # write your code here


def demo():
    path = Path(tempfile.mkdtemp()) / "todo.json"
    add_todo(path, "learn json")
    add_todo(path, "practise")
    return load_json(path)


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
    check("load missing", lambda: load_json("does_not_exist.json", {}), {})
    check("add_todo twice", demo, ["learn json", "practise"])
