# Lesson: Closures
# Run it from the repo root:  python 2_intermediate/04_functions/lessons/09_closures.py

"""A closure is an inner function that remembers variables from the function that made it."""


def make_multiplier(factor):
    def multiply(n):
        return n * factor       # factor is remembered after make_multiplier returns
    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)
print(double(10), triple(10))


def make_counter():
    count = 0

    def counter():
        nonlocal count          # needed to change the remembered variable
        count += 1
        return count

    return counter


a = make_counter()
b = make_counter()              # each counter has its own count
print(a(), a(), a(), b())


def make_greeter(greeting):
    return lambda name: f"{greeting}, {name}!"


hi = make_greeter("Hi")
print(hi("Ada"))
