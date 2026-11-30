"""Exhaustive search for the maximum number of compatible events.

FOR TESTING ONLY - exponential time, used to verify the greedy algorithm.
"""

from itertools import combinations
from typing import List, Tuple

Event = Tuple[str, float, float]


def compatible(a: Event, b: Event) -> bool:
    """Two events are compatible if one finishes no later than the other starts."""
    return a[2] <= b[1] or b[2] <= a[1]


def max_compatible_size(events: List[Event]) -> int:
    """Try every subset size from largest to smallest; return the first feasible size."""
    n = len(events)
    for k in range(n, 0, -1):
        for subset in combinations(events, k):
            if all(compatible(subset[i], subset[j])
                   for i in range(k) for j in range(i + 1, k)):
                return k
    return 0