"""Solution: Super and overriding

Try exercises/07_super_and_overriding.py yourself before reading this.
"""

class Shape:
    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"I am a {self.name}"


class Circle(Shape):
    def __init__(self, radius):
        """Call the parent __init__ with the name 'circle', then store radius."""
        super().__init__("circle")
        self.radius = radius

    def describe(self):
        """Return the parent's description plus ' with radius <radius>'."""
        return super().describe() + f" with radius {self.radius}"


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
    check("Circle name", lambda: Circle(2).name, "circle")
    check("Circle radius", lambda: Circle(2).radius, 2)
    check("Circle describe", lambda: Circle(2).describe(), "I am a circle with radius 2")
