"""Solution: Pip and virtual environments

Try exercises/10_pip_and_virtual_environments.py yourself before reading this.
"""

def parse_requirement(line):
    """'requests==2.32.3' -> ('requests', '2.32.3'). A line without '==' -> (name, None)."""
    if "==" in line:
        name, version = line.strip().split("==")
        return name, version
    return line.strip(), None


def read_requirements(text):
    """Turn the text of a requirements.txt into a dict name -> version.
    Skip blank lines and lines starting with '#'."""
    result = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        name, version = parse_requirement(line)
        result[name] = version
    return result


def activate_command(shell):
    """Return the command that activates .venv: 'git bash' -> 'source .venv/Scripts/activate',
    'powershell' -> '.venv\\Scripts\\Activate.ps1', 'mac' -> 'source .venv/bin/activate'."""
    return {
        "git bash": "source .venv/Scripts/activate",
        "powershell": ".venv\\Scripts\\Activate.ps1",
        "mac": "source .venv/bin/activate",
    }[shell]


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
