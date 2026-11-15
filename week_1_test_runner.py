"""Run the checks for every practice exercise in numeric order.

Run from the project root with: python3 week_1_test_runner.py
The runner checks every practice file and reports all failures.
"""

import sys
import unittest
from pathlib import Path

PRACTICE_DIR = Path(__file__).parent / "week_1_practice"
sys.path.insert(0, str(PRACTICE_DIR))

from practice_1_functions import make_greeting, name_length
from practice_1_1_treasure_tag import treasure_tag
from practice_1_2_owl_name import owl_name_length
from practice_2_arithmetic import add_numbers, add_bonus
from practice_2_1_magic_spoons import remaining_spoons
from practice_2_2_rocket_points import rocket_points
from practice_3_lists_and_loops import greet_names, count_long_names
from practice_04_coin_pouch import count_coins
from practice_05_lantern import lantern_status
from practice_06_herb_garden import count_ripe_berries
from practice_07_star_map import star_map_label
from practice_08_robot_badge import make_robot_badge
from practice_09_space_cargo import count_crystals


class PracticeChecks(unittest.TestCase):
    def test_practice_01_0_functions(self):
        self.assertEqual(make_greeting("Kyle"), "ola world Kyle")
        self.assertEqual(make_greeting(""), "ola world ")
        self.assertEqual(name_length("Kyle"), 4)
        self.assertEqual(name_length(""), 0)

    def test_practice_01_1_treasure_tag(self):
        self.assertEqual(treasure_tag("shell"), "Found: shell")
        self.assertEqual(treasure_tag(""), "Found: ")
        self.assertEqual(treasure_tag("blue gem"), "Found: blue gem")

    def test_practice_01_2_owl_name(self):
        self.assertEqual(owl_name_length("Hoot"), 4)
        self.assertEqual(owl_name_length(""), 0)
        self.assertEqual(owl_name_length("Owl 7"), 5)

    def test_practice_02_0_arithmetic(self):
        self.assertEqual(add_numbers(50, 5), 55)
        self.assertEqual(add_numbers(1, 2), 3)
        self.assertEqual(add_numbers(-2, 5), 3)
        self.assertEqual(add_bonus(1, 2, 10), 13)
        self.assertEqual(add_bonus(5, 5, 0), 10)

    def test_practice_02_1_magic_spoons(self):
        self.assertEqual(remaining_spoons(8, 3), 5)
        self.assertEqual(remaining_spoons(4, 0), 4)
        self.assertEqual(remaining_spoons(6, 6), 0)

    def test_practice_02_2_rocket_points(self):
        self.assertEqual(rocket_points(4, 3), 12)
        self.assertEqual(rocket_points(7, 1), 7)
        self.assertEqual(rocket_points(0, 5), 0)

    def test_practice_03_lists_and_loops(self):
        self.assertEqual(
            greet_names(["Kyle", "Kris"]),
            ["ola world Kyle", "ola world Kris"],
        )
        self.assertEqual(greet_names([]), [])
        self.assertEqual(count_long_names(["Ann", "Paris", "Elizabeth"]), 2)
        self.assertEqual(count_long_names([]), 0)

    def test_practice_04_coin_pouch(self):
        self.assertEqual(count_coins(3, 2), 6)
        self.assertEqual(count_coins(5, 1), 5)
        self.assertEqual(count_coins(0, 4), 0)

    def test_practice_05_lantern(self):
        self.assertEqual(lantern_status(2), "lit")
        self.assertEqual(lantern_status(0), "dark")
        self.assertEqual(lantern_status(-1), "dark")

    def test_practice_06_herb_garden(self):
        self.assertEqual(count_ripe_berries(["ripe", "green", "ripe"]), 2)
        self.assertEqual(count_ripe_berries([]), 0)
        self.assertEqual(count_ripe_berries(["green", "brown"]), 0)

    def test_practice_07_star_map(self):
        self.assertEqual(star_map_label("Orion"), "Constellation: Orion")
        self.assertEqual(star_map_label(""), "Constellation: ")
        self.assertEqual(star_map_label("Little Dipper"), "Constellation: Little Dipper")

    def test_practice_08_robot_badge(self):
        self.assertEqual(make_robot_badge("beep"), "BEEP")
        self.assertEqual(make_robot_badge("R2-D2"), "R2-D2")
        self.assertEqual(make_robot_badge("MiXeD"), "MIXED")
        self.assertEqual(make_robot_badge(""), "")

    def test_practice_09_space_cargo(self):
        self.assertEqual(count_crystals(["crystal", "water", "crystal"]), 2)
        self.assertEqual(count_crystals([]), 0)
        self.assertEqual(count_crystals(["water", "sand"]), 0)
        self.assertEqual(count_crystals(["Crystal", "crystal"]), 1)


if __name__ == "__main__":
    continue_on_failure = "--continue-on-failure" in sys.argv
    if continue_on_failure:
        sys.argv.remove("--continue-on-failure")
    unittest.main(verbosity=2, failfast=not continue_on_failure)
