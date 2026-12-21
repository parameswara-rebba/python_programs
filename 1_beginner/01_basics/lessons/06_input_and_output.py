# Lesson: Input and output
# Run it from the repo root:  python 1_beginner/01_basics/lessons/06_input_and_output.py

"""input() reads text the user types; print() and f-strings show results nicely.

This lesson does not call input() so that it runs without waiting.
To try it yourself, run this in Python:
    name = input("What is your name? ")
    print(f"Hello, {name}!")
"""

name = "Ada"                            # imagine this came from input()
age_text = "36"                         # input() always gives you a str
age = int(age_text)                     # so convert it before doing maths

print(f"Hello, {name}!")                # f-string: put expressions inside { }
print(f"Next year you will be {age + 1}.")
price = 1234.5678
print(f"Price: {price:.2f}")            # 2 decimal places -> 1234.57
print(f"Price: {price:,.2f}")           # thousands separator -> 1,234.57
print(f"[{name:>10}]")                  # right-align in 10 characters
print(f"[{name:<10}]")                  # left-align
print(f"[{name:^10}]")                  # centre
print(f"{0.256:.1%}")                   # percentage -> 25.6%
print(f"{age=}")                        # handy for debugging -> age=36
