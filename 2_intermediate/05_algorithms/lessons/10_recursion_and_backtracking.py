# Lesson: Recursion and backtracking
# Run it from the repo root:  python 2_intermediate/05_algorithms/lessons/10_recursion_and_backtracking.py

"""Backtracking explores choices one at a time with recursion, and undoes a choice to try the next.
It solves "list every possibility" problems: subsets, permutations, puzzles."""


def subsets(items):
    if not items:
        return [[]]
    rest = subsets(items[1:])
    return rest + [[items[0]] + s for s in rest]   # without the first item, and with it


print(subsets(["a", "b", "c"]))


def permutations(items):
    if len(items) <= 1:
        return [items[:]]
    result = []
    for i in range(len(items)):
        first = items[i]
        remaining = items[:i] + items[i + 1:]
        for p in permutations(remaining):
            result.append([first] + p)
    return result


print(permutations([1, 2, 3]))


def combination_sums(numbers, target, chosen=None, start=0):
    """Print every set of numbers (each used once) that adds up to target."""
    chosen = chosen or []
    if target == 0:
        print("  found:", chosen)
        return
    for i in range(start, len(numbers)):
        if numbers[i] <= target:
            chosen.append(numbers[i])                       # choose
            combination_sums(numbers, target - numbers[i], chosen, i + 1)   # explore
            chosen.pop()                                    # un-choose (backtrack)


combination_sums([2, 3, 5, 7], 10)

import itertools                                            # the library versions
print(list(itertools.permutations([1, 2, 3], 2)))
