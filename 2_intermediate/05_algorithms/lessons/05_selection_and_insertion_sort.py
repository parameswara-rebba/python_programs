# Lesson: Selection and insertion sort
# Run it from the repo root:  python 2_intermediate/05_algorithms/lessons/05_selection_and_insertion_sort.py

"""Two more simple O(n^2) sorts.

Selection sort: find the smallest remaining item and put it next.
Insertion sort: take each item and slide it left into its place (fast on nearly-sorted data).
"""


def selection_sort(items):
    items = items.copy()
    for i in range(len(items)):
        smallest = i
        for j in range(i + 1, len(items)):
            if items[j] < items[smallest]:
                smallest = j
        items[i], items[smallest] = items[smallest], items[i]
        print("  selection:", items)
    return items


def insertion_sort(items):
    items = items.copy()
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1
        while j >= 0 and items[j] > current:
            items[j + 1] = items[j]         # shift bigger items right
            j -= 1
        items[j + 1] = current
        print("  insertion:", items)
    return items


print(selection_sort([29, 10, 14, 37, 13]))
print(insertion_sort([29, 10, 14, 37, 13]))
