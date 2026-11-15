"""Run the Week 4 practice checks.

Run from the project root with: python3 week_4_test_runner.py
The runner checks every practice file and reports all failures.
"""

import sys
import unittest
from pathlib import Path

PRACTICE_DIR = Path(__file__).parent / "week_4_practice"
sys.path.insert(0, str(PRACTICE_DIR))

from practice_01_meal_total import add_tax, add_tip, round_total
from practice_02_signal_character import signal_character
from practice_03_robot_badge_edges import badge_edges
from practice_04_decode_beacon import decode_beacon
from practice_05_string_formatting_percent import format_date, format_greeting


class WeekFourPracticeChecks(unittest.TestCase):
    def test_01_add_tax(self):
        self.assertAlmostEqual(add_tax(44.50, 6.75 / 100), 47.50375)
        self.assertAlmostEqual(add_tax(20.00, 0), 20.00)

    def test_01_add_tip(self):
        meal_with_tax = add_tax(44.50, 6.75 / 100)
        self.assertAlmostEqual(add_tip(meal_with_tax, 15 / 100), 54.6293125)
        self.assertAlmostEqual(add_tip(20.00, 0), 20.00)

    def test_01_round_total(self):
        self.assertEqual(round_total(54.6293125), 54.63)
        self.assertEqual(round_total(20), 20)

    def test_02_signal_character(self):
        self.assertEqual(signal_character("PYTHON", 1), "Y")
        self.assertEqual(signal_character("PYTHON", 0), "P")
        self.assertEqual(signal_character("PYTHON", 5), "N")

    def test_03_robot_badge_edges(self):
        self.assertEqual(badge_edges("R2D2"), "R2")
        self.assertEqual(badge_edges("MONTY"), "MY")

    def test_04_decode_beacon(self):
        self.assertEqual(decode_beacon("S4O2S"), "SOS")
        self.assertEqual(decode_beacon("P1A2W"), "PAW")

    def test_05_string_formatting_percent(self):
        self.assertEqual(format_greeting("Mike"), "Hello Mike")
        self.assertEqual(format_greeting("Bolt"), "Hello Bolt")
        self.assertEqual(format_date(6), "03 - 06 - 2019")
        self.assertEqual(format_date(14), "03 - 14 - 2019")


if __name__ == "__main__":
    unittest.main(verbosity=2, failfast=False)
