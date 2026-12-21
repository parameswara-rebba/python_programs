"""Exercise: The __main__ guard

Read lessons/08_the_main_guard.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/08_errors_and_modules/exercises/08_the_main_guard.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/08_the_main_guard.py.
"""

import importlib.util
import tempfile
from pathlib import Path

MODULE_CODE = '''
def triple(n):
    return n * 3

RAN_MAIN = False

if __name__ == "__main__":
    RAN_MAIN = True
'''


def module_name_when(run_as_main):
    """Return the value __name__ has: '__main__' when a file is run directly (run_as_main is True),
    or 'tools' when a file called tools.py is imported."""
    pass  # write your code here


def import_tools():
    """Import a tools.py with MODULE_CODE and return (triple(4), RAN_MAIN)."""
    path = Path(tempfile.mkdtemp()) / "tools.py"
    path.write_text(MODULE_CODE, encoding="utf-8")
    spec = importlib.util.spec_from_file_location("tools", path)
    tools = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tools)
    return tools.triple(4), tools.RAN_MAIN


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
    check("run directly", lambda: module_name_when(True), "__main__")
    check("imported", lambda: module_name_when(False), "tools")
    check("imported module skips the guarded code", import_tools, (12, False))
