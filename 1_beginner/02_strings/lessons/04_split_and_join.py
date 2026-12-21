# Lesson: Split and join
# Run it from the repo root:  python 1_beginner/02_strings/lessons/04_split_and_join.py

"""split() breaks a string into a list; join() glues a list of strings together."""

sentence = "Python is easy to learn"
words = sentence.split()            # split on any whitespace
print(words)                        # ['Python', 'is', 'easy', 'to', 'learn']
print(len(words), "words")

csv_line = "Ada,36,London"
print(csv_line.split(","))          # ['Ada', '36', 'London']
name, age, city = csv_line.split(",")   # unpack straight into variables
print(name, age, city)

print("a-b-c-d".split("-", 1))      # split only once: ['a', 'b-c-d']
print("line1\nline2".splitlines())  # split into lines

print(" ".join(words))              # back to a sentence
print("-".join(["2026", "12", "21"]))   # 2026-12-21
print("".join(["P", "y"]))          # Py
print(", ".join(str(n) for n in [1, 2, 3]))   # join needs strings, so convert numbers first
