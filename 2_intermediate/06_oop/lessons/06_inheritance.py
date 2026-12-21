# Lesson: Inheritance
# Run it from the repo root:  python 2_intermediate/06_oop/lessons/06_inheritance.py

"""Inheritance: a child class gets everything from its parent class and can add or change things."""


class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating"

    def speak(self):
        return "..."


class Dog(Animal):              # Dog inherits from Animal
    def speak(self):            # override: replace the parent's version
        return "Woof"

    def fetch(self):            # add something new
        return f"{self.name} fetches the ball"


class Cat(Animal):
    def speak(self):
        return "Meow"


rex, tom = Dog("Rex"), Cat("Tom")
print(rex.eat(), "|", rex.speak(), "|", rex.fetch())
print(tom.eat(), "|", tom.speak())
print(isinstance(rex, Animal), isinstance(rex, Cat))
print(issubclass(Dog, Animal))
print(Dog.__mro__)              # the order Python searches for methods
