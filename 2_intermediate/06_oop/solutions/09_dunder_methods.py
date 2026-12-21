"""Solution: Dunder methods

Try exercises/09_dunder_methods.py yourself before reading this.
"""

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        """Return 'Vector(x, y)', e.g. Vector(1, 2)."""
        return f"Vector({self.x}, {self.y})"

    def __eq__(self, other):
        """Two vectors are equal when x and y are equal."""
        return self.x == other.x and self.y == other.y

    def __add__(self, other):
        """Return a new Vector adding x to x and y to y."""
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, number):
        """Return a new Vector with x and y multiplied by number."""
        return Vector(self.x * number, self.y * number)

    def __len__(self):
        """Return 2 (a 2D vector has two parts)."""
        return 2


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
    check("repr", lambda: repr(Vector(1, 2)), "Vector(1, 2)")
    check("equal", lambda: Vector(1, 2) == Vector(1, 2), True)
    check("add", lambda: Vector(1, 2) + Vector(3, 4), Vector(4, 6))
    check("multiply", lambda: Vector(1, 2) * 3, Vector(3, 6))
    check("len", lambda: len(Vector(0, 0)), 2)
