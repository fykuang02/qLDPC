"""Reproduce the 30-qubit CSS study with the Python standard library.

Run python -B scripts/check.py from the study directory. The calculation
uses only the column lists and placements. The final comparison checks
the selected design against the archived witnesses and solver records.
"""

import hashlib
import json
from collections import Counter
from decimal import Decimal
from itertools import combinations
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N, K, M = 30, 20, 5
UNIT = 10**12
# Physical logical Pauli counts L3 and L4, total and worst per-row tree cost.
EXPECTED = {
    "initial": (392, 2695, 6, 1),
    "connected": (280, 2599, 0, 0),
    "selected": (280, 2615, 4, 1),
}


def read(relative):
    return json.loads((ROOT / relative).read_bytes(), parse_float=Decimal)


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
    # Retaining 30 of the 31 distinct labels leaves each such weight >= 15.
    # Mixed stabilizers use the union of the X and Z supports. The product
    # of distinct errors of weight <= 2 has weight <= 4, so one recovery
    # per syndrome can succeed on at most one such error (modulo phase).
    assert 2 ** (M - 1) - (2**M - 1 - N) > 4
    return 2 ** (N - K) - (1 + 3 * N)


def analyze_code(name, data):
    x, z = data["x"], data["z"]
    assert all(type(a) is int for a in x + z)
    assert x == list(range(1, N + 1)) and sorted(z) == x
    checks = {"X": supports(x), "Z": supports(z)}
    assert all(len(set(a) & set(b)) % 2 == 0 for a in checks["X"] for b in checks["Z"])
    triples = {}
    for side, labels in (("X", x), ("Z", z)):
        rows = checks[side]
        assert list(map(len, rows)) == [15] * M
        # A mixed stabilizer has the union of the two supports, so the
        # minimum over pure stabilizers also bounds its weight.
        span = {0}
        for row in rows:
            mask = sum(1 << q for q in row)
            span |= {v ^ mask for v in span}
        assert len(span) == 2**M and min(v.bit_count() for v in span if v) == 15
        triples[side] = {
            (i, j, k) for i, j, k in combinations(range(N), 3)
            if labels[i] ^ labels[j] ^ labels[k] == 0
        }
        assert len(triples[side]) == 140
    assert N - 2 * M == K
    # A nonempty component with zero syndrome has weight at least three
    # by distinct nonzero columns. A mixed triple must therefore be YYY.
    shared = len(triples["X"] & triples["Z"])
    logical3 = len(triples["X"]) + len(triples["Z"]) + shared

    # Pack H_X v in the low bits and H_Z u in the high bits for X^u Z^v.
    # Descending weights allow exactly one choice of I, Z, X or Y per qubit.
    sites = [(a, b << M, a | (b << M)) for a, b in zip(x, z)]
    counts = [Counter({0: 1})] + [Counter() for _ in range(4)]
    for letters in sites:
        for weight in range(4, 0, -1):
            for syndrome, number in counts[weight - 1].items():
                for letter in letters:
                    counts[weight][syndrome ^ letter] += number
    for weight, histogram in enumerate(counts):
        assert sum(histogram.values()) == comb(N, weight) * 3**weight
    # No nonidentity stabilizer occurs through weight four. All positive
    # weights at syndrome zero in these histograms are logical Paulis.
    assert [counts[w][0] for w in range(1, 4)] == [0, 0, logical3]
    logical4 = counts[4][0]
    assert (logical3, logical4) == EXPECTED[name][:2]

    # Independently enumerate doubles. Two distinct doubles with the same
    # syndrome multiply to a logical of weight three or four. A triple
    # allows three choices of shared site and two ways to split its Pauli
    # between the other two sites' errors. A quadruple has three pairings.
    doubles = Counter(a ^ b for p, q in combinations(sites, 2) for a in p for b in q)
    assert doubles == counts[2]
    collisions = sum(comb(n, 2) for n in doubles.values())
    assert collisions == 6 * logical3 + 3 * logical4
    reserved = {0} | set(counts[1])
    assert len(reserved) == 1 + 3 * N
    coverage = len(reserved | set(doubles))
    successes = len(set(doubles) - reserved)
    assert coverage == 2 ** (N - K) == 1024
    assert successes == double_bound() == 933
    print(
        f"{name}: [[{N},{K},3]]  ranks={M},{M}  w=15  XXX/YYY/ZZZ=140/{shared}/140  "
        f"L3={logical3}  L4={logical4}  double-error pairs={collisions}  "
        f"B={coverage}  correctable doubles={successes} of {sum(doubles.values())}"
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
    assert layers == 2
    points = [tuple(v * UNIT for v in point) for point in data["coordinates"]]
    assert len(points) == N and all(len(p) == 2 and all(t == int(t) for t in p) for p in points)
    points = [tuple(map(int, p)) for p in points]
    sites = Counter(points)
    assert len(sites) == 15 and set(sites.values()) == {layers}
    # X uses labels 1..30 in order. Swaps within a site preserve the
    # projected support of each row, with multiplicity.
    z = data["z"]
    for i, label in enumerate(z):
        j = label - 1
        assert points[i] == points[j] and z[j] == i + 1
    swaps = sum(i + 1 < label for i, label in enumerate(z))
    for a, b in zip(checks["X"], checks["Z"]):
        assert Counter(points[i] for i in a) == Counter(points[i] for i in b)

    squared = [[(x - u) ** 2 + (y - v) ** 2 for u, v in points] for x, y in points]
    step2 = min(d for row in squared for d in row if d)
    rows = checks["X"] + checks["Z"]
    radius2 = max(squared[i][j] for row in rows for i, j in combinations(row, 2))
    assert step2 >= UNIT**2 and radius2 <= (7 * UNIT) ** 2
    spacing = Decimal(step2).sqrt() / UNIT
    radius = Decimal(radius2).sqrt() / UNIT
    score = Decimal(4 * K * 3**2 * UNIT**4) / (N * layers**2 * radius2**2)
    costs = {s: [tree_cost(row, squared, step2) for row in checks[s]] for s in "XZ"}
    assert costs["X"] == costs["Z"]
    combined = costs["X"] + costs["Z"]
    assert (sum(combined), max(combined)) == EXPECTED[name][2:]
    if "routing" in data:
        assert [sum(combined), max(combined)] == data["routing"]
    for key, value in (("spacing", spacing), ("radius", radius)):
        if key in data:
            assert abs(data[key] - value) < Decimal("1e-12")
    print(
        f"{name}: layers={layers}  sites={len(sites)}  max occupancy={max(sites.values())}  "
        f"label swaps={swaps}  spacing={spacing:.12f}  r={radius:.12f}  g={score:.12f}"
    )
    print(f"  MST X={costs['X']}  Z={costs['Z']}  total={sum(combined)}  max={max(combined)}")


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
    for name in EXPECTED:
        data = read(f"data/{name}.json")
        checks, triples = analyze_code(name, data)
        analyze_layout(name, data, checks)
        if name == "selected":
            compare_submission(data, checks, triples)


if __name__ == "__main__":
    main()
