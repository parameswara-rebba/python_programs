"""Solution: Threading and multiprocessing

Try exercises/09_threading_and_multiprocessing.py yourself before reading this.
"""

import threading
import time
from concurrent.futures import ThreadPoolExecutor


def slow_double(n):
    time.sleep(0.1)
    return n * 2


def double_all_concurrently(numbers):
    """Return [slow_double(n) for n in numbers], but run the calls in a ThreadPoolExecutor
    so the whole thing takes about 0.1s instead of 0.1s per number. Keep the order."""
    with ThreadPoolExecutor(max_workers=len(numbers) or 1) as pool:
        return list(pool.map(slow_double, numbers))


def safe_count(threads, times):
    """Start `threads` threads that each add 1 to a shared counter `times` times, using a Lock.
    Wait for them all and return the final count."""
    count = 0
    lock = threading.Lock()

    def work():
        nonlocal count
        for _ in range(times):
            with lock:
                count += 1

    workers = [threading.Thread(target=work) for _ in range(threads)]
    for w in workers:
        w.start()
    for w in workers:
        w.join()
    return count


def timed_double():
    start = time.perf_counter()
    result = double_all_concurrently([1, 2, 3, 4, 5, 6, 7, 8])
    return result, time.perf_counter() - start < 0.5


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
    check("double_all_concurrently (fast and in order)", timed_double, ([2, 4, 6, 8, 10, 12, 14, 16], True))
    check("safe_count", lambda: safe_count(4, 10_000), 40_000)
