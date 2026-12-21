# Lesson: JSON files
# Run it from the repo root:  python 2_intermediate/07_files/lessons/06_json_files.py

"""JSON stores dicts and lists as text. Great for settings and saving program data."""

import json
import tempfile
from pathlib import Path

data = {
    "name": "Ana",
    "age": 31,
    "skills": ["python", "sql"],
    "active": True,
    "manager": None,
}

text = json.dumps(data, indent=2)           # Python -> JSON text
print(text)                                 # True -> true, None -> null
back = json.loads(text)                     # JSON text -> Python
print(back == data, type(back).__name__)

path = Path(tempfile.mkdtemp()) / "settings.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)            # straight to a file
with open(path, encoding="utf-8") as f:
    loaded = json.load(f)                   # straight from a file
print(loaded["skills"])

# JSON keys are always strings, and tuples become lists:
print(json.loads(json.dumps({1: (2, 3)})))  # {'1': [2, 3]}
