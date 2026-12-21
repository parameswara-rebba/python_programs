# Lesson: Type conversion
# Run it from the repo root:  python 1_beginner/01_basics/lessons/04_type_conversion.py

"""Convert between types with int(), float(), str() and bool()."""

print(int("42") + 1)        # text -> int: 43
print(float("3.5") * 2)     # text -> float: 7.0
print(str(10) + " apples")  # int -> text, so it can be joined with +
print(int(3.99))            # float -> int cuts off the decimals: 3
print(round(3.99))          # round() rounds instead: 4
print(int("  7  "))         # spaces around the number are fine

# int("3.5") and int("abc") raise ValueError: the text must be a whole number.
try:
    int("abc")
except ValueError as error:
    print("ValueError:", error)

# input() always returns a str, so convert it before doing maths:
typed = "21"                # pretend the user typed 21
print(int(typed) * 2)

print(list("abc"))          # a string -> a list of characters
print(int("ff", 16))        # text in base 16 -> 255
