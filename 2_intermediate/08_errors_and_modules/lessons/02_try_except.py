# Lesson: Try except
# Run it from the repo root:  python 2_intermediate/08_errors_and_modules/lessons/02_try_except.py

"""try / except catches an error so the program can handle it instead of crashing."""

try:
    number = int("forty-two")
except ValueError:
    print("That was not a number")

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None

print(safe_divide(10, 2), safe_divide(1, 0))

prices = {"tea": 2.5}
for item in ["tea", "cake"]:
    try:
        print(item, prices[item])
    except KeyError as error:          # 'as' gives you the error object
        print("no price for", error)

def parse(value):
    try:
        return int(value)
    except (ValueError, TypeError):    # catch several types at once
        return 0

print(parse("7"), parse("x"), parse(None))

# Catch specific errors. A bare "except:" or "except Exception:" hides real bugs,
# so use it only at the very top of a program to log unexpected problems.
inputs = ["12", "abc", "5"]            # pretend the user typed these, keep asking until valid
for typed in inputs:
    try:
        age = int(typed)
        break
    except ValueError:
        print(f"{typed!r} is not valid, try again")
print("age:", age)
