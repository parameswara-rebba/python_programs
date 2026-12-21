# Lesson: Two pointers
# Run it from the repo root:  python 2_intermediate/05_algorithms/lessons/08_two_pointers.py

"""Two pointers: walk two positions through a list (often from both ends) to avoid nested loops."""


def is_palindrome(text):
    left, right = 0, len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True


print(is_palindrome("racecar"), is_palindrome("python"))


def pair_with_sum(sorted_numbers, target):
    """In a SORTED list, find two numbers that add up to target. O(n) instead of O(n^2)."""
    left, right = 0, len(sorted_numbers) - 1
    while left < right:
        total = sorted_numbers[left] + sorted_numbers[right]
        if total == target:
            return sorted_numbers[left], sorted_numbers[right]
        if total < target:
            left += 1           # need a bigger sum
        else:
            right -= 1          # need a smaller sum
    return None


print(pair_with_sum([1, 2, 4, 7, 11, 15], 15))
