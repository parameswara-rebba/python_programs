# Lesson: Lists
# Run it from the repo root:  python 1_beginner/03_collections/lessons/01_lists.py

"""A list is an ordered, changeable collection: [item, item, ...]."""

fruits = ["apple", "banana", "cherry"]
print(fruits, len(fruits))
print(fruits[0], fruits[-1])        # indexing works like strings

fruits[1] = "blueberry"             # lists CAN be changed in place
print(fruits)

mixed = [1, "two", 3.0, True, None] # any types can be mixed
empty = []
print(mixed, empty)

print("apple" in fruits)            # membership
print(fruits + ["date"])            # join two lists (makes a new list)
print([0] * 4)                      # repeat: [0, 0, 0, 0]

numbers = [4, 8, 15, 16, 23, 42]
print(sum(numbers), min(numbers), max(numbers))
print(sum(numbers) / len(numbers))  # average

for n in numbers:
    if n % 2 == 0:
        print(n, "is even")
