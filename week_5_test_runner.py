"""Run the Week 5 string practice checks.

Run from the project root with: python3 week_5_test_runner.py
The runner checks each practice file in numeric order and reports all failures.
"""

import sys
import unittest
from pathlib import Path

PRACTICE_DIR = Path(__file__).parent / "week_5_practice"
sys.path.insert(0, str(PRACTICE_DIR))

from practice_01_spam_and_eggs import spam_and_eggs
from practice_02_robot_greeting import robot_greeting
from practice_03_beacon_message import beacon_message
from practice_04_mission_label import mission_label
from practice_05_uppercase_signal import uppercase_signal
from practice_06_lowercase_message import lowercase_message
from practice_07_count_characters import count_characters
from practice_08_normalize_and_count import normalize_and_count


class WeekFivePracticeChecks(unittest.TestCase):
    def test_01_spam_and_eggs(self):
        result = spam_and_eggs()
        self.assertEqual(result, "Spam and eggs")
        self.assertEqual(result.split(), ["Spam", "and", "eggs"])

    def test_02_robot_greeting(self):
        self.assertEqual(robot_greeting("Bolt"), "Hello, Bolt!")
        self.assertEqual(robot_greeting("R2-D2"), "Hello, R2-D2!")

    def test_03_beacon_message(self):
        self.assertEqual(beacon_message("SOS", "the moon base"), "SOS from the moon base.")
        self.assertEqual(beacon_message("HELP", "Europa"), "HELP from Europa.")

    def test_04_mission_label(self):
        self.assertEqual(
            mission_label("Moon Rescue", "Bolt", "Europa"),
            "Mission: Moon Rescue | Robot: Bolt | Destination: Europa",
        )
        self.assertEqual(
            mission_label("Supply Run", "R2-D2", "Mars"),
            "Mission: Supply Run | Robot: R2-D2 | Destination: Mars",
        )

    def test_05_uppercase_signal(self):
        self.assertEqual(uppercase_signal("help"), "HELP")
        self.assertEqual(uppercase_signal("SOS 2"), "SOS 2")

    def test_06_lowercase_message(self):
        self.assertEqual(lowercase_message("READY, ROBOT!"), "ready, robot!")
        self.assertEqual(lowercase_message("SOS 2"), "sos 2")

    def test_07_count_characters(self):
        self.assertEqual(count_characters("red alert"), 9)
        self.assertEqual(count_characters(""), 0)

    def test_08_normalize_and_count(self):
        self.assertEqual(normalize_and_count("BoLt"), ("bolt", 4))
        self.assertEqual(normalize_and_count(""), ("", 0))


if __name__ == "__main__":
    continue_on_failure = "--continue-on-failure" in sys.argv
    if continue_on_failure:
        sys.argv.remove("--continue-on-failure")
    unittest.main(verbosity=2, failfast=not continue_on_failure)
