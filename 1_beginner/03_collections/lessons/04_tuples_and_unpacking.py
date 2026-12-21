# Lesson: Tuples and unpacking
# Run it from the repo root:  python 1_beginner/03_collections/lessons/04_tuples_and_unpacking.py

"""A tuple is like a list that cannot change: (item, item, ...). Great for fixed groups of values."""

point = (3, 4)
person = ("Ada", 36, "London")
print(point[0], person[-1], len(person))
# point[0] = 5  -> TypeError: tuples are immutable

single = (5,)               # a one-item tuple needs a comma
print(type(single).__name__)

# Unpacking: pull the values out into variables
x, y = point
name, age, city = person
print(x, y, name, age, city)

first, *rest = [1, 2, 3, 4]     # * collects the rest into a list
print(first, rest)

# Functions can return several values (as a tuple)
def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([7, 2, 9])
print(low, high)

# Tuples can be dictionary keys (lists cannot)
distances = {("Delhi", "Mumbai"): 1400}
print(distances[("Delhi", "Mumbai")])
