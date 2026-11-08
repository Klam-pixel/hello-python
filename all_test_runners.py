"""Run each week's test runner from the project root.

Run with: python3 all_test_runners.py
Every runner is attempted, and this script exits with an error if any fail.
"""

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RUNNERS = (
    "week_1_test_runner.py",
    "week_2_test_runner.py",
    "week_3_test_runner.py",
    "week_4_test_runner.py",
)


def main() -> int:
    failed_runners = []

    for runner in RUNNERS:
        print(f"\n=== Running {runner} ===", flush=True)
        result = subprocess.run([sys.executable, str(ROOT / runner)], cwd=ROOT)
        if result.returncode != 0:
            failed_runners.append(runner)

    if failed_runners:
        print("\nFailed runners: " + ", ".join(failed_runners))
        return 1

    print("\nAll test runners passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
