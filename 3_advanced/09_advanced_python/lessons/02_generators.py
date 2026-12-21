# Lesson: Generators
# Run it from the repo root:  python 3_advanced/09_advanced_python/lessons/02_generators.py

"""A generator function uses yield to produce values one at a time, pausing in between.
It is the easiest way to make an iterator, and it uses almost no memory."""


def countdown(n):
    while n > 0:
        yield n             # hand out a value and pause here
        n -= 1


gen = countdown(3)
print(next(gen), next(gen), next(gen))
print(list(countdown(5)))


def fibonacci():
    a, b = 0, 1
    while True:             # an infinite generator is fine: values are made only when asked for
        yield a
        a, b = b, a + b


for i, f in zip(range(10), fibonacci()):
    print(f, end=" ")
print()

squares = (n * n for n in range(1_000_000))   # generator expression: ( ) instead of [ ]
print(sum(squares))                            # never builds the million-item list


def read_records(lines):
    """Generators chain nicely into pipelines."""
    for line in lines:
        if line.strip():
            yield line.strip().upper()


print(list(read_records(["a", "", "b "])))
