# Lesson: Dunder methods
# Run it from the repo root:  python 2_intermediate/06_oop/lessons/09_dunder_methods.py

"""Special "dunder" (double underscore) methods let your objects work with print, ==, +, len, and more."""


class Money:
    def __init__(self, amount, currency="USD"):
        self.amount = amount
        self.currency = currency

    def __str__(self):                  # used by print() and str()
        return f"{self.amount:.2f} {self.currency}"

    def __repr__(self):                 # used in lists and the REPL: show how to rebuild it
        return f"Money({self.amount!r}, {self.currency!r})"

    def __eq__(self, other):            # ==
        return self.amount == other.amount and self.currency == other.currency

    def __add__(self, other):           # +
        return Money(self.amount + other.amount, self.currency)

    def __lt__(self, other):            # < (also lets sorted() work)
        return self.amount < other.amount


a, b = Money(5), Money(7.5)
print(a, "+", b, "=", a + b)
print([a, b])
print(a == Money(5), a < b)
print(sorted([b, a]))


class Playlist:
    def __init__(self, songs):
        self.songs = songs

    def __len__(self):                  # len()
        return len(self.songs)

    def __getitem__(self, index):       # playlist[i] and for loops
        return self.songs[index]

    def __contains__(self, song):       # in
        return song in self.songs


p = Playlist(["intro", "verse", "outro"])
print(len(p), p[0], "verse" in p)
for song in p:
    print(" -", song)
