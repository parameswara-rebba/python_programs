"""Exercise: Methods

Read lessons/03_methods.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/06_oop/exercises/03_methods.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/03_methods.py.
"""

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        """Return width * height."""
        pass  # write your code here

    def perimeter(self):
        """Return the distance around the rectangle."""
        pass  # write your code here

    def is_square(self):
        """Return True if width equals height."""
        pass  # write your code here

    def scale(self, factor):
        """Multiply width and height by factor (changing the object). Return self."""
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
    check("area", lambda: Rectangle(3, 4).area(), 12)
    check("perimeter", lambda: Rectangle(3, 4).perimeter(), 14)
    check("is_square", lambda: Rectangle(5, 5).is_square(), True)
    check("scale", lambda: Rectangle(2, 3).scale(2).area(), 24)
