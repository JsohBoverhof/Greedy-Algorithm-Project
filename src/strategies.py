"""Alternative greedy strategies from Part A, implemented so that the
counterexamples in the report can be verified by running code.

Only earliest-finish (scheduler.select_events) is correct.
"""

from typing import List, Tuple

Event = Tuple[str, float, float]


def overlaps(a: Event, b: Event) -> bool:
    return not (a[2] <= b[1] or b[2] <= a[1])


def _greedy(events: List[Event], key) -> List[Event]:
    """Repeatedly pick the remaining event minimizing key(event, remaining),
    then discard every event that overlaps it."""
    remaining = list(events)
    chosen: List[Event] = []
    while remaining:
        pick = min(remaining, key=lambda e: key(e, remaining))
        chosen.append(pick)
        remaining = [e for e in remaining if e is not pick and not overlaps(e, pick)]
    return chosen


def earliest_start(events):
    return _greedy(events, lambda e, rem: (e[1], e[2], e[0]))


def shortest_duration(events):
    return _greedy(events, lambda e, rem: (e[2] - e[1], e[1], e[0]))


def fewest_conflicts(events):
    return _greedy(events, lambda e, rem: (sum(overlaps(e, o) for o in rem if o is not e), e[1], e[0]))
