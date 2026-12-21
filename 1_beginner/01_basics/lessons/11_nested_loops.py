# Lesson: Nested loops
# Run it from the repo root:  python 1_beginner/01_basics/lessons/11_nested_loops.py

"""A loop inside a loop: the inner loop runs completely for every round of the outer loop."""

for row in range(1, 4):
    for col in range(1, 4):
        print(row * col, end="\t")
    print()                         # new line after each row

# A right-angled triangle of stars
for size in range(1, 5):
    print("*" * size)

# All pairs from two lists
for colour in ["red", "blue"]:
    for size in ["S", "M"]:
        print(colour, size)

# break only leaves the innermost loop
for i in range(3):
    for j in range(3):
        if j == 1:
            break
        print("i =", i, "j =", j)
