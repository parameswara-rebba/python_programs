"""Exercise: Polymorphism

Read lessons/08_polymorphism.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/06_oop/exercises/08_polymorphism.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/08_polymorphism.py.
"""

class Dog:
    def speak(self):
        return "Woof"


class Cat:
    def speak(self):
        return "Meow"


class Cow:
    """Give Cow a speak() method that returns 'Moo'."""
    pass  # write your code here


def chorus(animals):
    """Return a list of what every animal says, by calling speak() on each one."""
    pass  # write your code here


def total_length(things):
    """Return the sum of len() of every item (strings, lists, dicts... anything with a length)."""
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
    check("Cow speak", lambda: Cow().speak(), "Moo")
    check("chorus", lambda: chorus([Dog(), Cat(), Cow()]), ["Woof", "Meow", "Moo"])
    check("total_length", lambda: total_length(["abc", [1, 2], {"k": 1}]), 6)
