# Lesson: Dictionaries
# Run it from the repo root:  python 1_beginner/03_collections/lessons/06_dictionaries.py

"""A dictionary maps keys to values: {key: value, ...}. Look things up by key, not by position."""

ages = {"Ada": 36, "Alan": 41}
print(ages["Ada"])                  # look up by key
ages["Grace"] = 85                  # add a new key
ages["Ada"] = 37                    # change a value
del ages["Alan"]                    # remove a key
print(ages, len(ages))

print("Ada" in ages)                # checks KEYS: True
print(ages.get("Bob"))              # .get returns None instead of raising KeyError
print(ages.get("Bob", 0))           # ...or a default you choose

person = {
    "name": "Ravi",
    "languages": ["Python", "SQL"], # values can be any type
    "address": {"city": "Pune"},    # even another dict
}
print(person["address"]["city"])
print(person["languages"][0])

# Keys must be immutable (str, int, tuple...). Values can be anything.
squares = {n: n * n for n in range(1, 4)}   # dict comprehension: {1: 1, 2: 4, 3: 9}
print(squares)
