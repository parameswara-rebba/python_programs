"""Exercise: Abstract classes

Read lessons/12_abstract_classes.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/06_oop/exercises/12_abstract_classes.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/12_abstract_classes.py.
"""

from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        ...

    def describe(self):
        return f"{type(self).__name__} with area {self.area()}"


# Write two classes that inherit from Shape and implement area():
#   Square(side)            area = side * side
#   Rectangle(width, height) area = width * height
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


def check_raises(name, func, error_type):
    """Run func() and print PASS if it raises error_type."""
    try:
        func()
    except error_type:
        print(f"PASS  {name}: raised {error_type.__name__}")
    except Exception as error:
        print(f"FAIL  {name}: raised {type(error).__name__} instead of {error_type.__name__}")
    else:
        print(f"FAIL  {name}: expected {error_type.__name__}, nothing was raised")


if __name__ == "__main__":
    check("Square area", lambda: Square(3).area(), 9)
    check("Rectangle describe", lambda: Rectangle(2, 5).describe(), "Rectangle with area 10")
    check_raises("Shape cannot be created", lambda: Shape(), TypeError)
