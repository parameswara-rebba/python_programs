# Lesson: Looping over strings
# Run it from the repo root:  python 1_beginner/02_strings/lessons/07_looping_over_strings.py

"""Go through a string character by character to count, filter or build new strings."""

word = "banana"
for ch in word:
    print(ch, end=" ")
print()

for i, ch in enumerate(word):           # with positions
    if ch == "a":
        print("a at position", i)

vowels = 0
for ch in "Programming is fun":
    if ch.lower() in "aeiou":
        vowels += 1
print("vowels:", vowels)

# Build a new string piece by piece
result = ""
for ch in "hello world":
    if ch != "o":
        result += ch
print(result)                           # hell wrld

# Or collect pieces in a list and join (faster for long strings)
pieces = [ch.upper() for ch in "abc"]
print("".join(pieces))
