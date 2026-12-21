# Lesson: Enums
# Run it from the repo root:  python 3_advanced/09_advanced_python/lessons/08_enums.py

"""An Enum is a fixed set of named values. It is safer than passing around plain strings like "red"."""

from enum import Enum, IntEnum, auto


class Colour(Enum):
    RED = "red"
    GREEN = "green"
    BLUE = "blue"


print(Colour.RED, Colour.RED.name, Colour.RED.value)
print(Colour("green"))                      # look up by value
print(Colour["BLUE"])                       # look up by name
print([c.name for c in Colour])             # loop over all members
print(Colour.RED == Colour.RED, Colour.RED is Colour("red"))


class Status(Enum):
    TODO = auto()                           # auto() picks the values for you
    DOING = auto()
    DONE = auto()


def next_status(s: Status) -> Status:
    match s:
        case Status.TODO:
            return Status.DOING
        case _:
            return Status.DONE


print(next_status(Status.TODO))


class Priority(IntEnum):                    # IntEnum members also behave like ints
    LOW = 1
    HIGH = 3


print(Priority.HIGH > Priority.LOW, sorted([Priority.HIGH, Priority.LOW]))
