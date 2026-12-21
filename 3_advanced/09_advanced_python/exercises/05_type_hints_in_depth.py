"""Exercise: Type hints in depth

Read lessons/05_type_hints_in_depth.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/09_advanced_python/exercises/05_type_hints_in_depth.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/05_type_hints_in_depth.py.
"""

from typing import Callable, Optional


def average(values: list[float]) -> Optional[float]:
    """Return the average, or None for an empty list."""
    pass  # write your code here


def apply_all(funcs: list[Callable[[int], int]], value: int) -> list[int]:
    """Return [f(value) for every f in funcs]."""
    pass  # write your code here


def hints_of(func) -> dict:
    """Return a dict of parameter name -> type name (as a string) for func, without 'return'.
    Hint: func.__annotations__ and t.__name__."""
    pass  # write your code here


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
