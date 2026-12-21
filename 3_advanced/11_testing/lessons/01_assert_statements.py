# Lesson: Assert statements
# Run it from the repo root:  python 3_advanced/11_testing/lessons/01_assert_statements.py

"""The simplest test: assert condition, "message". If the condition is False, Python raises AssertionError."""


def add(a, b):
    return a + b


assert add(2, 3) == 5
assert add(-1, 1) == 0, "adding opposites should give 0"
print("all asserts passed")

try:
    assert add(2, 2) == 5, "2 + 2 should be 5?"
except AssertionError as e:
    print("AssertionError:", e)


def test_add():                     # group asserts in a function whose name starts with test_
    assert add(0, 0) == 0
    assert add(10, -3) == 7
    assert add(0.1, 0.2) != 0.3     # floats are approximate!
    assert abs(add(0.1, 0.2) - 0.3) < 1e-9


test_add()
print("test_add passed")
# Note: python -O turns asserts off, so never use assert to check user input in real programs.
