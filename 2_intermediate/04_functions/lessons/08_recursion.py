# Lesson: Recursion
# Run it from the repo root:  python 2_intermediate/04_functions/lessons/08_recursion.py

"""A recursive function calls itself on a smaller problem until it reaches a simple base case."""


def countdown(n):
    if n == 0:                  # base case: stop here
        print("Go!")
        return
    print(n)
    countdown(n - 1)            # recursive case: a smaller problem


countdown(3)


def factorial(n):
    # 5! = 5 * 4!   and   0! = 1
    if n == 0:
        return 1
    return n * factorial(n - 1)


print(factorial(5))


def sum_list(items):
    if not items:               # empty list: sum is 0
        return 0
    return items[0] + sum_list(items[1:])


print(sum_list([1, 2, 3, 4]))

# Without a base case the function would call itself forever; Python stops it
# with RecursionError after about 1000 calls.
import sys
print("recursion limit:", sys.getrecursionlimit())
