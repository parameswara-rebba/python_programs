# Lesson: Print and comments
# Run it from the repo root:  python 1_beginner/01_basics/lessons/01_print_and_comments.py

"""print() shows values on the screen. Comments (# ...) are notes for humans; Python ignores them."""

# This whole line is a comment.
print("Hello, Python!")          # a comment can also follow code
print("Many", "values", 42)      # print separates values with a space
print("a", "b", "c", sep="-")    # sep= changes the separator
print("no newline", end=" ")     # end= changes what is printed at the end
print("<- same line")
print()                          # an empty print() prints a blank line
print("Line 1\nLine 2")          # \n inside a string starts a new line
print("Tab\tseparated")          # \t is a tab

"""
A string in triple quotes on its own line is often used as a longer note
(at the top of a file or function it is called a docstring).
"""
