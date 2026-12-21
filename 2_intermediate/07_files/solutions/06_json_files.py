"""Solution: JSON files

Try exercises/06_json_files.py yourself before reading this.
"""

import json
import tempfile
from pathlib import Path


def save_json(path, data):
    """Save data to path as JSON (indent=2)."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def load_json(path, default=None):
    """Load JSON from path; return default if the file does not exist."""
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def add_todo(path, task):
    """The file holds a JSON list of tasks (or does not exist yet). Add task and save. Return the list."""
    todos = load_json(path, [])
    todos.append(task)
    save_json(path, todos)
    return todos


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
