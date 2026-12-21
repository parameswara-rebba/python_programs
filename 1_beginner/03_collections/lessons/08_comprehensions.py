# Lesson: Comprehensions
# Run it from the repo root:  python 1_beginner/03_collections/lessons/08_comprehensions.py

"""Comprehensions build a list, set or dict from a loop in one line."""

squares = [n * n for n in range(1, 6)]
print(squares)                                  # [1, 4, 9, 16, 25]

# The same thing with a normal loop:
squares_loop = []
for n in range(1, 6):
    squares_loop.append(n * n)
print(squares == squares_loop)

evens = [n for n in range(10) if n % 2 == 0]    # with a filter
print(evens)

labels = ["even" if n % 2 == 0 else "odd" for n in range(4)]   # if/else goes BEFORE for
print(labels)

words = ["apple", "Banana", "cherry"]
print([w.upper() for w in words])
print({w[0].lower() for w in words})            # set comprehension
print({w: len(w) for w in words})               # dict comprehension

pairs = [(x, y) for x in range(2) for y in range(3)]   # two loops
print(pairs)

total = sum(n * n for n in range(1, 6))         # generator expression: no brackets needed inside sum()
print(total)
