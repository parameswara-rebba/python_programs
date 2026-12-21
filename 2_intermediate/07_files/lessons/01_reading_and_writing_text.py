# Lesson: Reading and writing text
# Run it from the repo root:  python 2_intermediate/07_files/lessons/01_reading_and_writing_text.py

"""open() a file, then read or write text. Always close it, or better, use with (next lesson).

The lessons in this folder work inside a temporary folder so they leave nothing behind.
"""

import os
import tempfile

folder = tempfile.mkdtemp()
path = os.path.join(folder, "diary.txt")

f = open(path, "w", encoding="utf-8")      # "w" = write (creates or empties the file)
f.write("Day 1: started Python\n")         # write() does not add a newline for you
f.write("Day 2: loops!\n")
f.close()                                  # always close, so the text is really saved

f = open(path, "r", encoding="utf-8")      # "r" = read (the default)
content = f.read()                         # the whole file as one string
f.close()
print(content)

f = open(path, encoding="utf-8")
print(f.readline().strip())                # one line at a time
print(f.readlines())                       # the remaining lines as a list
f.close()

print("file size:", os.path.getsize(path), "bytes")
# Always pass encoding="utf-8" so your files read the same on Windows, Mac and Linux.
