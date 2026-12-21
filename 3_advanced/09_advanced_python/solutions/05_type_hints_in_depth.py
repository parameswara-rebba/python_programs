"""Solution: Type hints in depth

Try exercises/05_type_hints_in_depth.py yourself before reading this.
"""

from typing import Callable, Optional


def average(values: list[float]) -> Optional[float]:
    """Return the average, or None for an empty list."""
    if not values:
        return None
    return sum(values) / len(values)


def apply_all(funcs: list[Callable[[int], int]], value: int) -> list[int]:
    """Return [f(value) for every f in funcs]."""
    return [f(value) for f in funcs]


def hints_of(func) -> dict:
    """Return a dict of parameter name -> type name (as a string) for func, without 'return'.
    Hint: func.__annotations__ and t.__name__."""
    return {name: t.__name__ for name, t in func.__annotations__.items() if name != "return"}


def sample(name: str, age: int) -> str:
    return f"{name} {age}"


# ---- checking helpers: you do not need to change anything below this line ----
def check(name, func, expected):
    """Run func() and print PASS if it returns expected, otherwise FAIL."""
    try:
        got = func()
    except Exception as error:  # a crash counts as a FAIL, with the reason
        print(f"FAIL  {name}: raised {type(error).__name__}: {error}")
        return
    try:
        status = "PASS" if got == expected else "FAIL"
        print(f"{status}  {name}: got {got!r}, expected {expected!r}")
    except Exception as error:
        print(f"FAIL  {name}: raised {type(error).__name__}: {error}")


if __name__ == "__main__":
    check("average", lambda: average([1.0, 2.0, 3.0]), 2.0)
    check("average empty", lambda: average([]), None)
    check("apply_all", lambda: apply_all([lambda n: n + 1, lambda n: n * 10], 5), [6, 50])
    check("hints_of", lambda: hints_of(sample), {"name": "str", "age": "int"})
