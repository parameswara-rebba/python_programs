# Lesson: Init and attributes
# Run it from the repo root:  python 2_intermediate/06_oop/lessons/02_init_and_attributes.py

"""__init__ runs when an object is created; it sets up the object's attributes on self."""


class Student:
    def __init__(self, name, grade=1):
        self.name = name            # self is the object being created
        self.grade = grade
        self.courses = []           # every student gets their own list


ana = Student("Ana", 3)
ben = Student("Ben")
print(ana.name, ana.grade)
print(ben.name, ben.grade)

ana.courses.append("Python")
print(ana.courses, ben.courses)     # separate lists

ana.grade += 1                      # change an attribute
print(ana.grade)

print(vars(ana))                    # see all attributes as a dict
print(hasattr(ana, "email"))        # False
