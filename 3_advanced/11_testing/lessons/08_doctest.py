# Lesson: Doctest
# Run it from the repo root:  python 3_advanced/11_testing/lessons/08_doctest.py

"""doctest runs the examples written inside docstrings and checks their output. Documentation that tests itself!"""


def average(numbers):
    """Return the average of a list of numbers.

    >>> average([1, 2, 3])
    2.0
    >>> average([10])
    10.0
    >>> average([])
    Traceback (most recent call last):
        ...
    ZeroDivisionError: division by zero
    """
    return sum(numbers) / len(numbers)


def shout(text):
    """
    >>> shout("hi")
    'HI!'
    """
    return text.upper() + "!"


if __name__ == "__main__":
    import doctest
    result = doctest.testmod(verbose=False)
    print(f"doctest: {result.attempted} examples tried, {result.failed} failed")

# You can also run:  python -m doctest -v this_file.py
