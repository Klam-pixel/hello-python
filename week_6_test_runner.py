"""Run the Week 6 date and time practice checks.

Run from the project root with: python3 week_6_test_runner.py
The runner stops at the first failing check.
"""

import sys
import unittest
from datetime import datetime
from pathlib import Path

PRACTICE_DIR = Path(__file__).parent / "week_6_practice"
sys.path.insert(0, str(PRACTICE_DIR))

from practice_01_current_time import current_time
from practice_02_date_parts import date_parts
from practice_03_time_parts import time_parts
from practice_04_format_date import format_date
from practice_05_format_datetime import format_datetime
from practice_06_date_substitution import format_slash_date
from practice_07_time_substitution import format_clock_time
from practice_08_datetime_substitution import format_timestamp
from practice_09_time_with_seconds import format_time_with_seconds
from practice_10_written_date import format_written_date
from practice_11_readable_timestamp import format_readable_timestamp
from practice_12_full_timestamp import format_full_timestamp
from practice_13_iso_timestamp_substitution import format_iso_timestamp


class WeekSixPracticeChecks(unittest.TestCase):
    def test_01_current_time(self):
        result = current_time()
        self.assertIsInstance(result, datetime)
        self.assertTrue(1 <= result.month <= 12)

    def test_02_date_parts(self):
        self.assertEqual(date_parts(datetime(2026, 12, 4, 21, 31, 46)), (2026, 12, 4))
        self.assertEqual(date_parts(datetime(2000, 1, 1)), (2000, 1, 1))

    def test_03_time_parts(self):
        self.assertEqual(time_parts(datetime(2026, 12, 4, 21, 31, 46)), (21, 31, 46))
        self.assertEqual(time_parts(datetime(2000, 1, 1, 0, 0, 5)), (0, 0, 5))

    def test_04_format_date(self):
        self.assertEqual(format_date(datetime(2026, 12, 4, 21, 31)), "2026-12-04")
        self.assertEqual(format_date(datetime(2000, 1, 2, 8, 9)), "2000-01-02")

    def test_05_format_datetime(self):
        self.assertEqual(format_datetime(datetime(2026, 12, 4, 9, 5)), "2026-12-04 09:05")
        self.assertEqual(format_datetime(datetime(2000, 1, 2, 0, 0)), "2000-01-02 00:00")

    def test_06_date_substitution(self):
        self.assertEqual(format_slash_date(datetime(2026, 12, 4)), "12/04/2026")
        self.assertEqual(format_slash_date(datetime(2000, 1, 2)), "01/02/2000")

    def test_07_time_substitution(self):
        self.assertEqual(format_clock_time(datetime(2026, 12, 4, 9, 5)), "09:05")
        self.assertEqual(format_clock_time(datetime(2000, 1, 2, 23, 8)), "23:08")

    def test_08_datetime_substitution(self):
        self.assertEqual(
            format_timestamp(datetime(2026, 12, 4, 9, 5)),
            "12/04/2026 at 09:05",
        )
        self.assertEqual(
            format_timestamp(datetime(2000, 1, 2, 23, 8)),
            "01/02/2000 at 23:08",
        )

    def test_09_time_with_seconds(self):
        self.assertEqual(
            format_time_with_seconds(datetime(2026, 12, 4, 18, 20, 9)),
            "18:20:09",
        )
        self.assertEqual(
            format_time_with_seconds(datetime(2000, 1, 2, 0, 3, 5)),
            "00:03:05",
        )

    def test_10_written_date(self):
        self.assertEqual(
            format_written_date(datetime(2026, 12, 4)), "December 04, 2026"
        )
        self.assertEqual(format_written_date(datetime(2000, 1, 2)), "January 02, 2000")

    def test_11_readable_timestamp(self):
        self.assertEqual(
            format_readable_timestamp(datetime(2026, 12, 4, 18, 20)),
            "December 04, 2026 at 06:20 PM",
        )
        self.assertEqual(
            format_readable_timestamp(datetime(2000, 1, 2, 0, 3)),
            "January 02, 2000 at 12:03 AM",
        )

    def test_12_full_timestamp(self):
        self.assertEqual(
            format_full_timestamp(datetime(2026, 12, 6, 18, 9, 15)),
            "12/06/2026 18:09:15",
        )
        self.assertEqual(
            format_full_timestamp(datetime(2000, 1, 2, 0, 3, 5)),
            "01/02/2000 00:03:05",
        )

    def test_13_iso_timestamp_substitution(self):
        self.assertEqual(
            format_iso_timestamp(datetime(2026, 12, 6, 18, 9, 15)),
            "2026-12-06 18:09:15",
        )
        self.assertEqual(
            format_iso_timestamp(datetime(2000, 1, 2, 0, 3, 5)),
            "2000-01-02 00:03:05",
        )


if __name__ == "__main__":
    continue_on_failure = "--continue-on-failure" in sys.argv
    if continue_on_failure:
        sys.argv.remove("--continue-on-failure")
    unittest.main(verbosity=2, failfast=not continue_on_failure)
