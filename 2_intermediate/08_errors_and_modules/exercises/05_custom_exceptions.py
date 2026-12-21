"""Exercise: Custom exceptions

Read lessons/05_custom_exceptions.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/08_errors_and_modules/exercises/05_custom_exceptions.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/05_custom_exceptions.py.
"""

# Create:
#   class ValidationError(Exception)          the base error for validation problems
#   class TooShortError(ValidationError)      for text that is too short
#   class MissingDigitError(ValidationError)  for text without a digit
pass  # write your code here


def validate_password(pw):
    """Raise TooShortError if pw has fewer than 8 characters, MissingDigitError if it has no digit.
    Otherwise return True."""
    pass  # write your code here


def problem_with(pw):
    """Return the class name of the error validate_password raises, or 'ok'."""
    try:
        validate_password(pw)
        return "ok"
    except ValidationError as e:
        return type(e).__name__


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
    check("too short", lambda: problem_with("abc"), "TooShortError")
    check("no digit", lambda: problem_with("abcdefghij"), "MissingDigitError")
    check("good", lambda: problem_with("abcdefgh1"), "ok")
    check("is a ValidationError", lambda: issubclass(TooShortError, ValidationError), True)
