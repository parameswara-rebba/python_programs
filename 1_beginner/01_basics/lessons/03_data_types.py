# Lesson: Data types
# Run it from the repo root:  python 1_beginner/01_basics/lessons/03_data_types.py

"""Every value has a type. The basic ones: int, float, str, bool and None."""

whole = 42                  # int: whole numbers, any size
decimal = 3.14              # float: numbers with a decimal point
text = "hello"              # str: text, in single or double quotes
flag = True                 # bool: True or False
nothing = None              # None: "no value"

for value in (whole, decimal, text, flag, nothing):
    print(repr(value), "is of type", type(value).__name__)

print(isinstance(42, int))      # check a type: True
print(7 / 2, type(7 / 2))       # / always gives a float: 3.5
print(7 // 2, type(7 // 2))     # // gives a whole number (rounded down): 3
print(0.1 + 0.2)                # floats are approximate: 0.30000000000000004
print(round(0.1 + 0.2, 2))      # round() to tidy up: 0.3
print(2 ** 100)                 # ints never overflow
print(bool(0), bool(""), bool([]), bool(None))   # "empty" values are False
print(bool(5), bool("hi"))                       # everything else is True
