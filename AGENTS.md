# Project preferences

- Use underscores in folder and file names; avoid spaces. Name weekly practice folders `week_<number>_practice`.
- For practice material, create Python exercise files with starter functions and TODO hints, following the existing Week 1 style. Do not create a README for a practice set unless I ask for one.
- Put test runners in the project root. Keep one runner per week, named `week_<number>_test_runner.py`, and keep the combined runner named `all_test_runners.py`.
- Keep each weekly runner's checks in the same order as the numbered practice files. The combined runner should run weekly runners in order.
- Give every practice at least two test cases in its weekly runner, covering different inputs or use cases where possible. For a no-argument exercise, include at least two distinct assertions about its result.
- When a weekly test runner is run individually, stop at its first failing check.
- When `all_test_runners.py` is run, execute every check across every weekly runner and generate `result/all_tests_report.html`.
- When giving runner commands, assume they are run from the project root and show the `python3 <runner>.py` form.
