# Lesson: Abstract classes
# Run it from the repo root:  python 2_intermediate/06_oop/lessons/12_abstract_classes.py

"""An abstract base class (ABC) defines methods that every child MUST provide. You cannot create it directly."""

from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        """Every payment method must implement this."""

    def receipt(self, amount):              # shared, normal method
        return f"Paid {amount} with {type(self).__name__}: {self.pay(amount)}"


class Card(PaymentMethod):
    def pay(self, amount):
        return "card charged"


class Cash(PaymentMethod):
    def pay(self, amount):
        return "cash handed over"


for method in [Card(), Cash()]:
    print(method.receipt(20))

try:
    PaymentMethod()                         # not allowed: it is abstract
except TypeError as e:
    print("TypeError:", e)


class Broken(PaymentMethod):                # forgot to write pay()
    pass

try:
    Broken()
except TypeError as e:
    print("TypeError:", e)
