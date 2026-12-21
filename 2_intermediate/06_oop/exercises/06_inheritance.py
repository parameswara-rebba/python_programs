"""Exercise: Inheritance

Read lessons/06_inheritance.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/06_oop/exercises/06_inheritance.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/06_inheritance.py.
"""

class Vehicle:
    def __init__(self, wheels):
        self.wheels = wheels

    def describe(self):
        return f"A vehicle with {self.wheels} wheels"

    def honk(self):
        return "Beep"


class Bicycle(Vehicle):
    """A Vehicle with 2 wheels whose honk() returns 'Ring ring'."""
    pass  # write your code here


class Truck(Vehicle):
    """A Vehicle with 6 wheels and a load() method that returns 'Loading'."""
    pass  # write your code here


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


if __name__ == "__main__":
    check("Bicycle wheels", lambda: Bicycle().wheels, 2)
    check("Bicycle honk", lambda: Bicycle().honk(), "Ring ring")
    check("Bicycle describe (inherited)", lambda: Bicycle().describe(), "A vehicle with 2 wheels")
    check("Truck honk (inherited)", lambda: Truck().honk(), "Beep")
    check("Truck load", lambda: Truck().load(), "Loading")
    check("Truck is a Vehicle", lambda: isinstance(Truck(), Vehicle), True)
