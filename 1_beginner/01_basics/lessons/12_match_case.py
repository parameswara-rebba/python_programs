# Lesson: match / case
# Run it from the repo root:  python 1_beginner/01_basics/lessons/12_match_case.py

"""match / case (Python 3.10+) compares one value against several patterns."""


def describe(command):
    match command:
        case "start":
            return "Starting"
        case "stop" | "quit":                 # | means "or"
            return "Stopping"
        case _:                               # _ matches anything (like else)
            return f"Unknown command: {command}"


for cmd in ["start", "quit", "dance"]:
    print(cmd, "->", describe(cmd))


def where(point):
    match point:
        case (0, 0):
            return "at the origin"
        case (0, y):                          # captures the second value as y
            return f"on the y axis at {y}"
        case (x, 0):
            return f"on the x axis at {x}"
        case (x, y):
            return f"at {x}, {y}"


for p in [(0, 0), (0, 5), (3, 0), (2, 7)]:
    print(p, where(p))
