"""Solution: Setup and teardown

Try exercises/05_setup_and_teardown.py yourself before reading this.
"""

import unittest


class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        return self._items.pop()

    def size(self):
        return len(self._items)


class StackTests(unittest.TestCase):
    """Write setUp to create self.stack with 1 and 2 pushed. Then write tests for:
    pop returns 2, size after a push is 3, and popping an empty stack raises IndexError."""
    def setUp(self):
        self.stack = Stack()
        self.stack.push(1)
        self.stack.push(2)

    def test_pop_returns_last(self):
        self.assertEqual(self.stack.pop(), 2)

    def test_size_after_push(self):
        self.stack.push(3)
        self.assertEqual(self.stack.size(), 3)

    def test_pop_empty(self):
        self.stack.pop()
        self.stack.pop()
        with self.assertRaises(IndexError):
            self.stack.pop()

def run_tests(case, replace=None):
    """Run a TestCase and return (tests run, problems). replace={"name": func} swaps a function first."""
    import unittest
    saved = {}
    for name, func in (replace or {}).items():
        saved[name] = globals()[name]
        globals()[name] = func
    try:
        result = unittest.TestResult()
        unittest.defaultTestLoader.loadTestsFromTestCase(case).run(result)
        return result.testsRun, len(result.failures) + len(result.errors)
    finally:
        globals().update(saved)


class FirstInStack(Stack):
    def pop(self):
        return self._items.pop(0)       # a bug: removes from the wrong end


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
    check("you wrote at least 3 tests", lambda: run_tests(StackTests)[0] >= 3, True)
    check("they pass on the real Stack", lambda: run_tests(StackTests)[1], 0)
    check("they catch a wrong-end pop", lambda: run_tests(StackTests, {"Stack": FirstInStack})[1] > 0, True)
