# Lesson: Docstrings and type hints
# Run it from the repo root:  python 2_intermediate/04_functions/lessons/10_docstrings_and_type_hints.py

"""Docstrings explain what a function does; type hints say what types it expects and returns.

Neither changes how the code runs, but they make code much easier to read and to check
with tools like your editor or mypy.
"""


def average(numbers: list[float]) -> float:
    """Return the average of numbers.

    Raises ValueError if numbers is empty.
    """
    if not numbers:
        raise ValueError("numbers must not be empty")
    return sum(numbers) / len(numbers)


def greet(name: str, times: int = 1) -> str:
    """Return a greeting for name, repeated times times."""
    return " ".join([f"Hi {name}!"] * times)


def find(items: list[str], target: str) -> int | None:     # int | None needs Python 3.10+
    """Return the index of target, or None if it is not in items."""
    return items.index(target) if target in items else None


print(average([1, 2, 3]))
print(greet("Ada", 2))
print(find(["a", "b"], "b"), find(["a"], "z"))

print(average.__doc__)              # the docstring is stored on the function
print(greet.__annotations__)        # so are the type hints
help(find)                          # help() shows both
