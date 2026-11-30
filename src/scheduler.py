"""Greedy interval scheduling: maximize the number of non-overlapping events.

Greedy rule: always pick the compatible event with the earliest finish time.
An event ending at time t is compatible with one starting at t.
"""

from typing import List, Tuple

# An event is (name, start, finish) with start < finish.
Event = Tuple[str, float, float]


def select_events(events: List[Event]) -> List[Event]:
    """Return a maximum-size set of mutually compatible events.

    Runs in O(n log n): sorting dominates, then one linear scan.
    Handles empty input (returns []) and single-event input.
    Ties in finish time are broken by start time, then name, so output
    is deterministic.
    """
    for name, s, f in events:
        if not s < f:
            raise ValueError(f"Event {name!r} must have start < finish (got {s}, {f})")

    ordered = sorted(events, key=lambda e: (e[2], e[1], e[0]))
    selected: List[Event] = []
    last_finish = float("-inf")
    for event in ordered:
        if event[1] >= last_finish:  # compatible: starts at or after last finish
            selected.append(event)
            last_finish = event[2]
    return selected


def report(events: List[Event]) -> Tuple[List[Event], int]:
    """Convenience wrapper: return the selected events and their count."""
    chosen = select_events(events)
    return chosen, len(chosen)


if __name__ == "__main__":
    example = [
        ("A", 1, 4), ("B", 3, 5), ("C", 0, 6), ("D", 5, 7), ("E", 3, 9),
        ("F", 5, 9), ("G", 6, 10), ("H", 8, 11), ("I", 8, 12),
        ("J", 2, 14), ("K", 12, 16),
    ]
    chosen, count = report(example)
    print("Selected:", [e[0] for e in chosen])
    print("Count:", count)