"""Exercise: Init and attributes

Read lessons/02_init_and_attributes.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/06_oop/exercises/02_init_and_attributes.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/02_init_and_attributes.py.
"""

class Book:
    def __init__(self, title, author, pages=100):
        """Store title, author and pages on self. Also set self.read to False."""
        pass  # write your code here


class Point:
    def __init__(self, x=0, y=0):
        """Store x and y on self."""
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
    check("Book title", lambda: Book("Dune", "Herbert", 412).title, "Dune")
    check("Book pages", lambda: Book("Dune", "Herbert", 412).pages, 412)
    check("Book default pages", lambda: Book("Zine", "Me").pages, 100)
    check("Book read", lambda: Book("Dune", "Herbert").read, False)
    check("Point default", lambda: (Point().x, Point().y), (0, 0))
    check("Point", lambda: (Point(3, 4).x, Point(3, 4).y), (3, 4))
