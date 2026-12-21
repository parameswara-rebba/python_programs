# Lesson: Reading tracebacks
# Run it from the repo root:  python 2_intermediate/08_errors_and_modules/lessons/01_reading_tracebacks.py

"""When something goes wrong Python prints a traceback. Read it from the BOTTOM up:
the last line names the error and the lines above show where it happened.

This lesson catches each error so it can show you several of them.
"""

import traceback


def average(numbers):
    return sum(numbers) / len(numbers)


def report(numbers):
    return f"Average: {average(numbers)}"


try:
    report([])                  # dividing by len([]) == 0
except ZeroDivisionError:
    traceback.print_exc()       # prints the traceback like an uncaught error would

print("\nCommon errors and what they mean:")
examples = [
    ("NameError", "print(scroe)          # a misspelled or undefined name"),
    ("TypeError", "'age: ' + 30          # wrong type for the operation"),
    ("ValueError", "int('abc')            # right type, bad value"),
    ("IndexError", "[1, 2, 3][5]          # position past the end of a list"),
    ("KeyError", "{'a': 1}['b']         # missing dictionary key"),
    ("AttributeError", "'text'.push('x')      # the object has no such method"),
    ("ZeroDivisionError", "1 / 0"),
]
for expected, code in examples:
    try:
        eval(code.split("#")[0])
    except Exception as error:
        print(f"  {type(error).__name__:<18} {code}")

# SyntaxError and IndentationError happen before the program even starts:
# Python shows the line and a ^ under the problem.
