# Lesson: Lambda
# Run it from the repo root:  python 2_intermediate/04_functions/lessons/06_lambda.py

"""lambda makes a small, nameless function in one expression: lambda parameters: result"""

square = lambda n: n * n            # same as: def square(n): return n * n
print(square(5))

add = lambda a, b: a + b
print(add(2, 3))

# Lambdas shine as short "key" functions passed to other functions
people = [("Ana", 31), ("Ben", 25), ("Cy", 40)]
print(sorted(people, key=lambda p: p[1]))           # sort by age
print(max(people, key=lambda p: p[1]))              # oldest
print(min(["kiwi", "fig", "banana"], key=lambda w: len(w)))

words = ["banana", "Apple", "cherry"]
print(sorted(words, key=lambda w: w.lower()))

# If a lambda gets long or is used in many places, write a normal def instead.
