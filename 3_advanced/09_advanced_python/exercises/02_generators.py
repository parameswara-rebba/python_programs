"""Exercise: Generators

Read lessons/02_generators.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/09_advanced_python/exercises/02_generators.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/02_generators.py.
"""

def evens(limit):
    """Yield the even numbers from 0 up to and including limit."""
    pass  # write your code here


def repeat_each(items, times):
    """Yield every item times times in a row: (['a', 'b'], 2) -> a, a, b, b."""
    pass  # write your code here


def running_total(numbers):
    """Yield the running total after each number: [1, 2, 3] -> 1, 3, 6."""
    pass  # write your code here


def take(n, iterable):
    """Return a list of the first n items of any iterable (even an infinite generator)."""
    pass  # write your code here


def naturals():
    n = 1
    while True:
        yield n
        n += 1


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
    check("evens", lambda: list(evens(6)), [0, 2, 4, 6])
    check("repeat_each", lambda: list(repeat_each(["a", "b"], 2)), ["a", "a", "b", "b"])
    check("running_total", lambda: list(running_total([1, 2, 3])), [1, 3, 6])
    check("take from infinite", lambda: take(3, naturals()), [1, 2, 3])
