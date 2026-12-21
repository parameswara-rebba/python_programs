"""Exercise: Docstrings and type hints

Read lessons/10_docstrings_and_type_hints.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/04_functions/exercises/10_docstrings_and_type_hints.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/10_docstrings_and_type_hints.py.
"""

def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a temperature from Celsius to Fahrenheit (C * 9 / 5 + 32)."""
    pass  # write your code here


def count_words(text: str) -> dict[str, int]:
    """Return how many times each lower-case word appears in text."""
    pass  # write your code here


def first_word_doc(func) -> str:
    """Return the first word of func's docstring. Hint: func.__doc__."""
    pass  # write your code here


# ---- checking helpers: you do not need to change anything below this line ----
def check(name, func, expected):
    """Run func() and print PASS if it returns expected, otherwise FAIL."""
    try:
        got = func()
    except Exception as error:  # a crash counts as a FAIL, with the reason
        print(f"FAIL  {name}: raised {type(error).__name__}: {error}")
        return
    try:
        status = "PASS" if got == expected else "FAIL"
        print(f"{status}  {name}: got {got!r}, expected {expected!r}")
    except Exception as error:
        print(f"FAIL  {name}: raised {type(error).__name__}: {error}")


if __name__ == "__main__":
    check("celsius_to_fahrenheit", lambda: celsius_to_fahrenheit(100), 212.0)
    check("count_words", lambda: count_words("To be or not to be"), {"to": 2, "be": 2, "or": 1, "not": 1})
    check("first_word_doc", lambda: first_word_doc(celsius_to_fahrenheit), "Convert")
