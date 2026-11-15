"""Run the Week 3 Python syntax practice checks.

Run from the project root with: python3 week_3_test_runner.py
The runner checks every practice file and reports all failures.
"""

import sys
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

PRACTICE_DIR = Path(__file__).parent / "week_3_practice"
sys.path.insert(0, str(PRACTICE_DIR))

from practice_01_points_total import points_total
from practice_02_convert_exercise_count import convert_exercise_count
from practice_03_goal_reached import goal_reached
from practice_04_print_summary import print_summary


class WeekThreePracticeChecks(unittest.TestCase):
    def test_01_points_total(self):
        self.assertEqual(points_total(100, 13, 5), 165)
        self.assertEqual(points_total(20, 0, 5), 20)

    def test_02_convert_exercise_count(self):
        self.assertEqual(convert_exercise_count("13"), 13)
        self.assertEqual(convert_exercise_count("0"), 0)

    def test_03_goal_reached(self):
        self.assertIs(goal_reached(165, 150), True)
        self.assertIs(goal_reached(100, 150), False)

    def test_04_print_summary(self):
        output = StringIO()
        with redirect_stdout(output):
            print_summary("Python Syntax", 165)
        self.assertEqual(output.getvalue(), "Python Syntax: 165 points\n")


if __name__ == "__main__":
    continue_on_failure = "--continue-on-failure" in sys.argv
    if continue_on_failure:
        sys.argv.remove("--continue-on-failure")
    unittest.main(verbosity=2, failfast=not continue_on_failure)
