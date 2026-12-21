# Lesson: Class and static methods
# Run it from the repo root:  python 2_intermediate/06_oop/lessons/10_class_and_static_methods.py

"""@classmethod gets the class (cls) instead of an object; often used as an alternative constructor.
@staticmethod gets neither: a plain function that lives in the class because it belongs there."""


class Date:
    def __init__(self, day, month, year):
        self.day, self.month, self.year = day, month, year

    @classmethod
    def from_string(cls, text):         # Date.from_string("21-12-2026")
        day, month, year = map(int, text.split("-"))
        return cls(day, month, year)

    @staticmethod
    def is_leap_year(year):             # needs no object and no class
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    def __str__(self):
        return f"{self.day:02}/{self.month:02}/{self.year}"


d = Date.from_string("21-12-2026")
print(d)
print(Date.is_leap_year(2024), Date.is_leap_year(1900))
print(d.is_leap_year(d.year))           # can also be called on an object
