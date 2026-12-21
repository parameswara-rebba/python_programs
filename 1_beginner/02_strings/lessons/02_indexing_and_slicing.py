# Lesson: Indexing and slicing
# Run it from the repo root:  python 1_beginner/02_strings/lessons/02_indexing_and_slicing.py

"""Get characters by position (index) and parts of a string (slice). Positions start at 0."""

word = "Python"
#       P  y  t  h  o  n
#       0  1  2  3  4  5
#      -6 -5 -4 -3 -2 -1

print(word[0])      # P   first character
print(word[5])      # n
print(word[-1])     # n   last character
print(word[-2])     # o

print(word[0:2])    # Py    from 0 up to (not including) 2
print(word[2:])     # thon  from 2 to the end
print(word[:4])     # Pyth  from the start up to 4
print(word[-3:])    # hon   the last 3
print(word[::2])    # Pto   every second character
print(word[::-1])   # nohtyP  reversed

# Strings cannot be changed in place (they are immutable):
# word[0] = "J"  -> TypeError. Build a new string instead:
print("J" + word[1:])   # Jython
