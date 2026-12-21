# Lesson: Polymorphism
# Run it from the repo root:  python 2_intermediate/06_oop/lessons/08_polymorphism.py

"""Polymorphism: different classes offer the same method name, so one piece of code works with all of them."""


class Circle:
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14159 * self.r ** 2


class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


class Triangle:
    def __init__(self, base, height):
        self.base, self.height = base, height

    def area(self):
        return 0.5 * self.base * self.height


shapes = [Circle(1), Square(3), Triangle(4, 5)]
for shape in shapes:                            # no if/else on the type needed
    print(f"{type(shape).__name__}: {shape.area():.2f}")
print("total:", round(sum(s.area() for s in shapes), 2))

# "Duck typing": if it has the method you need, you can use it, whatever its class.
for thing in ["abc", [1, 2, 3], {"a": 1}]:
    print(type(thing).__name__, len(thing))     # len() works on anything with __len__
