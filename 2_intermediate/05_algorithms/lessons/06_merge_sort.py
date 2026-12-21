# Lesson: Merge sort
# Run it from the repo root:  python 2_intermediate/05_algorithms/lessons/06_merge_sort.py

"""Merge sort: split the list in half, sort each half (recursively), then merge them. O(n log n)."""


def merge(left, right):
    """Combine two sorted lists into one sorted list."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])     # whatever is left over is already sorted
    result.extend(right[j:])
    return result


def merge_sort(items, depth=0):
    print("  " * depth + str(items))
    if len(items) <= 1:
        return items
    mid = len(items) // 2
    left = merge_sort(items[:mid], depth + 1)
    right = merge_sort(items[mid:], depth + 1)
    return merge(left, right)


print(merge([1, 4, 9], [2, 3, 10]))
print(merge_sort([38, 27, 43, 3, 9, 82, 10]))
