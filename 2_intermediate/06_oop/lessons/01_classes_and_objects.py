# Lesson: Classes and objects
# Run it from the repo root:  python 2_intermediate/06_oop/lessons/01_classes_and_objects.py

"""A class is a blueprint; an object (instance) is one thing built from it."""


class Dog:
    pass                        # an empty class is allowed


rex = Dog()                     # create an object by calling the class
fido = Dog()
print(type(rex).__name__)
print(rex is fido)              # two different objects: False

rex.name = "Rex"                # objects can hold data (attributes)
fido.name = "Fido"
print(rex.name, fido.name)

# Everything in Python is an object of some class:
print(type(5), type("hi"), type([1]))
print("hello".upper())          # upper is a method of the str class
print(isinstance(rex, Dog))
