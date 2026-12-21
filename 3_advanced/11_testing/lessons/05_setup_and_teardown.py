# Lesson: Setup and teardown
# Run it from the repo root:  python 3_advanced/11_testing/lessons/05_setup_and_teardown.py

"""setUp runs before EVERY test and tearDown after; each test starts from the same fresh state.
setUpClass / tearDownClass run once for the whole class."""

import unittest


class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add(self, name, qty=1):
        self.items[name] = self.items.get(name, 0) + qty

    def total_items(self):
        return sum(self.items.values())


class CartTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        print("\n  setUpClass: once, before all tests")

    def setUp(self):
        print("\n  setUp: a fresh cart", end="")
        self.cart = ShoppingCart()
        self.cart.add("apple", 2)

    def tearDown(self):
        print(" | tearDown", end="")

    def test_add_new(self):
        self.cart.add("pear")
        self.assertEqual(self.cart.total_items(), 3)

    def test_add_existing(self):
        self.cart.add("apple", 3)
        self.assertEqual(self.cart.items["apple"], 5)       # not affected by the other test


if __name__ == "__main__":
    unittest.main(verbosity=2)
