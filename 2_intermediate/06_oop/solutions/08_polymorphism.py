"""Solution: Polymorphism

Try exercises/08_polymorphism.py yourself before reading this.
"""

class Dog:
    def speak(self):
        return "Woof"


class Cat:
    def speak(self):
        return "Meow"


class Cow:
    """Give Cow a speak() method that returns 'Moo'."""
    def speak(self):
        return "Moo"


def chorus(animals):
    """Return a list of what every animal says, by calling speak() on each one."""
    return [animal.speak() for animal in animals]


def total_length(things):
    """Return the sum of len() of every item (strings, lists, dicts... anything with a length)."""
    return sum(len(thing) for thing in things)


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
