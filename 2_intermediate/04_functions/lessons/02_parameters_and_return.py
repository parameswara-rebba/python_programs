# Lesson: Parameters and return
# Run it from the repo root:  python 2_intermediate/04_functions/lessons/02_parameters_and_return.py

"""Functions take inputs (parameters) and give back outputs (return values). return ends the function."""


def add(a, b):
    return a + b


print(add(2, 3))


def divide(a, b):
    if b == 0:
        return None         # return early
    return a / b


print(divide(10, 4), divide(1, 0))


def stats(numbers):
    """Return several values at once (as a tuple)."""
    return min(numbers), max(numbers), sum(numbers) / len(numbers)


low, high, avg = stats([3, 9, 6])
print(low, high, avg)


def add_item(shopping, item):
    shopping.append(item)   # lists passed in can be changed by the function


my_list = ["milk"]
add_item(my_list, "bread")
print(my_list)              # ['milk', 'bread']


def calls_another(n):
    return add(n, square(n))    # functions can call other functions


def square(n):
    return n * n


print(calls_another(3))     # 3 + 9 = 12
