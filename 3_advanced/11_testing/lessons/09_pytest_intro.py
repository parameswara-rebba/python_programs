# Lesson: pytest intro
# Run it from the repo root:  python 3_advanced/11_testing/lessons/09_pytest_intro.py

"""pytest is the most popular test tool. Tests are plain functions using plain assert.

Install it once:   python -m pip install pytest
Run it:            python -m pytest 3_advanced/11_testing/lessons/09_pytest_intro.py -v

pytest finds functions named test_* and shows exactly which values differed when an assert fails.
This file also runs without pytest: the bottom part calls the tests directly.
"""


def slugify(title):
    return "-".join(title.lower().split())


def test_simple():
    assert slugify("Hello World") == "hello-world"


def test_extra_spaces():
    assert slugify("  Learn   Python  ") == "learn-python"


# With pytest you can run one test many times with different data:
#
#   import pytest
#
#   @pytest.mark.parametrize("title, expected", [
#       ("A B", "a-b"),
#       ("ONE", "one"),
#   ])
#   def test_many(title, expected):
#       assert slugify(title) == expected
#
#   def test_error():
#       with pytest.raises(ZeroDivisionError):
#           1 / 0

if __name__ == "__main__":
    for test in [test_simple, test_extra_spaces]:
        test()
        print("passed:", test.__name__)
    try:
        import pytest  # noqa: F401
        print("pytest is installed: try the command at the top of this file")
    except ImportError:
        print("pytest is not installed yet: python -m pip install pytest")
