# Lesson: if / elif / else
# Run it from the repo root:  python 1_beginner/01_basics/lessons/07_if_elif_else.py

"""if / elif / else choose which block of code runs. Indentation (4 spaces) marks the block."""

temperature = 28

if temperature > 30:
    print("Hot")
elif temperature > 20:          # checked only if the first condition was False
    print("Warm")
elif temperature > 10:
    print("Cool")
else:                           # runs when nothing above was True
    print("Cold")

# Combine conditions with and / or / not
age, has_ticket = 20, True
if age >= 18 and has_ticket:
    print("You can enter")

# Nested if
number = -4
if number != 0:
    if number > 0:
        print("positive")
    else:
        print("negative")

# Conditional expression (one-line if)
label = "even" if number % 2 == 0 else "odd"
print(number, "is", label)

# Empty values count as False
name = ""
if not name:
    print("No name given")
