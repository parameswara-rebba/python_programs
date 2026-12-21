"""Solution: Class and instance attributes

Try exercises/04_class_and_instance_attributes.py yourself before reading this.
"""

class Car:
    wheels = 4          # shared by all cars
    made = 0            # how many cars have been created

    def __init__(self, colour):
        """Store colour on the object and add 1 to Car.made."""
        self.colour = colour
        Car.made += 1


def cars_made_after_three():
    """Create three cars and return Car.made."""
    Car.made = 0
    Car("red"), Car("blue"), Car("green")
    return Car.made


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
    check("colour", lambda: Car("red").colour, "red")
    check("wheels shared", lambda: Car("x").wheels, 4)
    check("Car.made counts", cars_made_after_three, 3)
