# Lesson: Binary search
# Run it from the repo root:  python 2_intermediate/05_algorithms/lessons/03_binary_search.py

"""Binary search finds an item in a SORTED list by halving the search range each step. O(log n)."""


def binary_search(items, target):
    low, high = 0, len(items) - 1
    steps = 0
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        if items[mid] == target:
            print(f"  found after {steps} steps")
            return mid
        if items[mid] < target:
            low = mid + 1               # target is in the right half
        else:
            high = mid - 1              # target is in the left half
    print(f"  not found after {steps} steps")
    return -1


numbers = list(range(0, 1_000_000, 2))  # 500,000 sorted even numbers
print(binary_search(numbers, 777_776))
print(binary_search(numbers, 3))

# The bisect module has binary search built in
import bisect
print(bisect.bisect_left(numbers, 777_776))
