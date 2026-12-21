"""Solution: Class and static methods

Try exercises/10_class_and_static_methods.py yourself before reading this.
"""

class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, fahrenheit):
        """Create a Temperature from Fahrenheit: celsius = (f - 32) * 5 / 9."""
        return cls((fahrenheit - 32) * 5 / 9)

    @staticmethod
    def is_freezing(celsius):
        """Return True if celsius is 0 or below."""
        return celsius <= 0


class User:
    count = 0

    def __init__(self, name):
        self.name = name
        User.count += 1

    @classmethod
    def from_email(cls, email):
        """Create a User whose name is the part of email before '@'."""
        return cls(email.split("@")[0])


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
    check("from_fahrenheit", lambda: Temperature.from_fahrenheit(212).celsius, 100.0)
    check("is_freezing", lambda: Temperature.is_freezing(-3), True)
    check("is_freezing warm", lambda: Temperature.is_freezing(12), False)
    check("from_email", lambda: User.from_email("ada@example.com").name, "ada")
