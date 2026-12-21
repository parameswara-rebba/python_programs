# Lesson: Characters and unicode
# Run it from the repo root:  python 1_beginner/02_strings/lessons/08_characters_and_unicode.py

"""Every character has a number (its Unicode code point). ord() and chr() convert between them."""

print(ord("A"), ord("a"), ord("0"))     # 65 97 48
print(chr(65), chr(97), chr(49))        # A a 1
print(chr(ord("a") + 1))                # b: the next letter

import string                           # handy ready-made strings
print(string.ascii_lowercase)
print(string.ascii_uppercase)
print(string.digits)
print(string.punctuation)

# Shift a letter by 3 places, wrapping around from z back to a
letter = "y"
shifted = chr((ord(letter) - ord("a") + 3) % 26 + ord("a"))
print(letter, "->", shifted)            # y -> b

text = "caf\u00e9"                       # \u00e9 is the code for e with an accent
print(len(text))                        # 4 characters
print(text.encode("utf-8"))             # as bytes: the accented e takes 2 bytes
print(len(text.encode("utf-8")))        # 5 bytes
