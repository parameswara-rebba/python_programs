# Lesson: String methods
# Run it from the repo root:  python 1_beginner/02_strings/lessons/03_string_methods.py

"""Strings have many built-in methods. They return a NEW string; the original is unchanged."""

s = "  Hello, Python World!  "
print(repr(s.strip()))          # remove spaces at both ends
print(repr(s.lstrip()), repr(s.rstrip()))
t = s.strip()
print(t.upper())                # HELLO, PYTHON WORLD!
print(t.lower())                # hello, python world!
print(t.title())                # Hello, Python World!
print("hello world".capitalize())   # Hello world
print(t.swapcase())
print(t.replace("World", "Friends"))
print(t.count("o"))             # how many times "o" appears: 3
print(t.find("Python"))         # position of "Python": 7  (-1 if not found)
print(t.index("Python"))        # like find, but raises ValueError if not found
print("python".center(12, "*")) # ***python***
print("7".zfill(3))             # 007
print(t)                        # unchanged: strings are immutable
