# Lesson: For loops and range
# Run it from the repo root:  python 1_beginner/01_basics/lessons/09_for_loops_and_range.py

"""A for loop goes through the items of a sequence one by one. range() makes number sequences."""

for fruit in ["apple", "banana", "cherry"]:
    print("I like", fruit)

for letter in "hey":            # strings are sequences of characters
    print(letter)

print(list(range(5)))           # 0 1 2 3 4   (stops before 5)
print(list(range(2, 6)))        # 2 3 4 5
print(list(range(0, 20, 5)))    # 0 5 10 15   (step 5)
print(list(range(5, 0, -1)))    # 5 4 3 2 1   (counting down)

total = 0
for n in range(1, 101):         # add up 1..100
    total += n
print("Sum 1..100 =", total)

# enumerate() gives the position and the item
for position, colour in enumerate(["red", "green", "blue"], start=1):
    print(position, colour)

# zip() walks through two lists together
for name, score in zip(["Ada", "Alan"], [95, 88]):
    print(f"{name}: {score}")
