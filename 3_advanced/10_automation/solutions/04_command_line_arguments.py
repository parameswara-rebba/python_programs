"""Solution: Command line arguments

Try exercises/04_command_line_arguments.py yourself before reading this.
"""

import argparse


def build_parser():
    """Return an ArgumentParser for a 'greet' tool with:
      name           a required positional argument
      --times / -t   an int, default 1
      --shout        a flag (store_true)"""
    parser = argparse.ArgumentParser(description="Greet someone.")
    parser.add_argument("name")
    parser.add_argument("-t", "--times", type=int, default=1)
    parser.add_argument("--shout", action="store_true")
    return parser


def run(argv):
    """Parse argv (a list of strings) with build_parser() and return the greeting:
    'Hello, <name>!' repeated --times times joined by spaces, upper case if --shout."""
    args = build_parser().parse_args(argv)
    text = " ".join([f"Hello, {args.name}!"] * args.times)
    return text.upper() if args.shout else text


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
