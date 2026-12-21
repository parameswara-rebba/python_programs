# Lesson: Bubble sort
# Run it from the repo root:  python 2_intermediate/05_algorithms/lessons/04_bubble_sort.py

"""Bubble sort: repeatedly swap neighbours that are in the wrong order. Simple but slow, O(n^2)."""


def bubble_sort(items):
    items = items.copy()                    # do not change the caller's list
    n = len(items)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swapped = True
        print("  after pass:", items)
        if not swapped:                     # already sorted: stop early
            break
    return items


print(bubble_sort([5, 1, 4, 2, 8]))

# In real code just use sorted() or list.sort(): they are fast (O(n log n)).
print(sorted([5, 1, 4, 2, 8]))
