# Lesson: Creating strings
# Run it from the repo root:  python 1_beginner/02_strings/lessons/01_creating_strings.py

"""Strings hold text. Use single, double or triple quotes."""

a = 'single quotes'
b = "double quotes"
c = "It's easy to put ' inside double quotes"
d = 'She said "hi"'
e = """Triple quotes
can span
several lines."""
print(a, b, c, d, sep="\n")
print(e)

print("Escape characters: tab\there, newline\nhere, backslash \\ and quote \"")
print(r"Raw string: C:\new\folder (backslashes kept as typed)")

print(len("python"))            # number of characters: 6
print("ab" + "cd")              # join with +: abcd
print("ha" * 3)                 # repeat with *: hahaha
print("" == '')                 # an empty string
print("Py" in "Python")         # is one string inside another? True
