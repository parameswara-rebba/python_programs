"""Exercise: Command line arguments

Read lessons/04_command_line_arguments.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/10_automation/exercises/04_command_line_arguments.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/04_command_line_arguments.py.
"""

import argparse


def build_parser():
    """Return an ArgumentParser for a 'greet' tool with:
      name           a required positional argument
      --times / -t   an int, default 1
      --shout        a flag (store_true)"""
    pass  # write your code here


def run(argv):
    """Parse argv (a list of strings) with build_parser() and return the greeting:
    'Hello, <name>!' repeated --times times joined by spaces, upper case if --shout."""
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
    check("simple", lambda: run(["Ada"]), "Hello, Ada!")
    check("times", lambda: run(["Ada", "--times", "2"]), "Hello, Ada! Hello, Ada!")
    check("shout", lambda: run(["Ada", "--shout"]), "HELLO, ADA!")
    check("short option", lambda: run(["Bo", "-t", "3"]), "Hello, Bo! Hello, Bo! Hello, Bo!")
