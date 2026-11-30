import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from scheduler import select_events, report
from brute_force import max_compatible_size, compatible

EXAMPLE = [
    ("A", 1, 4), ("B", 3, 5), ("C", 0, 6), ("D", 5, 7), ("E", 3, 9),
    ("F", 5, 9), ("G", 6, 10), ("H", 8, 11), ("I", 8, 12),
    ("J", 2, 14), ("K", 12, 16),
]


def is_valid(chosen):
    return all(compatible(chosen[i], chosen[j])
               for i in range(len(chosen)) for j in range(i + 1, len(chosen)))


def check(name, events, expected=None, brute=True):
    chosen, count = report(events)
    assert is_valid(chosen), f"{name}: selected events overlap"
    if expected is not None:
        assert count == expected, f"{name}: expected {expected}, got {count}"
    if brute:
        assert count == max_compatible_size(events), f"{name}: not maximum (brute force disagrees)"
    print(f"PASS  {name}: count={count}, selected={[e[0] for e in chosen]}"
          + ("  [matches exhaustive search]" if brute else ""))
    return chosen


def test_all():
    # 1. Provided example
    chosen = check("Dataset 1 - provided example", EXAMPLE, expected=4)
    assert [e[0] for e in chosen] == ["A", "D", "H", "K"]

    # 2. All compatible (including back-to-back events touching at a boundary)
    check("Dataset 2 - all compatible",
          [("E1", 0, 1), ("E2", 1, 2), ("E3", 2, 3), ("E4", 3, 4), ("E5", 5, 6)], expected=5)

    # 3. All overlapping
    check("Dataset 3 - all overlapping",
          [("E1", 0, 10), ("E2", 1, 9), ("E3", 2, 8), ("E4", 3, 7), ("E5", 4, 6)], expected=1)

    # 4. Identical finish times
    check("Dataset 4 - identical finish times",
          [("E1", 0, 5), ("E2", 1, 5), ("E3", 2, 5), ("E4", 4, 5), ("E5", 5, 8)], expected=2)

    # 5. Larger random dataset: validity on large, exhaustive comparison on many small
    rng = random.Random(42)

    def rand_events(n, span):
        out = []
        for i in range(n):
            s = rng.randint(0, span - 1)
            f = rng.randint(s + 1, min(span, s + 15))
            out.append((f"R{i}", s, f))
        return out

    big = rand_events(1000, 2000)
    chosen, count = report(big)
    assert is_valid(chosen)
    print(f"PASS  Dataset 5a - random, n=1000: count={count}, selection is conflict-free")

    for _ in range(200):
        small = rand_events(rng.randint(1, 12), 30)
        assert report(small)[1] == max_compatible_size(small), f"mismatch on {small}"
    print("PASS  Dataset 5b - 200 random small datasets (n<=12): greedy == exhaustive search every time")

    # Edge cases
    assert select_events([]) == []
    print("PASS  Edge case - empty input returns []")
    assert select_events([("X", 3, 4)]) == [("X", 3, 4)]
    print("PASS  Edge case - single event")
    tie = select_events([("B", 0, 5), ("A", 0, 5)])
    assert len(tie) == 1
    print("PASS  Edge case - exact ties handled deterministically:", tie)
    try:
        select_events([("bad", 5, 5)])
        raise AssertionError("expected ValueError")
    except ValueError:
        print("PASS  Edge case - invalid event (start >= finish) rejected")


if __name__ == "__main__":
    test_all()
    print("\nAll tests passed.")