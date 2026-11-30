# Greedy Algorithm Design Project: Auditorium Scheduling

Selects the maximum number of non-overlapping events using the earliest-finish-time greedy rule.

## Layout
- `src/scheduler.py` - greedy algorithm (O(n log n))
- `src/brute_force.py` - exhaustive search, used for testing only
- `src/strategies.py` - the incorrect strategies from Part A (to verify counterexamples)
- `tests/test_scheduler.py` - five datasets plus edge cases, checked against brute force
- `tests/test_counterexamples.py` - verifies the Part A counterexamples
- `report/Greedy_Algorithm_Report.docx` - written report (Parts A-E)

## Run
```
python src/scheduler.py          # runs the provided example
python tests/test_scheduler.py          # algorithm tests
python tests/test_counterexamples.py    # Part A counterexample checks
```
Requires Python 3.8+, no extra packages.
