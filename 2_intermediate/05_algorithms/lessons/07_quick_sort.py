# Lesson: Quick sort
# Run it from the repo root:  python 2_intermediate/05_algorithms/lessons/07_quick_sort.py

"""Quick sort: pick a pivot, put smaller items left and bigger items right, sort both sides.
Average O(n log n). This is the easy-to-read version (it builds new lists)."""


def quick_sort(items):
    if len(items) <= 1:
        return items
    pivot = items[len(items) // 2]
    smaller = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    bigger = [x for x in items if x > pivot]
    print(f"  pivot {pivot}: {smaller} {equal} {bigger}")
    return quick_sort(smaller) + equal + quick_sort(bigger)


print(quick_sort([3, 6, 8, 10, 1, 2, 1]))
