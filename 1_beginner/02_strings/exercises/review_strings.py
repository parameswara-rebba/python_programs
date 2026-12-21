"""Review exercise: strings.

Replace each `pass` with your own code, then run:
    python 1_beginner/02_strings/exercises/review_strings.py
"""


def count_words(text):
    """Return how many words are in text. Hint: str.split()."""
    pass


def capitalize_words(text):
    """Return text with the first letter of every word in upper case."""
    pass


def is_palindrome(word):
    """Return True if word reads the same backwards, ignoring case."""
    pass


def count_char(text, ch):
    """Return how many times ch appears in text, using a loop (not str.count)."""
    pass


def initials(full_name):
    """Return the initials of a name in upper case: 'ada lovelace' -> 'AL'."""
    pass


def check(name, got, expected):
    """Print PASS or FAIL for one result. You do not need to change this."""
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}  {name}: got {got!r}, expected {expected!r}")


if __name__ == "__main__":
    check("count_words", count_words("python is fun to learn"), 5)
    check("capitalize_words", capitalize_words("hello python world"), "Hello Python World")
    check("is_palindrome(Level)", is_palindrome("Level"), True)
    check("is_palindrome(python)", is_palindrome("python"), False)
    check("count_char", count_char("banana", "a"), 3)
    check("initials", initials("ada lovelace"), "AL")
