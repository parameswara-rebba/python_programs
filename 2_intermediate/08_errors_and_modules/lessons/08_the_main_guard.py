# Lesson: The __main__ guard
# Run it from the repo root:  python 2_intermediate/08_errors_and_modules/lessons/08_the_main_guard.py

"""if __name__ == "__main__": runs code only when the file is run directly, not when it is imported.

When you run a file, Python sets its __name__ to "__main__".
When a file is imported, its __name__ is the module's name instead.
"""


def add(a, b):
    return a + b


def main():
    print("Running as a program!")
    print("2 + 3 =", add(2, 3))


print("__name__ is", repr(__name__))

if __name__ == "__main__":
    main()          # put the "do things" part here, so importing add() has no side effects

# Every exercise in this repo uses this guard: the checks run when you run the file,
# but the tests in tests/ can import the functions without running the checks.
