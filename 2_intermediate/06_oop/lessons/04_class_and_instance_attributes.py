# Lesson: Class and instance attributes
# Run it from the repo root:  python 2_intermediate/06_oop/lessons/04_class_and_instance_attributes.py

"""Class attributes are shared by every object; instance attributes belong to one object."""


class Employee:
    company = "Acme"            # class attribute: shared
    count = 0                   # a shared counter

    def __init__(self, name):
        self.name = name        # instance attribute: one per object
        Employee.count += 1


a = Employee("Ana")
b = Employee("Ben")
print(a.company, b.company, Employee.company)
print("employees:", Employee.count)

Employee.company = "Acme Ltd"   # change for everyone
print(a.company, b.company)

a.company = "Freelance"         # creates an INSTANCE attribute on a only
print(a.company, b.company)     # Freelance Acme Ltd
