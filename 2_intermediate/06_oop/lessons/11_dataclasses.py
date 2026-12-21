# Lesson: Dataclasses
# Run it from the repo root:  python 2_intermediate/06_oop/lessons/11_dataclasses.py

"""@dataclass writes __init__, __repr__ and __eq__ for you. Perfect for classes that mainly hold data."""

from dataclasses import dataclass, field


@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0                           # default value
    tags: list[str] = field(default_factory=list)   # a new list for every object

    def total(self):                            # normal methods still work
        return self.price * self.quantity


p = Product("Pen", 1.5, 10)
print(p)                                        # nice repr for free
print(p.total())
print(p == Product("Pen", 1.5, 10))             # __eq__ for free: True
p.tags.append("office")
print(p.tags, Product("Cup", 3).tags)


@dataclass(frozen=True)                         # frozen: cannot be changed after creation
class Point:
    x: int
    y: int


pt = Point(1, 2)
try:
    pt.x = 5
except Exception as e:
    print(type(e).__name__, "- frozen dataclasses are read-only")


@dataclass(order=True)                          # order=True adds <, > so they can be sorted
class Version:
    major: int
    minor: int


print(sorted([Version(1, 10), Version(1, 2), Version(0, 9)]))
