# Lesson: Decorators
# Run it from the repo root:  python 3_advanced/09_advanced_python/lessons/03_decorators.py

"""A decorator wraps a function to add behaviour (timing, logging, checking) without changing its code.
@decorator above a def is short for: func = decorator(func)."""

import functools
import time


def shout(func):
    @functools.wraps(func)                  # keeps the original name and docstring
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)      # call the original
        return result.upper() + "!"
    return wrapper


@shout
def greet(name):
    """Say hello."""
    return f"hello {name}"


print(greet("ada"), "|", greet.__name__, "|", greet.__doc__)


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"  {func.__name__} took {time.perf_counter() - start:.4f}s")
        return result
    return wrapper


@timer
def slow_sum(n):
    return sum(range(n))


print(slow_sum(1_000_000))


def repeat(times):                          # a decorator that takes arguments: one more layer
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(times)]
        return wrapper
    return decorator


@repeat(3)
def roll():
    return "dice"


print(roll())


@functools.lru_cache(maxsize=None)          # a built-in decorator: remembers previous results
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(80))                              # instant, thanks to the cache
