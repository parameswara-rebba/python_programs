# Lesson: Mocking
# Run it from the repo root:  python 3_advanced/11_testing/lessons/07_mocking.py

"""unittest.mock replaces slow or unpredictable things (the network, the clock, random) with fakes,
so tests are fast and always give the same result."""

import random
import unittest
from unittest import mock


def roll_dice():
    return random.randint(1, 6)


def play():
    return "win" if roll_dice() == 6 else "lose"


def fetch_temperature(client, city):
    data = client.get(f"/weather/{city}")        # imagine this calls a web API
    return round(data["temp"])


class MockExamples(unittest.TestCase):
    def test_play_wins_on_six(self):
        with mock.patch("random.randint", return_value=6):     # replace random.randint for this block
            self.assertEqual(play(), "win")

    def test_play_loses_otherwise(self):
        with mock.patch("random.randint", return_value=2):
            self.assertEqual(play(), "lose")

    def test_fetch_temperature(self):
        fake_client = mock.Mock()                              # a fake object: any method works
        fake_client.get.return_value = {"temp": 21.6}
        self.assertEqual(fetch_temperature(fake_client, "Pune"), 22)
        fake_client.get.assert_called_once_with("/weather/Pune")   # check HOW it was used


if __name__ == "__main__":
    unittest.main(verbosity=2)
