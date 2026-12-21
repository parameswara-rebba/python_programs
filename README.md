# python_programs

My path for learning Python from scratch, from beginner to advanced. Each topic has **examples** to read and run, and **exercises** to solve myself. Everything uses only the standard library (Python 3.9 or newer).

**Start here: [PRACTICE_PLAN.md](PRACTICE_PLAN.md)** explains the order, the daily routine and how to save progress with git.

## Structure

```
python_programs/
├── PRACTICE_PLAN.md          how to practise, week by week
├── 1_beginner/
│   ├── 01_basics/            variables, if/else, loops
│   ├── 02_strings/           string methods, slicing, f-strings
│   └── 03_collections/       lists, tuples, dicts, sets
├── 2_intermediate/
│   ├── 04_functions/         arguments, scope, lambdas, recursion
│   ├── 05_algorithms/        searching, sorting, recursion
│   ├── 06_oop/               classes, inheritance, dataclasses
│   ├── 07_files/             text, CSV, JSON files
│   └── 08_errors_and_modules/ exceptions, imports
├── 3_advanced/
│   ├── 09_automation/        scripts for files, folders and logs
│   ├── 10_testing/           unittest, writing your own tests
│   └── 11_projects/          bigger projects that combine everything
└── tests/                    tests for every example program
```

Every topic folder looks like this:

```
01_basics/
├── README.md       what to learn and what to do
├── examples/       finished programs: read them, run them, change them
└── exercises/      your work: a starter file with checks, plus your own files
```

## Running

From the repository root:

```bash
python 1_beginner/01_basics/examples/fibonacci.py          # run an example
python 1_beginner/01_basics/exercises/ex01_basics.py       # check your exercise
python -m unittest discover tests                          # run all the tests
```
