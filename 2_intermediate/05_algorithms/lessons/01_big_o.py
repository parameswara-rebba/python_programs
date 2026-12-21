# Lesson: Big-O
# Run it from the repo root:  python 2_intermediate/05_algorithms/lessons/01_big_o.py

"""Big-O describes how the work grows as the input grows. It helps you pick the faster approach.

O(1)        constant      a dict lookup, list[i]
O(log n)    logarithmic   binary search (halve the problem each step)
O(n)        linear        one loop over the data
O(n log n)                good sorting algorithms (merge sort, sorted())
O(n^2)      quadratic     a loop inside a loop over the same data
"""

import time


def has_duplicate_slow(items):          # O(n^2): compares every pair
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                return True
    return False


def has_duplicate_fast(items):          # O(n): one pass with a set
    seen = set()
    for item in items:
        if item in seen:
            return True
        seen.add(item)
    return False


data = list(range(3000))                # no duplicates: the worst case
for func in (has_duplicate_slow, has_duplicate_fast):
    start = time.perf_counter()
    func(data)
    print(f"{func.__name__}: {time.perf_counter() - start:.4f} seconds")

big = list(range(1_000_000))
start = time.perf_counter(); 999_999 in big; t_list = time.perf_counter() - start
big_set = set(big)
start = time.perf_counter(); 999_999 in big_set; t_set = time.perf_counter() - start
print(f"'in' on a list: {t_list:.6f}s   'in' on a set: {t_set:.6f}s")
