# python_programs

My path for learning Python from scratch, from beginner to advanced. The course is split into 11 topics and **109 small lessons**. Every small lesson has three files: a **lesson** to read and run, an **exercise** to solve, and a **solution** to compare with afterwards. Everything uses only the standard library (Python 3.10 or newer).

**Start here: [PRACTICE_PLAN.md](PRACTICE_PLAN.md)** explains the order, the daily routine and how to save progress with git.

## Topics

| Stage | Topic | Small topics |
|---|---|---|
| Beginner | [01 · Basics](1_beginner/01_basics) | print, variables, data types, type conversion, operators, input and output, if/elif/else, while, for and range, break/continue/pass, nested loops, match/case |
| | [02 · Strings](1_beginner/02_strings) | creating strings, indexing and slicing, string methods, split and join, formatting, checking strings, looping over strings, characters and Unicode |
| | [03 · Collections](1_beginner/03_collections) | lists, list methods, copying and slicing, tuples and unpacking, sets, dictionaries, looping over dicts, comprehensions, nested collections, the collections module |
| Intermediate | [04 · Functions](2_intermediate/04_functions) | defining functions, parameters and return, default and keyword arguments, \*args/\*\*kwargs, scope, lambda, higher-order functions, recursion, closures, docstrings and type hints |
| | [05 · Algorithms](2_intermediate/05_algorithms) | Big-O, linear search, binary search, bubble sort, selection and insertion sort, merge sort, quick sort, two pointers, hashing for speed, recursion and backtracking |
| | [06 · OOP](2_intermediate/06_oop) | classes and objects, `__init__`, methods, class vs instance attributes, encapsulation and properties, inheritance, super(), polymorphism, dunder methods, class and static methods, dataclasses, abstract classes |
| | [07 · Files](2_intermediate/07_files) | reading and writing text, with and file modes, line by line, pathlib, CSV, JSON, working with folders |
| | [08 · Errors and modules](2_intermediate/08_errors_and_modules) | reading tracebacks, try/except, else and finally, raising exceptions, custom exceptions, importing, your own modules, the `__main__` guard, standard library tour, pip and virtual environments |
| Advanced | [09 · Advanced Python](3_advanced/09_advanced_python) | iterators, generators, decorators, context managers, type hints in depth, regular expressions, functools and itertools, enums, threading, asyncio |
| | [10 · Automation](3_advanced/10_automation) | os and environment, walking folders, batch renaming, command-line arguments, running other programs, logging, dates and times, zip files, web requests, SQLite |
| | [11 · Testing](3_advanced/11_testing) | assert, unittest basics, assertion methods, testing exceptions, setUp/tearDown, temporary files, mocking, doctest, pytest, test-driven development |
| | [12 · Projects](3_advanced/12_projects) | seven bigger projects that combine everything |

## Inside every topic folder

```
01_basics/
├── README.md       the list of small topics, in order
├── lessons/        01_print_and_comments.py, 02_variables.py, ...   read and run these
├── exercises/      the same names: replace each `pass`, run until all PASS
│                   + review_basics.py (mixes the whole topic) + your own practice files
├── solutions/      the same names: compare after you have tried
└── examples/       complete programs (from the original repo) to read and run
```

## Running

From the repository root in Git Bash:

```bash
python 1_beginner/01_basics/lessons/02_variables.py       # run a lesson
python 1_beginner/01_basics/exercises/02_variables.py     # check your exercise
python -m unittest discover tests                         # run all the repo's tests
```
