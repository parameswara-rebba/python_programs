# Lesson: Context managers
# Run it from the repo root:  python 3_advanced/09_advanced_python/lessons/04_context_managers.py

"""A context manager sets something up and is guaranteed to clean it up: the with statement.
You have used one already: with open(...) as f."""

import time
from contextlib import contextmanager, suppress


class Timer:
    def __enter__(self):                        # runs at the start of the with block
        self.start = time.perf_counter()
        return self                             # this becomes the "as" variable

    def __exit__(self, exc_type, exc, tb):      # runs at the end, even after an error
        self.elapsed = time.perf_counter() - self.start
        print(f"  block took {self.elapsed:.4f}s")
        return False                            # False: do not hide errors


with Timer() as t:
    sum(range(500_000))


@contextmanager                                 # the easy way: a generator with one yield
def tag(name):
    print(f"<{name}>")
    try:
        yield
    finally:
        print(f"</{name}>")


with tag("p"):
    print("  some text")

try:
    with tag("div"):
        raise ValueError("oops")
except ValueError:
    print("the closing tag was still printed")

with suppress(FileNotFoundError):              # ignore one specific error
    open("this_file_does_not_exist.txt")
print("carried on")
