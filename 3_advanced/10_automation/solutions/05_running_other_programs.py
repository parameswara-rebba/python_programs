"""Solution: Running other programs

Try exercises/05_running_other_programs.py yourself before reading this.
"""

import subprocess
import sys


def run_python(code):
    """Run `python -c code` and return what it printed, stripped."""
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    return result.stdout.strip()


def succeeded(code):
    """Run `python -c code` and return True if it exited with code 0."""
    return subprocess.run([sys.executable, "-c", code], capture_output=True).returncode == 0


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
    check("run_python", lambda: run_python("print(2 ** 10)"), "1024")
    check("succeeded yes", lambda: succeeded("x = 1"), True)
    check("succeeded no", lambda: succeeded("raise ValueError"), False)
