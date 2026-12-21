"""Solution: Classes and objects

Try exercises/01_classes_and_objects.py yourself before reading this.
"""

class Cat:
    pass


def make_cat(name):
    """Create a Cat object, give it a name attribute, and return it."""
    cat = Cat()
    cat.name = name
    return cat


def class_name_of(obj):
    """Return the name of the class obj was made from, e.g. 'Cat'."""
    return type(obj).__name__


def are_same_object(a, b):
    """Return True only if a and b are the very same object (not just equal). Hint: is."""
    return a is b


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
    check("make_cat name", lambda: make_cat("Tom").name, "Tom")
    check("make_cat type", lambda: isinstance(make_cat("Tom"), Cat), True)
    check("class_name_of", lambda: class_name_of(Cat()), "Cat")
    check("are_same_object", lambda: (lambda c: are_same_object(c, c))(Cat()), True)
    check("are_same_object two cats", lambda: are_same_object(Cat(), Cat()), False)
