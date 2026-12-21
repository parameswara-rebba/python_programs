# Lesson: Encapsulation and properties
# Run it from the repo root:  python 2_intermediate/06_oop/lessons/05_encapsulation_and_properties.py

"""Encapsulation: hide internal details and control how data changes.

A leading _ means "internal, please don't touch". @property makes a method look like an attribute,
so you can check values when they are read or set.
"""


class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius          # goes through the setter below

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):               # a computed, read-only attribute
        return self._celsius * 9 / 5 + 32


t = Temperature(25)
print(t.celsius, t.fahrenheit)
t.celsius = 30                          # looks like a normal attribute
print(t.fahrenheit)
try:
    t.celsius = -500
except ValueError as e:
    print("Rejected:", e)
