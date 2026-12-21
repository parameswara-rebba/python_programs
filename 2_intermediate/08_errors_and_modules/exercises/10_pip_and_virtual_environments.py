"""Exercise: Pip and virtual environments

Read lessons/10_pip_and_virtual_environments.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/08_errors_and_modules/exercises/10_pip_and_virtual_environments.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/10_pip_and_virtual_environments.py.
"""

def parse_requirement(line):
    """'requests==2.32.3' -> ('requests', '2.32.3'). A line without '==' -> (name, None)."""
    pass  # write your code here


def read_requirements(text):
    """Turn the text of a requirements.txt into a dict name -> version.
    Skip blank lines and lines starting with '#'."""
    pass  # write your code here


def activate_command(shell):
    """Return the command that activates .venv: 'git bash' -> 'source .venv/Scripts/activate',
    'powershell' -> '.venv\\Scripts\\Activate.ps1', 'mac' -> 'source .venv/bin/activate'."""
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
    check("parse_requirement", lambda: parse_requirement("requests==2.32.3"), ("requests", "2.32.3"))
    check("parse_requirement no version", lambda: parse_requirement("pytest"), ("pytest", None))
    check("read_requirements", lambda: read_requirements("# deps\nflask==3.0.0\n\npytest\n"), {"flask": "3.0.0", "pytest": None})
    check("activate git bash", lambda: activate_command("git bash"), "source .venv/Scripts/activate")
