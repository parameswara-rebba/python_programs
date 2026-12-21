# Lesson: Higher order functions
# Run it from the repo root:  python 2_intermediate/04_functions/lessons/07_higher_order_functions.py

"""Functions are values: pass them to other functions, return them, store them. map, filter, sorted, any, all."""


def shout(text):
    return text.upper() + "!"


def apply(func, value):         # a "higher-order" function: it takes a function
    return func(value)


print(apply(shout, "hi"))
print(apply(len, "hello"))

numbers = [1, 2, 3, 4, 5, 6]
print(list(map(lambda n: n * 10, numbers)))         # apply to every item
print(list(filter(lambda n: n % 2 == 0, numbers)))  # keep items where it is True
print([n * 10 for n in numbers])                    # comprehensions often read better

print(any(n > 5 for n in numbers))                  # True if at least one is True
print(all(n > 0 for n in numbers))                  # True if every one is True

operations = {"double": lambda x: x * 2, "negate": lambda x: -x}   # functions in a dict
for name, op in operations.items():
    print(name, op(7))

from functools import reduce
print(reduce(lambda a, b: a * b, numbers))          # combine all items: 720
