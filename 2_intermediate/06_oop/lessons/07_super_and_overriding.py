# Lesson: Super and overriding
# Run it from the repo root:  python 2_intermediate/06_oop/lessons/07_super_and_overriding.py

"""super() calls the parent class's version of a method, so a child can extend instead of replace."""


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def yearly_pay(self):
        return self.salary * 12

    def describe(self):
        return f"{self.name} earns {self.yearly_pay()} a year"


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)      # let the parent set name and salary
        self.bonus = bonus                  # then add the new part

    def yearly_pay(self):
        return super().yearly_pay() + self.bonus    # extend the parent's result


print(Employee("Ana", 1000).describe())
print(Manager("Ben", 1000, 5000).describe())       # describe() uses Manager's yearly_pay
