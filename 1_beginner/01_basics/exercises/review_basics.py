"""Review exercise: basics (variables, if/else, loops).

Replace each `pass` with your own code, then run:
    python 1_beginner/01_basics/exercises/review_basics.py
Keep going until every line says PASS.
"""


def add(a, b):
    """Return a + b."""
    pass


def is_even(n):
    """Return True if n is even, otherwise False. Hint: the % operator."""
    pass


def max_of_three(a, b, c):
    """Return the biggest of three numbers without using max()."""
    pass


def sum_to_n(n):
    """Return 1 + 2 + ... + n using a for loop. sum_to_n(0) is 0."""
    pass


def multiplication_table(n):
    """Return [n*1, n*2, ..., n*10] as a list."""
    pass


def check(name, got, expected):
    """Print PASS or FAIL for one result. You do not need to change this."""
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}  {name}: got {got!r}, expected {expected!r}")


if __name__ == "__main__":
    check("add", add(2, 3), 5)
    check("is_even(4)", is_even(4), True)
    check("is_even(7)", is_even(7), False)
    check("max_of_three", max_of_three(3, 9, 5), 9)
    check("sum_to_n(10)", sum_to_n(10), 55)
    check("sum_to_n(0)", sum_to_n(0), 0)
    check("multiplication_table(3)", multiplication_table(3), [3, 6, 9, 12, 15, 18, 21, 24, 27, 30])
