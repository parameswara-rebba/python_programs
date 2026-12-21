"""Solution: Generators

Try exercises/02_generators.py yourself before reading this.
"""

def evens(limit):
    """Yield the even numbers from 0 up to and including limit."""
    for n in range(0, limit + 1, 2):
        yield n


def repeat_each(items, times):
    """Yield every item times times in a row: (['a', 'b'], 2) -> a, a, b, b."""
    for item in items:
        for _ in range(times):
            yield item


def running_total(numbers):
    """Yield the running total after each number: [1, 2, 3] -> 1, 3, 6."""
    total = 0
    for n in numbers:
        total += n
        yield total


def take(n, iterable):
    """Return a list of the first n items of any iterable (even an infinite generator)."""
    result = []
    for item in iterable:
        if len(result) == n:
            break
        result.append(item)
    return result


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
