# Lesson: Variables
# Run it from the repo root:  python 1_beginner/01_basics/lessons/02_variables.py

"""A variable is a name that points to a value. Create one with =."""

name = "Ada"
age = 36
print(name, "is", age)

age = age + 1           # a variable can be given a new value
print("Next year:", age)

age += 1                # short form of age = age + 1 (also -=, *=, /=)
print("After that:", age)

x, y = 10, 20           # several variables in one line
x, y = y, x             # swap two values
print("x =", x, "y =", y)

a = b = 0               # the same value for two names
print(a, b)

# Naming rules: letters, digits and _, cannot start with a digit, case matters.
# Style: use lower_case_with_underscores, and names that say what the value means.
total_price = 99.5
TAX_RATE = 0.18         # ALL CAPS is a convention for values that never change
print("Tax:", total_price * TAX_RATE)
