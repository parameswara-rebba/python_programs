# Lesson: Iterators
# Run it from the repo root:  python 3_advanced/09_advanced_python/lessons/01_iterators.py

"""An iterable is anything a for loop can walk through. An iterator hands out one item at a time with next()."""

numbers = [10, 20, 30]
it = iter(numbers)              # get an iterator from an iterable
print(next(it), next(it), next(it))
try:
    next(it)
except StopIteration:
    print("StopIteration: the iterator is used up")

# A for loop does exactly this for you: iter() once, then next() until StopIteration.


class Countdown:
    """A class becomes an iterator by having __iter__ and __next__."""

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1


for n in Countdown(3):
    print(n)

print(list(Countdown(5)))
print(sum(Countdown(4)))        # anything that takes an iterable works
