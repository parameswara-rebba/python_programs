"""Solution: Custom exceptions

Try exercises/05_custom_exceptions.py yourself before reading this.
"""

# Create:
#   class ValidationError(Exception)          the base error for validation problems
#   class TooShortError(ValidationError)      for text that is too short
#   class MissingDigitError(ValidationError)  for text without a digit
class ValidationError(Exception):
    pass


class TooShortError(ValidationError):
    pass


class MissingDigitError(ValidationError):
    pass


def validate_password(pw):
    """Raise TooShortError if pw has fewer than 8 characters, MissingDigitError if it has no digit.
    Otherwise return True."""
    if len(pw) < 8:
        raise TooShortError("password must have at least 8 characters")
    if not any(ch.isdigit() for ch in pw):
        raise MissingDigitError("password must contain a digit")
    return True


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
