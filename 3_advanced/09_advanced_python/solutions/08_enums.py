"""Solution: Enums

Try exercises/08_enums.py yourself before reading this.
"""

from enum import Enum


# Make an Enum called Direction with members NORTH, EAST, SOUTH, WEST whose values are 'N', 'E', 'S', 'W'.
class Direction(Enum):
    NORTH = "N"
    EAST = "E"
    SOUTH = "S"
    WEST = "W"


def turn_right(d):
    """NORTH -> EAST -> SOUTH -> WEST -> NORTH."""
    order = list(Direction)
    return order[(order.index(d) + 1) % len(order)]


def from_letter(letter):
    """'S' -> Direction.SOUTH."""
    return Direction(letter)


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
