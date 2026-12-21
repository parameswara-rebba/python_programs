# Lesson: Linear search
# Run it from the repo root:  python 2_intermediate/05_algorithms/lessons/02_linear_search.py

"""Linear search checks items one by one from the start. Works on any list, sorted or not. O(n)."""


def linear_search(items, target):
    for index, item in enumerate(items):
        if item == target:
            return index        # found: stop early
    return -1                   # looked at everything: not there


names = ["Ravi", "Ana", "Ben", "Cy"]
print(linear_search(names, "Ben"))     # 2
print(linear_search(names, "Zed"))     # -1

# Python's built-in ways do the same kind of search for you:
print("Ben" in names)
print(names.index("Ben"))


def find_all(items, target):
    """Return every position where target appears."""
    return [i for i, item in enumerate(items) if item == target]


print(find_all([1, 3, 1, 2, 1], 1))    # [0, 2, 4]
