"""Check the six archived designs, routing, rounding and both exact certificates."""

from decimal import Decimal
from itertools import combinations
from pathlib import Path
import hashlib
import json
import math

ROOT = Path(__file__).resolve().parents[1]
N, K = 18, 8
UNIT = 10**12
# Ideal squared diameter, added hops, bridge count and total check edges.
EXPECTED = {
    "initial": (9, 4, None, None),
    "selected": (9, 0, 35, 74),
    "alternative": (13, 0, 37, 73),
    "recovery-max": (13, 0, 44, 70),
    "compact-max": (9, 0, 36, 73),
    "fewest-bridges": (9, 0, 27, 81),
}


def read(path):
    return json.loads((ROOT / path).read_bytes(), parse_float=Decimal)


def supports(labels):
    return [[i for i, a in enumerate(labels) if (a >> j) & 1] for j in range(5)]


def tree_cost(row, squared, step2):
    """Minimum spanning tree diagnostic, using the 1e-9 hop tolerance.

    Each edge costs max(1, ceil(distance / step - 1e-9)) - 1. Squared
    integer comparisons avoid rounding at the hop boundaries. The result
    is a routing diagnostic, independent of any physical gate schedule.
    """
    reached, pending = {row[0]}, set(row[1:])
    total = 0
    while pending:
        length2, q = min((squared[i][j], j) for i in reached for j in pending)
        hops = 1
        while length2 * 10**18 > step2 * (hops * 10**9 + 1) ** 2:
            hops += 1
        total += hops - 1
        reached.add(q)
        pending.remove(q)
    return total


def compare_submission(data, checks, triples):
    doc = read("evidence/submission.json")
    assert (doc["n"], doc["k"], doc["distance"]["d"], doc["code_type"]) == (N, K, 3, "CSS")
    assert doc["checks"] == checks
    assert doc["locality"]["coordinates"] == data["coordinates"]
    assert doc["locality"].get("layers", 1) == data["layers"]
    for side, opposite in (("X", "Z"), ("Z", "X")):
        witness = doc["distance"][side]
        assert witness["value"] == 3 and tuple(sorted(witness["witness"])) in triples[opposite]
        assert witness["witness_provenance"]["survived_samples"] >= 1_000_000
    cert = read("evidence/submission-cert.json")
    sat = read("evidence/sat.json")
    for record in (cert, sat):
        assert record["d_exact"] and record["d"] == 3
        assert all(record["sides"][s]["exact"] and record["sides"][s]["value"] == 3 for s in "XZ")
    assert all(sat["sides"][s]["status"] == "UNSAT" for s in "XZ")
    canonical = {side: sorted(rows) for side, rows in checks.items()}
    blob = json.dumps(canonical, sort_keys=True, separators=(",", ":")).encode("ascii")
    assert cert["verification"]["checks_sha256"] == hashlib.sha256(blob).hexdigest()
    print("Submission, witnesses, certificate hash and both solver records agree.")


def diagnostics(indices, rows):
    def d(i, j):
        a, b = (x - y for x, y in zip(indices[i], indices[j]))
        return a * a + a * b + b * b

    diameter = max(d(i, j) for row in rows for i, j in combinations(row, 2))
    bridges, edges = 0, 0
    all_connected = True
    for row in rows:
        graph = [(i, j) for i, j in combinations(row, 2) if d(i, j) == 1]

        def connected(skip=None):
            seen = {row[0]}
            for _ in range(6):
                for i, j in graph:
                    if (i, j) != skip and (i in seen or j in seen):
                        seen.update([i, j])
            return len(seen) == 7

        all_connected &= connected()
        edges += len(graph)
        bridges += sum(not connected(edge) for edge in graph)
    return (diameter, bridges, edges) if all_connected else (diameter, None, None)


def measure(points, rows):
    xy = [tuple(int(u * UNIT) for u in point) for point in points]
    sq = [[(x - u) ** 2 + (y - v) ** 2 for u, v in xy] for x, y in xy]
    step2 = min(sq[i][j] for i, j in combinations(range(N), 2))
    rad2 = max(sq[i][j] for row in rows for i, j in combinations(row, 2))
    assert step2 >= UNIT**2 and rad2 < 16 * UNIT**2
    score = Decimal(4 * K * 9 * UNIT**4) / (N * rad2**2)
    cost = sum(tree_cost(row, sq, step2) for row in rows)
    return cost, Decimal(step2).sqrt() / UNIT, Decimal(rad2).sqrt() / UNIT, score


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    angle = 0.13510078027558767
    basis = [
        (math.cos(t) * 1.000000016, math.sin(t) * 1.000000016) for t in (angle, angle + math.pi / 3)
    ]
    for name, expected in EXPECTED.items():
        data = read("data/" + name + ".json")
        labels = {s: data[s.lower()] for s in "XZ"}
        checks = {s: supports(v) for s, v in labels.items()}
        rows = checks["X"] + checks["Z"]
        indices = data["indices"]
        coords = data["coordinates"]
        assert data["layers"] == 1 and len(coords) == len(indices) == N
        assert len(set(map(tuple, indices))) == N
        for (i, j), point in zip(indices, coords):
            for k, val in enumerate(point):
                assert val * UNIT == int(val * UNIT)
                assert abs(i * basis[0][k] + j * basis[1][k] - float(val)) < 5.1e-13
        rad, bridges, edges = diagnostics(indices, rows)
        cost, step, r, g = measure(coords, rows)
        assert (rad, cost, bridges, edges) == expected
        print(f"{name}: r={r:.12f} g={g:.12f} spacing={step:.12f} extra hops={cost}")
        if name == "selected":
            assert round(g, 9) == Decimal("0.197530852")
            for n in range(4, 13):
                points = [[round(u, n) for u in point] for point in coords]
                hops, minimum, _, _ = measure(points, rows)
                assert (hops == 0) == (n >= 9)
                print(f"  decimals={n} spacing={minimum:.12f} extra hops={hops}")
            triples = {
                s: {(i, j, k) for i, j, k in combinations(range(N), 3) if not (v[i] ^ v[j] ^ v[k])}
                for s, v in labels.items()
            }
            compare_submission(data, checks, triples)


if __name__ == "__main__":
    main()
