"""Run the Week 2 arithmetic practice checks.

Run from the project root with: python3 week_2_test_runner.py
The runner checks every practice file and reports all failures.
"""

import sys
import unittest
from pathlib import Path

PRACTICE_DIR = Path(__file__).parent / "week_2_practice"
sys.path.insert(0, str(PRACTICE_DIR))

from practice_01_arithmetic import add_numbers, add_bonus
from practice_02_magic_spoons import remaining_spoons
from practice_03_rocket_points import rocket_points
from practice_04_coin_pouch import count_coins


class WeekTwoPracticeChecks(unittest.TestCase):
    def test_01_arithmetic(self):
        self.assertEqual(add_numbers(12, 9), 21)
        self.assertEqual(add_numbers(-4, 10), 6)

    def test_01_arithmetic_bonus(self):
        self.assertEqual(add_bonus(8, 5, 3), 16)
        self.assertEqual(add_bonus(10, 6, 0), 16)

    def test_02_magic_spoons(self):
        self.assertEqual(remaining_spoons(15, 6), 9)
        self.assertEqual(remaining_spoons(4, 4), 0)

    def test_03_rocket_points(self):
        self.assertEqual(rocket_points(5, 4), 20)
        self.assertEqual(rocket_points(7, 0), 0)

    def test_04_coin_pouch(self):
        self.assertEqual(count_coins(6, 3), 18)
        self.assertEqual(count_coins(2, 1), 2)


if __name__ == "__main__":
    continue_on_failure = "--continue-on-failure" in sys.argv
    if continue_on_failure:
        sys.argv.remove("--continue-on-failure")
    unittest.main(verbosity=2, failfast=not continue_on_failure)
