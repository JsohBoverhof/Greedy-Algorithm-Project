"""Verifies the Part A counterexamples: each incorrect strategy is beaten by the
earliest-finish algorithm, and earliest-finish matches exhaustive search."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from scheduler import select_events
from strategies import earliest_start, shortest_duration, fewest_conflicts
from brute_force import max_compatible_size

EXAMPLE = [("A", 1, 4), ("B", 3, 5), ("C", 0, 6), ("D", 5, 7), ("E", 3, 9), ("F", 5, 9),
           ("G", 6, 10), ("H", 8, 11), ("I", 8, 12), ("J", 2, 14), ("K", 12, 16)]

CASES = [
    ("Earliest start - small", earliest_start, [("P", 0, 10), ("Q", 1, 2), ("R", 3, 4)]),
    ("Earliest start - assignment example", earliest_start, EXAMPLE),
    ("Shortest duration", shortest_duration, [("X", 1, 5), ("Y", 4, 6), ("Z", 5, 9)]),
    ("Fewest conflicts (13 events)", fewest_conflicts,
     [("o1", 0, 5), ("o2", 5, 10), ("o3", 10, 15), ("o4", 15, 20), ("t", 7, 13),
      ("f0", 3, 6), ("f1", 13, 19), ("f2", 17, 20), ("f3", 13, 17), ("f4", 16, 18),
      ("f5", 1, 6), ("f6", 1, 7), ("f7", 15, 17)]),
]

for name, strategy, events in CASES:
    bad = strategy(events)
    good = select_events(events)
    best = max_compatible_size(events)
    assert len(good) == best, name
    assert len(bad) < best, f"{name}: strategy was not beaten"
    print(f"PASS  {name}: strategy={len(bad)} {[e[0] for e in bad]}  "
          f"optimum={best} {[e[0] for e in good]}")
print("\nAll counterexamples verified.")
