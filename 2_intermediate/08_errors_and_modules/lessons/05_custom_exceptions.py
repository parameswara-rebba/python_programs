# Lesson: Custom exceptions
# Run it from the repo root:  python 2_intermediate/08_errors_and_modules/lessons/05_custom_exceptions.py

"""Make your own exception classes by inheriting from Exception. They make errors easy to tell apart."""


class ShopError(Exception):
    """Base class for every error in our shop."""


class OutOfStockError(ShopError):
    def __init__(self, item):
        super().__init__(f"{item} is out of stock")
        self.item = item                    # extra information for whoever catches it


class PaymentError(ShopError):
    pass


stock = {"pen": 3, "cup": 0}


def buy(item, paid, price=2):
    if stock.get(item, 0) == 0:
        raise OutOfStockError(item)
    if paid < price:
        raise PaymentError(f"need {price}, got {paid}")
    stock[item] -= 1
    return "thanks!"


for item, paid in [("pen", 2), ("cup", 5), ("pen", 1)]:
    try:
        print(buy(item, paid))
    except OutOfStockError as e:
        print("Sorry:", e, "| item:", e.item)
    except ShopError as e:                  # catches any other shop error
        print(type(e).__name__, "-", e)
