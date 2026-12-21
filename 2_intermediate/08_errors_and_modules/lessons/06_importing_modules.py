# Lesson: Importing modules
# Run it from the repo root:  python 2_intermediate/08_errors_and_modules/lessons/06_importing_modules.py

"""A module is a Python file you can import. Python comes with hundreds (the standard library)."""

import math                         # import the whole module, use it as math.something
print(math.sqrt(16), math.pi)

from random import choice, randint  # import only some names
print(randint(1, 6), choice(["heads", "tails"]))

import datetime as dt               # give a module a shorter name
print(dt.date.today().year >= 2024)

from collections import Counter as C
print(C("hello"))

print(dir(math)[:8])                # see what a module offers
print(math.__doc__[:60])            # its documentation

import sys
print(sys.version.split()[0])       # which Python is running
print(sys.path[0])                  # Python looks for modules in this list of folders, first the script's own

# Avoid "from module import *": you cannot see where names come from.
# Never name your own file like a module you import (e.g. random.py), or it will be imported instead!
