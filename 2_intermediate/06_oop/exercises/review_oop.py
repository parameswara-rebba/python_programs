"""Review exercise: classes and objects.

Fill in the methods, then run:
    python 2_intermediate/06_oop/exercises/review_oop.py
"""


class Counter:
    """Counts up from 0."""

    def __init__(self):
        pass  # store the starting count (0) on self

    def increment(self):
        pass  # add 1 to the count

    def value(self):
        pass  # return the current count

    def reset(self):
        pass  # set the count back to 0


class Rectangle:
    def __init__(self, width, height):
        pass

    def area(self):
        pass

    def perimeter(self):
        pass


class Square(Rectangle):
    """A Rectangle whose width and height are equal. Only __init__ needs code: use super()."""

    def __init__(self, side):
        pass


def check(name, got, expected):
    """Print PASS or FAIL for one result. You do not need to change this."""
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}  {name}: got {got!r}, expected {expected!r}")


if __name__ == "__main__":
    c = Counter()
    c.increment()
    c.increment()
    check("Counter after 2 increments", c.value(), 2)
    c.reset()
    check("Counter after reset", c.value(), 0)
    r = Rectangle(3, 4)
    check("Rectangle area", r.area(), 12)
    check("Rectangle perimeter", r.perimeter(), 14)
    s = Square(5)
    check("Square area", s.area(), 25)
    check("Square is a Rectangle", isinstance(s, Rectangle), True)
