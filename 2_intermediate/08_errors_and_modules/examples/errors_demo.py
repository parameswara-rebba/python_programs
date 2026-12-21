"""Exceptions (try/except/else/finally, raising your own) and importing modules."""

import math
import random
from datetime import date


def read_number(text):
    try:
        number = float(text)
    except ValueError:
        print(f"  {text!r} is not a number")
        return None
    else:
        print(f"  parsed {number}")
        return number
    finally:
        print("  (finally always runs)")


def withdraw(balance, amount):
    if amount > balance:
        raise ValueError(f"cannot withdraw {amount}, balance is only {balance}")
    return balance - amount


if __name__ == "__main__":
    print("read_number('3.5'):")
    read_number("3.5")
    print("read_number('abc'):")
    read_number("abc")
    try:
        withdraw(50, 80)
    except ValueError as error:
        print("Caught:", error)
    print("math.sqrt(16) =", math.sqrt(16))
    print("random.randint(1, 6) =", random.randint(1, 6))
    print("today is", date.today().isoformat())
