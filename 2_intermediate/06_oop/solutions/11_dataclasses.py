"""Solution: Dataclasses

Try exercises/11_dataclasses.py yourself before reading this.
"""

from dataclasses import dataclass, field


# Turn Book into a dataclass with fields: title (str), author (str), year (int), and
# ratings (list of ints, default empty list). Add a method average_rating() that
# returns the average rating, or 0 if there are no ratings.
@dataclass
class Book:
    title: str
    author: str
    year: int
    ratings: list[int] = field(default_factory=list)

    def average_rating(self):
        if not self.ratings:
            return 0
        return sum(self.ratings) / len(self.ratings)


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
