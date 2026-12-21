"""Exercise: Dunder methods

Read lessons/09_dunder_methods.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/06_oop/exercises/09_dunder_methods.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/09_dunder_methods.py.
"""

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        """Return 'Vector(x, y)', e.g. Vector(1, 2)."""
        pass  # write your code here

    def __eq__(self, other):
        """Two vectors are equal when x and y are equal."""
        pass  # write your code here

    def __add__(self, other):
        """Return a new Vector adding x to x and y to y."""
        pass  # write your code here

    def __mul__(self, number):
        """Return a new Vector with x and y multiplied by number."""
        pass  # write your code here

    def __len__(self):
        """Return 2 (a 2D vector has two parts)."""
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
    check("repr", lambda: repr(Vector(1, 2)), "Vector(1, 2)")
    check("equal", lambda: Vector(1, 2) == Vector(1, 2), True)
    check("add", lambda: Vector(1, 2) + Vector(3, 4), Vector(4, 6))
    check("multiply", lambda: Vector(1, 2) * 3, Vector(3, 6))
    check("len", lambda: len(Vector(0, 0)), 2)
