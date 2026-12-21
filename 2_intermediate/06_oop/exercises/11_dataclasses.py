"""Exercise: Dataclasses

Read lessons/11_dataclasses.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/06_oop/exercises/11_dataclasses.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/11_dataclasses.py.
"""

from dataclasses import dataclass, field


# Turn Book into a dataclass with fields: title (str), author (str), year (int), and
# ratings (list of ints, default empty list). Add a method average_rating() that
# returns the average rating, or 0 if there are no ratings.
pass  # write your code here


def rated_book():
    b = Book("Dune", "Herbert", 1965)
    b.ratings.extend([4, 5])
    return b.average_rating()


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
    check("fields", lambda: Book("Dune", "Herbert", 1965).year, 1965)
    check("equality", lambda: Book("A", "B", 1) == Book("A", "B", 1), True)
    check("repr", lambda: repr(Book("A", "B", 1)), "Book(title='A', author='B', year=1, ratings=[])")
    check("average_rating none", lambda: Book("A", "B", 1).average_rating(), 0)
    check("average_rating", rated_book, 4.5)
