"""Exercise: os and the environment

Read lessons/01_os_and_environment.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/10_automation/exercises/01_os_and_environment.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/01_os_and_environment.py.
"""

import os


def get_setting(name, default):
    """Return environment variable name, or default if it is not set."""
    pass  # write your code here


def get_int_setting(name, default):
    """Like get_setting, but return an int. If the value is not a valid number, return default."""
    pass  # write your code here


def path_folders():
    """Return the PATH environment variable split into a list of folders (use os.pathsep)."""
    pass  # write your code here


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
    os.environ["COURSE_LEVEL"] = "advanced"
    os.environ["COURSE_WEEK"] = "10"
    os.environ["COURSE_BAD"] = "ten"
    check("get_setting set", lambda: get_setting("COURSE_LEVEL", "x"), "advanced")
    check("get_setting missing", lambda: get_setting("COURSE_NOPE", "x"), "x")
    check("get_int_setting", lambda: get_int_setting("COURSE_WEEK", 0), 10)
    check("get_int_setting bad", lambda: get_int_setting("COURSE_BAD", 0), 0)
    check("path_folders is a list", lambda: isinstance(path_folders(), list) and len(path_folders()) > 0, True)
