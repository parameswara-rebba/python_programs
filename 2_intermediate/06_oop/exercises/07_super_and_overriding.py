"""Exercise: Super and overriding

Read lessons/07_super_and_overriding.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/06_oop/exercises/07_super_and_overriding.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/07_super_and_overriding.py.
"""

class Shape:
    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"I am a {self.name}"


class Circle(Shape):
    def __init__(self, radius):
        """Call the parent __init__ with the name 'circle', then store radius."""
        pass  # write your code here

    def describe(self):
        """Return the parent's description plus ' with radius <radius>'."""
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
    check("Circle name", lambda: Circle(2).name, "circle")
    check("Circle radius", lambda: Circle(2).radius, 2)
    check("Circle describe", lambda: Circle(2).describe(), "I am a circle with radius 2")
