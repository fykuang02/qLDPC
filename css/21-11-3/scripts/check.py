"""Reproduce the 21-qubit CSS study (21-11-3) with the Python standard library.

Run python -B scripts/check.py from the study directory. The calculation
uses only the column lists and placements. The final comparison checks
the selected design against the archived witnesses and solver records.
"""

import hashlib
import json
from collections import Counter
from decimal import Decimal
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N, K, M = 21, 11, 5
MAX_ROW = 9
UNIT = 10**12
# L3, L4, correctable double errors, total and worst per-row tree cost.
EXPECTED = {
    "initial": (88, 573, 797, 5, 1),
    "alternative": (88, 567, 816, 0, 0),
    "selected": (88, 547, 826, 0, 0),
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
    assert ranks == [(4, 6), (5, 5), (6, 4)]
    # Suppose X has rank four. It must use all 15 nonzero labels, so
    # the six independent vectors above form a basis of the Z space.
    # They cover at most 12 positions. This contradicts the 17 distinct
    # nonzero Z labels required by rank six. Symmetry excludes (6,4).
    r, s = ranks[0]
    assert K + r == 2**r - 1 == 15
    assert N - (K + r) == s == 6
    assert 2 * s == 12 < K + s == 17
    assert ranks[1] == (M, M)
    distinct_min = K + M
    vanishing = 2 ** (M - 1) - 1
    assert distinct_min == 16 and vanishing == 15
    # If X contains a zero or repeated column there is a nonzero Z row
    # combination of weight <= 2. As a linear functional on five bits
    # it vanishes on just 15 nonzero labels. At most two other distinct
    # labels can occur in Z, so Z gives at least four independent X
    # vectors of weight <= 2 by the same construction.
    opposite_max = vanishing + 2
    short = N - opposite_max
    assert opposite_max == 17 and short == 4
    # Extend four of them to a basis of X. Changing basis preserves the
    # number of distinct nonzero labels. At most eight positions lie in
    # the union of the four supports. Outside it only the last basis row
    # can be nonzero, giving at most one more nonzero label. This
    # contradicts the lower bound of 16. The same argument applies to Z.
    assert 2 * short == 8 and M - short == 1
    assert 2 * short + (2 ** (M - short) - 1) == 9 < distinct_min
    # Any 21 distinct nonzero columns contain at least 43 ones.
    lightest = sorted(i.bit_count() for i in range(1, 32))[:N]
    assert sum(lightest) == 43 > M * (MAX_ROW - 1)
    # With all columns distinct and nonzero, pure stabilizers have
    # weight >= 6 apart from identity. Mixed supports are unions. Two
    # distinct errors of weights <= 2 differ by an operator of weight
    # at most four, so each syndrome allows at most one such correction.
    assert N - vanishing == 6 > 4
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
    """Enumerate all column sets on one side with row weight <= 9.

    Deleting ten labels from the 31 nonzero five-bit columns must
    remove at least seven ones from each row and at least 35 overall.
    At most three labels of weight >= 4 give at most 5+2*4+7*3 = 34.
    """
    universe = frozenset(range(1, 2**M))
    heavy = [a for a in universe if a.bit_count() >= 4]
    light = {w: [a for a in universe if a.bit_count() == w] for w in (1, 2, 3)}
    counts = {}
    for number in range(4, len(heavy) + 1):
        for head in combinations(heavy, number):
            need = M * (16 - MAX_ROW) - sum(a.bit_count() for a in head)
            for tail in light_subsets(light, 10 - number, need):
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
                assert triples == 155 - 10 * 15 + comb(10, 2) - lost
                counts[kept] = triples
    histogram = Counter(counts.values())
    assert histogram == {44: 25, 45: 192, 46: 360, 47: 310, 48: 15}
    assert len(counts) == 902 and min(histogram) == 44 and histogram[44] == 25
    def orbit(omitted):
        labels = universe.difference(omitted)
        return {
            frozenset(sum(((v >> k) & 1) << p[k] for k in range(M)) for v in labels)
            for p in permutations(range(M))
        }

    a = orbit({3, 7, 15, 23, 24, 27, 28, 29, 30, 31})
    b = orbit({7, 11, 13, 22, 23, 26, 27, 28, 29, 31})
    assert len(a) == 15 and len(b) == 10 and a.isdisjoint(b)
    assert a | b == {columns for columns, n in counts.items() if n == 44}
    # Each pure type contributes at least 44 logicals. Mixed triples
    # can only increase the total, regardless of column pairing.
    print(
        f"{len(counts)} legal column sets per side, {histogram[44]} with 44 triples, "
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
        assert len(span) == 2**M and min(v.bit_count() for v in span if v) >= 6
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
    assert logical3 >= 2 * min(legal.values()) == 88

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
    if name == "selected":
        rounded = [tuple(round(z, 5) for z in xy) for xy in data["coordinates"]]
        delta = min((x-u)**2 + (y-v)**2 for (x, y), (u, v) in combinations(rounded, 2))
        assert delta < 1 and round(delta.sqrt(), 12) == Decimal("0.999994212483")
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


def check_sample(legal):
    """Recompute both selection metrics and verify connectivity on the lattice."""
    data = read("data/connected-sample.json")
    assert len(data) == 328 and len({v["source"] for v in data}) == 328
    seeds = read("data/seed-labels.json")
    assert len(seeds) == 48 and seeds["13_1_135"]["z"] == read("data/initial.json")["z"]
    for seed in seeds.values():
        x, z = seed["x"], seed["z"]
        assert len(x) == len(z) == N and legal[frozenset(x)] == legal[frozenset(z)] == 44
        assert all(len(set(a) & set(b)) % 2 == 0 for a in supports(x) for b in supports(z))
        assert all((x[i] ^ x[j] ^ x[k]) or (z[i] ^ z[j] ^ z[k])
                   for i, j, k in combinations(range(N), 3))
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
        assert len(x) == len(z) == N and legal[frozenset(x)] == legal[frozenset(z)] == 44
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
        assert sum(comb(c, 2) for c in histogram.values()) == 6 * 88 + 3 * v["L4"]

    assert len(used) == 156 and len(layouts) == 328
    assert min(v["L4"] for v in data) == 547
    selected = min(data, key=lambda v: (-v["doubles"], v["L4"], v["bridges"],
                                        -v["robust"], -v["min_edges"], -v["edges"]))
    alternative = min(data, key=lambda v: (v["bridges"], -v["doubles"], v["L4"], -v["robust"],
                                         -v["min_edges"], -v["edges"]))
    for name, item in [("selected", selected), ("alternative", alternative)]:
        stored = read(f"data/{name}.json")
        assert all(item[k] == stored[k] for k in ("x", "z", "indices", "switches"))
    print("328 connected candidates with disjoint triples. Both choices reproduced.")


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    double_bound = css_bounds()
    legal = legal_sets()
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
