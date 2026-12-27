"""Reproduce all four 29-qubit CSS designs using only the standard library.

Run python -B scripts/check.py from this directory's parent. The local
calculation uses the column lists and positions. The final comparison checks
the deposited witnesses and solver records without rerunning either solver.
"""

import hashlib
import json
from collections import Counter
from decimal import Decimal
from itertools import combinations
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N, K, M = 29, 19, 5
UNIT = 10**12
SWAPS = ((2, 6), (4, 5), (8, 10), (9, 25), (12, 19), (13, 29), (17, 21), (20, 27), (22, 23), (28, 30))
PLANAR_CYCLES = ((8, 16), (9, 17), (10, 18), (11, 12, 20, 19), (13, 21, 26), (14, 22), (23, 15))


def read(relative):
    return json.loads((ROOT / relative).read_bytes(), parse_float=Decimal)


def columns(name):
    """Reconstruct X and the permutation of its labels used for Z."""
    x = [a for a in range(1, 32) if a not in (15, 31)]
    cycles = SWAPS
    if name == "planar":
        x = [a for a in x if a.bit_count() <= 3] + [30, 29, 27, 23]
        cycles = PLANAR_CYCLES
    elif name == "wirebest24":
        cycles = ((14, 17), (19, 28))
    elif name == "connected":
        cycles = ((7, 24), (19, 28))
    image = {a: b for cycle in cycles for a, b in zip(cycle, cycle[1:] + cycle[:1])}
    return x, [image.get(a, a) for a in x]


def supports(labels):
    return [[i for i, a in enumerate(labels) if a >> j & 1] for j in range(M)]


def double_bound():
    """Bound weight-two successes given perfect correction at weights 0 and 1.

    For binary CSS codes of these dimensions and d >= 3, an X matrix
    of rank r has at least K+r distinct nonzero labels. Zero columns
    and repetitions would otherwise force more than N-K-r independent
    Z stabilizers of weight <= 2. The same argument applies to Z.
    """
    ranks = [(r, N - K - r) for r in range(N - K + 1) if all(2**j - 1 >= K + j for j in (r, N - K - r))]
    assert ranks == [(M, M)]
    # A nonzero row combination vanishes on at most 15 nonzero labels.
    # The resulting weight bound rules out all zero and repeated columns.
    assert K + M - (2 ** (M - 1) - 1) > 2
    # Retaining 29 of the 31 distinct labels leaves each such weight >= 14.
    # Mixed stabilizers use the union of the X and Z supports. The product
    # of distinct errors of weight <= 2 has weight <= 4, so one recovery
    # per syndrome can succeed on at most one such error (modulo phase).
    assert 2 ** (M - 1) - (2**M - 1 - N) > 4
    return 2 ** (N - K) - (1 + 3 * N)


def analyze_code(name, data):
    x, z = columns(name)
    assert (data["x"], data["z"]) == (x, z)
    checks = {"X": supports(x), "Z": supports(z)}
    assert all(len(set(a) & set(b)) % 2 == 0 for a in checks["X"] for b in checks["Z"])
    triples = {}
    for side, labels in (("X", x), ("Z", z)):
        assert len(labels) == len(set(labels)) == N and all(0 < v < 32 for v in labels)
        # Five unit columns imply rank five. Each nonzero row product
        # is a nonzero linear functional evaluated on the columns.
        assert all(1 << i in labels for i in range(M))
        assert min(sum((a & b).bit_count() % 2 for a in labels) for b in range(1, 32)) == 14
        assert sorted(map(len, checks[side])) == [14, 14, 14, 14, 15]
        triples[side] = {(i, j, k) for i, j, k in combinations(range(N), 3) if labels[i] ^ labels[j] ^ labels[k] == 0}
        assert len(triples[side]) == 126
    assert N - 2 * M == K
    # Distinct nonzero columns exclude undetected errors of weight 1 or 2.
    # Each surviving triple gives an opposite-type logical of weight 3,
    # below the stabilizer minimum. A mixed triple must be Y on all sites.
    common = len(triples["X"] & triples["Z"])
    logical = sum(map(len, triples.values())) + common

    # Pack the syndrome as H_X v in the low bits and H_Z u in the high
    # bits for X^u Z^v. A double error occupies two different qubits.
    sites = [(a, b << M, a | (b << M)) for a, b in zip(x, z)]
    single = {0} | {s for site in sites for s in site}
    assert len(single) == 1 + 3 * N
    doubles = Counter(a ^ b for p, q in combinations(sites, 2) for a in p for b in q)
    assert sum(doubles.values()) == 9 * comb(N, 2) and 0 not in doubles
    coverage = len(single | doubles.keys())
    successes = len(doubles.keys() - single)
    bound = double_bound()
    assert bound == 936 and successes == coverage - len(single) <= bound
    expected = (6, 258, 1024, bound) if name == "selected" else (78, 330, 1022, 934)
    assert (common, logical, coverage, successes) == expected
    print(
        f"{name}: [[{N},{K},3]] w=15  XXX/YYY/ZZZ=126/{common}/126  "
        f"L3={logical}  B={coverage}  correctable doubles={successes} "
        f"of {sum(doubles.values())} (upper bound {bound})"
    )
    return checks, triples


def tree_cost(row, squared, step2):
    """Minimum spanning tree diagnostic, using the 1e-9 hop tolerance.

    Each edge costs max(1, ceil(distance / step - 1e-9)) - 1. Squared
    integer comparisons avoid rounding at the hop boundaries. Sites with
    two qubits count as adjacent. This is not a physical gate schedule.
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


def analyze_layout(name, data, checks):
    layers = data["layers"]
    points = [tuple(v * UNIT for v in point) for point in data["coordinates"]]
    assert len(points) == N and all(len(p) == 2 and all(t == int(t) for t in p) for p in points)
    points = [tuple(map(int, p)) for p in points]
    sites = Counter(points)
    assert max(sites.values()) <= layers
    squared = [[(x - u) ** 2 + (y - v) ** 2 for u, v in points] for x, y in points]
    step2 = min(d for row in squared for d in row if d)
    rows = checks["X"] + checks["Z"]
    radius2 = max(squared[i][j] for row in rows for i, j in combinations(row, 2))
    assert step2 >= UNIT**2 and radius2 <= (7 * UNIT) ** 2
    assert layers == 2 or radius2 > (4 * UNIT) ** 2
    spacing = Decimal(step2).sqrt() / UNIT
    radius = Decimal(radius2).sqrt() / UNIT
    score = Decimal(4 * K * 3**2 * UNIT**4) / (N * layers**2 * radius2**2)
    costs = [tree_cost(row, squared, step2) for row in rows]
    if name == "selected":
        assert layers == 2 and Counter(sites.values()) == {1: 1, 2: 14}
        by_label = dict(zip(data["x"], points))
        assert all(by_label[a] == by_label[b] for a, b in SWAPS)
        assert costs == [0, 0, 0, 1, 1] * 2
        expected = ("1.000002000009", "2.879391000372", "0.085781876207")
    elif name in ("wirebest24", "connected"):
        assert layers == 2 and Counter(sites.values()) == {1: 1, 2: 14}
        assert abs(spacing - data["spacing"]) < Decimal("1e-12")
        assert abs(radius - data["radius"]) < Decimal("1e-12")
        assert [sum(costs), max(costs)] == data["routing"]
        if name == "wirebest24":
            assert data["routing"] == [4, 1]
            expected = ("1.000002000009", "2.879391000372", "0.085781876207")
        else:
            assert data["routing"] == [0, 0]
            expected = ("1.000002000009", "2.957634001485", "0.077058471666")
    else:
        assert layers == 1 and len(sites) == N
        assert abs(spacing - data["s"]) < Decimal("1e-12")
        assert abs(radius - data["r"]) < Decimal("1e-12")
        assert costs == [1, 2, 4, 1, 2, 1, 4, 5, 3, 1]
        expected = ("1.000002000001", "4.126416543836", "0.081351551468")
    assert tuple(f"{v:.12f}" for v in (spacing, radius, score)) == expected
    print(
        f"{name}: local-2d-bilayer  layers={layers}  sites={len(sites)}  "
        f"max occupancy={max(sites.values())}  spacing={spacing:.12f}  "
        f"r={radius:.12f}  g={score:.12f}  MST total={sum(costs)}  max={max(costs)}"
    )


def compare_submission(data, checks, triples):
    doc = read("evidence/submission.json")
    assert (doc["n"], doc["k"], doc["distance"]["d"], doc["code_type"]) == (N, K, 3, "CSS")
    assert doc["checks"] == checks
    assert all(doc["locality"][key] == data[key] for key in ("coordinates", "layers"))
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


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    for name in ("planar", "wirebest24", "connected", "selected"):
        data = read(f"data/{name}.json")
        checks, triples = analyze_code(name, data)
        analyze_layout(name, data, checks)
        if name == "selected":
            compare_submission(data, checks, triples)


if __name__ == "__main__":
    main()
