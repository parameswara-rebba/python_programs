"""Exercise: Encapsulation and properties

Read lessons/05_encapsulation_and_properties.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/06_oop/exercises/05_encapsulation_and_properties.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/05_encapsulation_and_properties.py.
"""

class Account:
    def __init__(self, balance=0):
        self._balance = balance

    @property
    def balance(self):
        """Return the balance (read-only from outside)."""
        pass  # write your code here

    def deposit(self, amount):
        """Add amount. Raise ValueError if amount is not positive."""
        pass  # write your code here


class Person:
    def __init__(self, age):
        self.age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        """Store value in self._age, but raise ValueError if it is below 0."""
        pass  # write your code here


def deposit_then_balance():
    a = Account(10)
    a.deposit(5)
    return a.balance


# ---- checking helpers: you do not need to change anything below this line ----
def check(name, func, expected):
    """Run func() and print PASS if it returns expected, otherwise FAIL."""
    try:
        got = func()
    except Exception as error:  # a crash counts as a FAIL, with the reason
        print(f"FAIL  {name}: raised {type(error).__name__}: {error}")
        return
    try:
        status = "PASS" if got == expected else "FAIL"
        print(f"{status}  {name}: got {got!r}, expected {expected!r}")
    except Exception as error:
        print(f"FAIL  {name}: raised {type(error).__name__}: {error}")


def check_raises(name, func, error_type):
    """Run func() and print PASS if it raises error_type."""
    try:
        func()
    except error_type:
        print(f"PASS  {name}: raised {error_type.__name__}")
    except Exception as error:
        print(f"FAIL  {name}: raised {type(error).__name__} instead of {error_type.__name__}")
    else:
        print(f"FAIL  {name}: expected {error_type.__name__}, nothing was raised")


if __name__ == "__main__":
    check("balance", lambda: Account(50).balance, 50)
    check("deposit", deposit_then_balance, 15)
    check_raises("deposit negative", lambda: Account().deposit(-5), ValueError)
    check("Person age", lambda: Person(30).age, 30)
    check_raises("Person negative age", lambda: Person(-1), ValueError)
