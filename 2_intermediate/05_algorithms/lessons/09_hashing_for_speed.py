# Lesson: Hashing for speed
# Run it from the repo root:  python 2_intermediate/05_algorithms/lessons/09_hashing_for_speed.py

"""Dicts and sets find items in O(1) on average. Use them to turn O(n^2) problems into O(n)."""


def two_sum(numbers, target):
    """Return the positions of two numbers that add up to target."""
    seen = {}                               # value -> position
    for i, n in enumerate(numbers):
        needed = target - n
        if needed in seen:                  # O(1) lookup instead of a second loop
            return seen[needed], i
        seen[n] = i
    return None


print(two_sum([2, 7, 11, 15], 9))           # (0, 1)


def first_repeated(text):
    seen = set()
    for ch in text:
        if ch in seen:
            return ch
        seen.add(ch)
    return None


print(first_repeated("abcdbea"))            # b


def are_anagrams(a, b):
    from collections import Counter
    return Counter(a) == Counter(b)         # counting with a dict: O(n)


print(are_anagrams("listen", "silent"))
