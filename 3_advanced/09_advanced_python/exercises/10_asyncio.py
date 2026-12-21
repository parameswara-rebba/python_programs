"""Exercise: Asyncio

Read lessons/10_asyncio.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/09_advanced_python/exercises/10_asyncio.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/10_asyncio.py.
"""

import asyncio
import time


async def fetch(n):
    await asyncio.sleep(0.1)
    return n * n


async def fetch_all(numbers):
    """Return [await fetch(n) ...] for every number, but run them at the same time with asyncio.gather."""
    pass  # write your code here


async def first_or_default(coro, timeout, default):
    """Await coro, but if it takes longer than timeout seconds return default. Use asyncio.wait_for."""
    pass  # write your code here


def timed_fetch_all():
    start = time.perf_counter()
    result = asyncio.run(fetch_all([1, 2, 3, 4, 5]))
    return result, time.perf_counter() - start < 0.4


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
    check("fetch_all (fast and in order)", timed_fetch_all, ([1, 4, 9, 16, 25], True))
    check("first_or_default slow", lambda: asyncio.run(first_or_default(asyncio.sleep(2, "late"), 0.1, "default")), "default")
    check("first_or_default fast", lambda: asyncio.run(first_or_default(asyncio.sleep(0, "quick"), 1, "default")), "quick")
