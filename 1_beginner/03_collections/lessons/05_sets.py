# Lesson: Sets
# Run it from the repo root:  python 1_beginner/03_collections/lessons/05_sets.py

"""A set holds unique items with no order: {item, item, ...}. Fast membership tests."""

colours = {"red", "green", "red", "blue"}
print(colours)                      # duplicates are removed (order may vary)
print(len(colours), "green" in colours)

colours.add("yellow")
colours.discard("red")              # remove if present (no error if missing)
print(sorted(colours))              # sort to get a stable order for printing

empty = set()                       # {} would be an empty DICT, not a set

a = {1, 2, 3, 4}
b = {3, 4, 5}
print(a | b)        # union: in either      {1, 2, 3, 4, 5}
print(a & b)        # intersection: in both {3, 4}
print(a - b)        # difference: only in a {1, 2}
print(a ^ b)        # in one but not both   {1, 2, 5}
print({1, 2} <= a)  # subset: True

names = ["ana", "bo", "ana", "cy", "bo"]
print(len(set(names)), "unique names")
