"""Reproduce the 22-qubit CSS study (22-12-3-b) with the Python standard library.

Run python -B scripts/check.py from the study directory. The calculation
uses only the column lists and placements. The final comparison checks
the selected design against the archived witnesses and solver records.
"""

import hashlib
import json
from collections import Counter
from decimal import Decimal
from itertools import combinations, product
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N, K, M = 22, 12, 5
MAX_ROW = 10
UNIT = 10**12
# L3, L4, correctable double errors, total and worst per-row tree cost.
EXPECTED = {
    "initial": (100, 689, 858, 3, 2),
    "alternative": (100, 685, 887, 0, 0),
    "selected": (100, 685, 889, 0, 0),
}


def read(relative):
    return json.loads((ROOT / relative).read_bytes(), parse_float=Decimal)


def supports(labels):
    return [[i for i, a in enumerate(labels) if a >> j & 1] for j in range(M)]


def css_bounds():
    """Check the bounds for binary CSS codes of these dimensions and d >= 3.

    In a rank-r check matrix H, choose a representative column for each
    of the t distinct nonzero labels. Each remaining index gives a vector
    in ker H, supported on that index alone for a zero column or on it
    and the corresponding representative for a repeat. These N-t vectors
    are independent by their distinct nonrepresentative coordinates.
    Distance >= 3 places all of them in the opposite check space. Thus
    N-t <= N-K-r, or t >= K+r. The argument works in both directions.
    """
    ranks = [
        (r, N - K - r) for r in range(N - K + 1)
        if all(2**j - 1 >= K + j for j in (r, N - K - r))
    ]
    assert ranks == [(M, M)] == [(5, 5)]
    distinct_min = K + M
    vanishing = 2 ** (M - 1) - 1
    assert distinct_min == 17 and vanishing == 15
    # A nonzero row combination vanishes on at most 15 distinct nonzero
    # labels, so its weight on either side is at least 17 - 15 = 2.
    assert distinct_min - vanishing == 2
    # Suppose X has a zero or repeated column. Then the Z space has a
    # nonzero vector of weight <= 2. The same bound forces Z to have
    # exactly 17 distinct nonzero labels. Applying the construction above
    # to Z gives five independent vectors of weight <= 2 in the X space.
    # They form a basis. Their union of supports covers at most ten
    # positions, yet X has at least 17 distinct nonzero columns. This
    # contradiction also excludes zero or repeated Z columns by symmetry.
    assert vanishing + 2 == distinct_min
    assert N - distinct_min == M
    assert 2 * M == 10 < distinct_min
    # With all 22 columns distinct and nonzero, any nonzero pure check
    # has weight >= 7. A mixed stabilizer uses the union of its supports.
    # Two distinct errors through weight two differ by an operator of
    # weight at most four, so at most one per syndrome can be corrected.
    assert N - vanishing == 7 > 4
    return 2 ** (N - K) - (1 + 3 * N)


def light_subsets(groups, size, need):
    """Skip entire weight distributions that cannot meet the total."""
    for ones in range(size + 1):
        for twos in range(size - ones + 1):
            threes = size - ones - twos
            if ones + 2 * twos + 3 * threes < need:
                continue
            for a, b, c in product(
                combinations(groups[1], ones),
                combinations(groups[2], twos),
                combinations(groups[3], threes),
            ):
                yield a + b + c


def legal_sets():
    """Enumerate all column sets on one side with row weight <= 10.

    Deleting nine labels from the 31 nonzero five-bit columns must
    remove at least six ones from each row and at least 30 overall.
    With at most one label of weight >= 4 the sum is at most 5+8*3 = 29.
    """
    universe = frozenset(range(1, 2**M))
    heavy = [a for a in universe if a.bit_count() >= 4]
    light = {w: [a for a in universe if a.bit_count() == w] for w in (1, 2, 3)}
    counts = {}
    for number in range(2, len(heavy) + 1):
        for head in combinations(heavy, number):
            need = M * (16 - MAX_ROW) - sum(a.bit_count() for a in head)
            for tail in light_subsets(light, 9 - number, need):
                removed = head + tail
                if any(len(row) < 16 - MAX_ROW for row in supports(removed)):
                    continue
                kept = universe.difference(removed)
                assert len(kept) == N and max(map(len, supports(kept))) <= MAX_ROW
                # Each zero-sum triple a < b < c contributes its pair a,b.
                # In the full set every label lies on 15 of the 155 triples
                # and every pair lies on exactly one. Inclusion-exclusion
                # gives an independent check using only the omitted labels.
                triples = sum(
                    b < (a ^ b) and (a ^ b) in kept
                    for a, b in combinations(sorted(kept), 2)
                )
                lost = sum(a ^ b ^ c == 0 for a, b, c in combinations(removed, 3))
                assert triples == 155 - 9 * 15 + comb(9, 2) - lost
                counts[kept] = triples
    histogram = Counter(counts.values())
    assert len(counts) == 10560 and min(histogram) == 50 and histogram[50] == 40
    # Each pure type contributes at least 50 logicals. Mixed triples
    # can only increase the total, regardless of column pairing.
    print(
        f"{len(counts)} legal column sets per side, {histogram[50]} with 50 triples, "
        f"L3 >= {2 * min(histogram)}"
    )
    return counts


def analyze_code(name, data, legal, double_bound):
    x, z = data["x"], data["z"]
    assert all(type(a) is int for a in x + z)
    assert len(x) == len(z) == N and frozenset(x) in legal and frozenset(z) in legal
    checks = {"X": supports(x), "Z": supports(z)}
    assert all(len(set(a) & set(b)) % 2 == 0 for a in checks["X"] for b in checks["Z"])
    triples = {}
    for side, labels in (("X", x), ("Z", z)):
        rows = checks[side]
        assert max(map(len, rows)) <= MAX_ROW
        span = {0}
        for row in rows:
            mask = sum(1 << q for q in row)
            span |= {v ^ mask for v in span}
        assert len(span) == 2**M and min(v.bit_count() for v in span if v) >= 7
        triples[side] = {
            (i, j, k) for i, j, k in combinations(range(N), 3)
            if labels[i] ^ labels[j] ^ labels[k] == 0
        }
        assert len(triples[side]) == legal[frozenset(labels)]
    assert N - 2 * M == K
    # A nonempty component with zero syndrome has weight at least three
    # by distinct nonzero columns. A mixed triple must therefore be YYY.
    shared = len(triples["X"] & triples["Z"])
    xxx, zzz = len(triples["Z"]), len(triples["X"])
    logical3 = xxx + zzz + shared
    assert logical3 >= 2 * min(legal.values()) == 100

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
    # Keep one leader per syndrome, reserving those for identity and
    # single errors first. Unreached syndromes yield no extra successes.
    assert successes == coverage - len(reserved) <= double_bound
    assert coverage <= 2 ** (N - K)
    w = max(map(len, checks["X"] + checks["Z"]))
    print(
        f"{name}: [[{N},{K},3]]  ranks={M},{M}  w={w}  XXX/YYY/ZZZ={xxx}/{shared}/{zzz}  "
        f"L3={logical3}  L4={logical4}  double-error pairs={collisions}  "
        f"B={coverage}  correctable doubles={successes} of {sum(doubles.values())}"
    )
    return checks, triples, (logical3, logical4, successes)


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


def analyze_layout(name, data, checks):
    layers = data["layers"]
    assert layers == 1
    points = [tuple(v * UNIT for v in point) for point in data["coordinates"]]
    assert len(points) == N and all(len(p) == 2 and all(t == int(t) for t in p) for p in points)
    points = [tuple(map(int, p)) for p in points]
    assert len(set(points)) == N
    if name in EXPECTED:
        a, b = data["basis_millionths"]
        assert [a, b] == [[144143, 989557], [-784910, 619610]]
        assert all(type(v) is int for pair in data["indices"] for v in pair)
        assert points == [
            tuple((i * a[k] + j * b[k]) * (UNIT // 10**6) for k in range(2))
            for i, j in data["indices"]
        ]
        # The three squared neighbor distances in units of 10^-12.
        step_sq = [sum(t*t for t in v) for v in (a, b, [x-y for x, y in zip(a, b)])]
        assert min(step_sq) >= 10**12
        assert max(step_sq) * 10**18 < min(step_sq) * (10**9 + 1)**2
    squared = [[(x - u) ** 2 + (y - v) ** 2 for u, v in points] for x, y in points]
    step2 = min(d for row in squared for d in row if d)
    rows = checks["X"] + checks["Z"]
    radius2 = max(squared[i][j] for row in rows for i, j in combinations(row, 2))
    assert step2 >= UNIT**2 and radius2 <= (4 * UNIT) ** 2
    spacing = Decimal(step2).sqrt() / UNIT
    radius = Decimal(radius2).sqrt() / UNIT
    score = Decimal(4 * K * 3**2 * UNIT**4) / (N * layers**2 * radius2**2)
    costs = {s: [tree_cost(row, squared, step2) for row in checks[s]] for s in "XZ"}
    combined = costs["X"] + costs["Z"]
    total, worst = sum(combined), max(combined)
    print(
        f"{name}: layers={layers}  sites={N}  spacing={spacing:.12f}  "
        f"r={radius:.12f}  g={score:.12f}"
    )
    print(f"  MST X={costs['X']}  Z={costs['Z']}  total={total}  max={worst}")
    return total, worst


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


def check_moments(legal):
    """Check the moment bound for the 40 label sets and all three examples."""
    assert Counter(56 - t for t in legal.values()) == dict(enumerate([45, 240, 2310, 3890, 3675, 360, 40]))
    for columns, ntriples in legal.items():
        if ntriples == 50:
            pure = Counter(sum((a & t).bit_count() % 2 for a in columns) for t in range(1, 32))
            assert pure == {10: 12, 12: 18, 16: 1}

    def p(w):
        assert w % 2 == 0
        z = (16 - w) // 2
        return (z + 2) * (z + 1) * z * (z - 1)

    def span(labels):
        return [sum(((a & t).bit_count() % 2) << j for j, a in enumerate(labels)) for t in range(32)]

    # P((t-2)/8) = (t+14)(t+6)(t-2)(t-10) / 4096.
    poly = [1]
    for c in [14, 6, -2, -10]:
        poly = [c*a+b for a, b in zip(poly+[0], [0]+poly)]
    assert poly[-1] == 1
    fixed = p(0) + 24*p(10) + 36*p(12) + 2*p(16)
    assert fixed == 8784
    for name, (_, logical4, *_) in EXPECTED.items():
        data = read(f"data/{name}.json")
        x, z = span(data["x"]), span(data["z"])
        spectrum = Counter((a | b).bit_count() for a in x for b in z)
        mixed = Counter((a | b).bit_count() for a in x[1:] for b in z[1:])
        moments = [1, 0, 66, 732, 3*66**2 - 2*66 + 24*(300 + logical4)]
        for j, moment in enumerate(moments):
            assert sum(n*(66-4*w)**j for w, n in spectrum.items()) == 1024*moment
        total = sum(n*p(w) for w, n in spectrum.items())
        assert 4*total == sum(a*b for a, b in zip(poly, moments))
        assert total - fixed == 6*(logical4 - 685) == sum(n*p(w) for w, n in mixed.items())
        assert logical4 == 685 + 4*(mixed[22] + mixed[12] + 5*mixed[10])
        if logical4 == 685:
            assert spectrum == {0: 1, 10: 24, 12: 36, 14: 80, 16: 459, 18: 360, 20: 64}
    print("Stabilizer moments and sharp conditional L4 bound verified.")


def check_sample(legal):
    """Recompute both selection metrics and verify connectivity on the lattice."""
    data = read("data/connected-sample.json")
    assert len(data) == 130 and len({v["source"] for v in data}) == 130
    seeds = read("data/seed-labels.json")
    assert len(seeds) == 37 and seeds["13_1_121"]["z"] == read("data/initial.json")["z"]
    used = set()
    layouts = set()
    for v in data:
        source = seeds[v["seed"]]
        x, z = source["x"], source["z"][:]
        for a, b, c, d in v["switches"]:
            assert len({a, b, c, d}) == 4
            assert x[a] ^ x[b] ^ x[c] ^ x[d] == 0
            assert z[a] ^ z[b] ^ z[c] ^ z[d] == 0
            z[a], z[b] = z[b], z[a]
            z[c], z[d] = z[d], z[c]
        v["x"], v["z"] = x, z
        used.add((tuple(x), tuple(z)))
        layouts.add((tuple(x), tuple(z), tuple(map(tuple, v["indices"]))))
        assert len(x) == len(z) == N and legal[frozenset(x)] == legal[frozenset(z)] == 50
        hx, hz = supports(x), supports(z)
        assert all(len(set(a) & set(b)) % 2 == 0 for a in hx for b in hz)
        assert all((x[i] ^ x[j] ^ x[k]) or (z[i] ^ z[j] ^ z[k])
                   for i, j, k in combinations(range(N), 3))
        points = v["indices"]
        assert len(points) == len(set(map(tuple, points))) == N

        def distance2(i, j):
            a = points[i][0] - points[j][0]
            b = points[i][1] - points[j][1]
            return a*a + a*b + b*b

        # Exact triangular lattice units before the six-decimal embedding.
        assert max(distance2(i, j) for row in hx + hz for i, j in combinations(row, 2)) == 13
        edges_per_check, bridge_counts = [], []
        for row in hx + hz:
            edges = {pair for pair in combinations(row, 2) if distance2(*pair) == 1}

            def connected(edge_set):
                reached = {row[0]}
                for _ in range(len(row) - 1):
                    for i, j in edge_set:
                        if i in reached or j in reached:
                            reached.update((i, j))
                    if len(reached) == len(row):
                        return True
                return False

            assert connected(edges)
            edges_per_check.append(len(edges))
            bridge_counts.append(sum(not connected(edges - {edge}) for edge in edges))
        assert sum(bridge_counts) == v["bridges"] and bridge_counts.count(0) == v["robust"]
        assert (min(edges_per_check), sum(edges_per_check)) == (v["min_edges"], v["edges"])

        letters = [(a, b << M, a | (b << M)) for a, b in zip(x, z)]
        histogram = Counter(a ^ b for p, q in combinations(letters, 2) for a in p for b in q)
        assert len(set(histogram) - {0} - {a for site in letters for a in site}) == v["doubles"]
        assert sum(comb(c, 2) for c in histogram.values()) == 6 * 100 + 3 * v["L4"]

    assert len(used) == 107 and len(layouts) == 130
    assert min(v["L4"] for v in data) == 685
    selected = min(data, key=lambda v: (-v["doubles"], v["L4"], v["bridges"],
                                        -v["robust"], -v["min_edges"], -v["edges"]))
    alternative = min(data, key=lambda v: (v["bridges"], -v["doubles"], v["L4"]))
    for name, item in [("selected", selected), ("alternative", alternative)]:
        stored = read(f"data/{name}.json")
        assert all(item[k] == stored[k] for k in ("x", "z", "indices", "switches"))
    print("130 connected candidates with disjoint triples. Both choices reproduced.")


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    double_bound = css_bounds()
    legal = legal_sets()
    check_moments(legal)
    check_sample(legal)
    for name, expected in EXPECTED.items():
        data = read(f"data/{name}.json")
        checks, triples, spectrum = analyze_code(name, data, legal, double_bound)
        routing = analyze_layout(name, data, checks)
        actual = spectrum + routing
        assert len(expected) == len(actual)
        assert expected == actual, (name, expected, actual)
        if name == "selected":
            compare_submission(data, checks, triples)


if __name__ == "__main__":
    main()
