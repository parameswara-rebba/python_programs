"""Exercise: Enums

Read lessons/08_enums.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/09_advanced_python/exercises/08_enums.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/08_enums.py.
"""

from enum import Enum


# Make an Enum called Direction with members NORTH, EAST, SOUTH, WEST whose values are 'N', 'E', 'S', 'W'.
pass  # write your code here


def turn_right(d):
    """NORTH -> EAST -> SOUTH -> WEST -> NORTH."""
    pass  # write your code here


def from_letter(letter):
    """'S' -> Direction.SOUTH."""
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
    check("values", lambda: [d.value for d in Direction], ["N", "E", "S", "W"])
    check("turn_right", lambda: turn_right(Direction.NORTH).name, "EAST")
    check("turn_right wraps", lambda: turn_right(Direction.WEST).name, "NORTH")
    check("from_letter", lambda: from_letter("S").name, "SOUTH")
