# Lesson: Defining functions
# Run it from the repo root:  python 2_intermediate/04_functions/lessons/01_defining_functions.py

"""A function is a named, reusable block of code. Define it with def, run it by calling it with ()."""


def say_hello():
    print("Hello!")


say_hello()             # call it
say_hello()             # ...as many times as you like


def greet(name):        # name is a parameter
    print(f"Hello, {name}!")


greet("Ada")            # "Ada" is the argument
greet("Alan")


def square(n):
    return n * n        # return sends a value back to the caller


result = square(7)
print(result, square(3) + square(4))


def no_return():
    x = 1               # no return statement...


print(no_return())      # ...so the function returns None

# Why functions? Name a piece of logic once, reuse it, test it on its own,
# and keep each piece small enough to understand.
