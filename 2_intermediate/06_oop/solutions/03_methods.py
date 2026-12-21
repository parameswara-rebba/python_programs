"""Solution: Methods

Try exercises/03_methods.py yourself before reading this.
"""

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        """Return width * height."""
        return self.width * self.height

    def perimeter(self):
        """Return the distance around the rectangle."""
        return 2 * (self.width + self.height)

    def is_square(self):
        """Return True if width equals height."""
        return self.width == self.height

    def scale(self, factor):
        """Multiply width and height by factor (changing the object). Return self."""
        self.width *= factor
        self.height *= factor
        return self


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
    check("area", lambda: Rectangle(3, 4).area(), 12)
    check("perimeter", lambda: Rectangle(3, 4).perimeter(), 14)
    check("is_square", lambda: Rectangle(5, 5).is_square(), True)
    check("scale", lambda: Rectangle(2, 3).scale(2).area(), 24)
