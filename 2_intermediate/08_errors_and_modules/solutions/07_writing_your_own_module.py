"""Solution: Writing your own module

Try exercises/07_writing_your_own_module.py yourself before reading this.
"""

import tempfile
import importlib
import sys
from pathlib import Path


def create_module(folder, name, code):
    """Write code into folder/<name>.py so that it can be imported. Return the Path of the file."""
    path = Path(folder) / f"{name}.py"
    path.write_text(code, encoding="utf-8")
    return path


def import_and_call():
    """Create a module 'greetings' (with a function hello(name) returning 'Hello, <name>') in a temp
    folder, import it, and return greetings.hello('Ada')."""
    folder = tempfile.mkdtemp()
    create_module(folder, "greetings", "def hello(name):\n    return 'Hello, ' + name\n")
    sys.path.insert(0, folder)              # let Python find modules in that folder
    greetings = importlib.import_module("greetings")
    return greetings.hello("Ada")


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
    check("import your own module", import_and_call, "Hello, Ada")
