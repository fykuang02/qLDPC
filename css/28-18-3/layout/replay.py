"""Reconstruct the 28-site layout from six circle intersections and a permutation."""
from itertools import combinations
from math import ceil, cos, dist, sin, sqrt
from pathlib import Path
import csv
import json

BASE = Path(__file__).resolve().parent
SPACING = 1.000002
# Entry (k, i, j, sign) places site k at the indicated intersection of
# circles about sites i and j, of common radius SPACING. All indices start at 0.
MOVES = (
    (0, 2, 17, 1), (1, 4, 6, 1), (3, 9, 13, 1),
    (7, 11, 18, -1), (14, 15, 22, 1), (21, 8, 24, 1),
)
# Entry q gives the site assigned to physical qubit q after the moves.
ORDER = (
    3, 1, 5, 0, 4, 2, 6, 14, 18, 16, 20, 15, 25, 17,
    7, 11, 9, 13, 8, 26, 19, 21, 24, 27, 22, 10, 12, 23,
)


def load(name):
    with (BASE / name).open(encoding="utf-8-sig", newline="") as stream:
        return [tuple(map(float, pair)) for pair in csv.reader(stream)]


def reconstruct():
    points = load("../data/coordinates.csv")
    for k, i, j, sign in MOVES:
        x, y = points[i]
        a, b = points[j]
        t = sign * sqrt(SPACING**2 / dist(points[i], points[j])**2 - 0.25)
        points[k] = (round((x+a)/2 + t*(y-b), 12),
                     round((y+b)/2 + t*(a-x), 12))
    if sorted(ORDER) != list(range(len(points))):
        raise ValueError("Expected a permutation of the sites.")
    return [points[i] for i in ORDER]



def rigid(points):
    angle = 0.9760121927910367
    dx, dy = 0.11271225187896394e-6, -0.09222787288122847e-6
    factor = 1.00000030 / min(dist(a, b) for a, b in combinations(points, 2))
    c, t = cos(angle), sin(angle)
    return [(round(factor*(x*c-y*t)+dx, 12), round(factor*(x*t+y*c)+dy, 12))
            for x, y in points]


def diagnostic(points, rows):
    # Prim's algorithm on the complete support graph. The same edge
    # weights are used by QEC Challenge's check_routing_cost.
    step = min(dist(a, b) for a, b in combinations(points, 2))
    diameter = max(dist(points[i], points[j]) for row in rows
                   for i, j in combinations(row, 2))
    assert step >= 1 and diameter <= 4
    costs = []
    for row in rows:
        reached, left = {row[0]}, set(row[1:])
        cost = 0
        while left:
            length, k = min((dist(points[i], points[j]), j)
                            for i in reached for j in left)
            cost += max(0, ceil(length / step - 1e-9) - 1)
            reached.add(k)
            left.remove(k)
        costs.append(cost)
    return step, diameter, costs


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    root = BASE.parent
    draft = json.loads((root / "data/candidate.json").read_bytes())
    doc = json.loads((root / "evidence/submission.json").read_bytes())
    assert doc["checks"] == draft["checks"]
    assert doc["k"] == 18 and doc["distance"]["d"] == 3
    rows = doc["checks"]["X"] + doc["checks"]["Z"]
    points = reconstruct()
    assert points == load("connected.csv")
    actual = doc["locality"]["coordinates"]
    replay = rigid(points)
    error = max(abs(a-b) for p, q in zip(replay, actual) for a, b in zip(p, q))
    assert len(actual) == len(replay) == 28 and error < 1.1e-12
    print(f"Maximum coordinate difference from submission {error:.2g}")
    original = diagnostic(draft["locality"]["coordinates"], rows)
    assert original[2] == [1, 1, 1, 2, 4, 2, 1, 1, 3, 3]
    for digits, ref in zip(range(6, 13), [121, 122, 112, 0, 0, 0, 0]):
        points = [[round(v, digits) for v in pair] for pair in actual]
        step, r, costs = diagnostic(points, rows)
        assert sum(costs) == ref
        print(f"{digits} decimals  spacing={step:.12f}  diameter={r:.12f}  "
              f"MST={sum(costs)}")
    assert r < original[1] and all(cost == 0 for cost in costs)
    for side in "XZ":
        assert doc["distance"][side]["witness"] == draft["distance"][side]["witness"]
        assert doc["distance"][side]["witness_provenance"]["survived_samples"] == 1_000_000
    for path in ("submission-cert.json", "sat.json"):
        cert = json.loads((root / "evidence" / path).read_bytes())
        assert cert["d_exact"] and all(cert["sides"][s]["value"] == 3 for s in "XZ")
    print(f"Submitted geometric score {4 * 18 * 9 / (28 * r**4):.12f}")


if __name__ == "__main__":
    main()
