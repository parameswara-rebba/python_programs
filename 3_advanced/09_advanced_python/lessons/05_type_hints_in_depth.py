# Lesson: Type hints in depth
# Run it from the repo root:  python 3_advanced/09_advanced_python/lessons/05_type_hints_in_depth.py

"""Type hints describe the types your code expects. Python ignores them at runtime, but editors and
checkers (like mypy) use them to find bugs before you run anything."""

from typing import Callable, Iterable, Optional, TypedDict, Union

count: int = 0
names: list[str] = ["Ana", "Ben"]
scores: dict[str, float] = {"Ana": 9.5}
point: tuple[int, int] = (3, 4)


def find(items: list[str], target: str) -> Optional[int]:   # Optional[int] = int | None
    return items.index(target) if target in items else None


def total(values: Iterable[float]) -> float:               # any iterable of numbers
    return sum(values)


def apply(func: Callable[[int], int], value: int) -> int:  # a function taking int, returning int
    return func(value)


def describe(value: Union[int, str]) -> str:               # either type (also written int | str)
    return f"{value!r} is {type(value).__name__}"


class Movie(TypedDict):                                    # the shape of a dict
    title: str
    year: int


m: Movie = {"title": "Up", "year": 2009}
print(find(names, "Ben"), total([1.5, 2.5]), apply(lambda n: n * 2, 21), describe("x"), m)
print(find.__annotations__)

# Install a checker with: python -m pip install mypy   then run: mypy your_file.py
