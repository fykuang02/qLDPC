"""Reproduce the 20-qubit CSS study (20-10-3) with the Python standard library.

Run python -B scripts/check.py from the study directory. The calculation
uses only the column lists and placements. The final comparison checks
the selected design against the archived witnesses and solver records.
"""

import hashlib
import json
from collections import Counter
from decimal import Decimal
from itertools import combinations, permutations
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N, K, M = 20, 10, 5
MAX_ROW = 8
UNIT = 10**12
# L3, L4, correctable double errors, total and worst per-row tree cost.
EXPECTED = {
    "initial": (80, 475, 729, 7, 2),
    "alternative": (80, 451, 757, 0, 0),
    "selected": (80, 451, 761, 0, 0),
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
    # At rank four, X uses 14 or 15 nonzero labels. There are at least
    # s-1 independent short vectors in the Z space. Extend s-1 of them
    # to a basis. On positions outside their combined supports, only
    # one nonzero Z label is possible. The same proof excludes (6,4).
    r, s = ranks[0]
    assert K + r == 14 and 2**r - 1 == 15
    assert N - (2**r - 1) == s - 1 == 5
    assert 2 * (s - 1) + 1 == 11 < K + s == 16
    assert ranks[1] == (M, M)
    distinct_min = K + M
    vanishing = 2 ** (M - 1) - 1
    assert distinct_min == vanishing == 15
    # A zero or repeated X column implies a nonzero Z row combination
    # of weight <= 2. This linear functional vanishes on 15 nonzero
    # labels, so at most 17 distinct nonzero Z labels occur. This in
    # turn forces at least three independent short X checks.
    opposite_max = vanishing + 2
    short = N - opposite_max
    assert opposite_max == 17 and short == 3
    # Extend three of them to an X basis. Changing basis preserves the
    # number of distinct nonzero labels. At most six sites lie in the
    # three supports. Outside them the two other rows allow at most
    # three more nonzero labels. Exchange X and Z for the reverse case.
    assert 2 * short == 6 and M - short == 2
    assert 2 * short + (2 ** (M - short) - 1) == 9 < distinct_min
    # Any 20 distinct nonzero labels have at least 40 ones.
    lightest = sorted(i.bit_count() for i in range(1, 2**M))[:N]
    assert Counter(lightest) == {1: 5, 2: 10, 3: 5}
    assert sum(lightest) == 40 == M * MAX_ROW
    # Each nonzero row combination has weight at least five. Mixed
    # stabilizer supports are unions. Distinct errors of weight <= 2
    # differ by an operator of weight at most four, so a syndrome
    # allows at most one such correction.
    assert N - vanishing == 5 > 4
    return 2 ** (N - K) - (1 + 3 * N)


def legal_sets():
    """Enumerate all five-bit column sets with maximum row weight eight.

    The cap forces equality in the 40-one lower bound. All labels of
    weights one and two occur, plus five of weight three. Each bit
    appears in three of those five triples. Their complementary pairs
    form a simple 2-regular graph on five vertices, hence a five-cycle.
    """
    universe = range(1, 2**M)
    light = frozenset(v for v in universe if v.bit_count() <= 2)
    heavy = [v for v in universe if v.bit_count() == 3]
    assert len(light) == 15 and len(heavy) == 10
    counts = {}
    for tail in combinations(heavy, N - len(light)):
        columns = light.union(tail)
        if max(map(len, supports(columns))) > MAX_ROW:
            continue
        assert all(len(row) == MAX_ROW for row in supports(columns))
        assert all(len(row) == 3 for row in supports(tail))
        triples = sum(a ^ b ^ c == 0 for a, b, c in combinations(columns, 3))
        counts[columns] = triples

    assert Counter(counts.values()) == {40: 12}
    representative = next(iter(counts))
    orbit = {
        frozenset(sum(((v >> k) & 1) << p[k] for k in range(M)) for v in representative)
        for p in permutations(range(M))
    }
    assert orbit == set(counts)
    # Each pure type contributes 40 weight-three logical Paulis.
    # A shared triple adds a mixed logical on the same three sites.
    print(f"{len(counts)} legal column sets in one orbit, 40 triples each, L3 >= 80")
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
        assert all(len(row) == MAX_ROW for row in rows)
        span = {0}
        for row in rows:
            mask = sum(1 << q for q in row)
            span |= {v ^ mask for v in span}
        assert len(span) == 2**M
        assert Counter(v.bit_count() for v in span if v) == {8: 5, 10: 16, 12: 10}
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
    assert logical3 >= 2 * min(legal.values()) == 80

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


def check_moments():
    """Use the first four moments of the single-error commutation signs."""
    def span(cols):
        return [sum(((v & t).bit_count() % 2) << i for i, v in enumerate(cols))
                for t in range(32)]

    def p(w):
        assert w % 2 == 0
        z = (14 - w) // 2
        return (z + 2) * (z + 1) * z * (z - 1)

    fixed = p(0) + 10*p(8) + 32*p(10) + 20*p(12)
    assert fixed == 4992
    for w in range(0, 21, 2):
        t = 60 - 4*w
        assert 4096*p(w) == t**4 - 160*t**2 + 2304 and p(w) >= 0
    for name, (l3, l4, *_) in EXPECTED.items():
        d = read(f"data/{name}.json")
        x, z = span(d["x"]), span(d["z"])
        spectrum = Counter((a | b).bit_count() for a in x for b in z)
        mixed = Counter((a | b).bit_count() for a in x[1:] for b in z[1:])
        moments = [1, 0, 60, 120+6*l3, 3*60**2-2*60+24*(3*l3+l4)]
        for k, moment in enumerate(moments):
            assert sum(n*(60-4*w)**k for w, n in spectrum.items()) == 1024*moment
        total = sum(n*p(w) for w, n in spectrum.items())
        assert total == 2286 + 6*l4
        assert total - fixed == sum(n*p(w) for w, n in mixed.items()) == 6*(l4-451)
        assert l4 == 451 + 4*(5*mixed[8] + mixed[10] + mixed[20])
        if l4 == 451:
            assert spectrum == {0: 1, 8: 10, 10: 32, 12: 64, 14: 344, 16: 469, 18: 104}
    print("Verified the sharp conditional fourth-moment bound and the equality spectrum.")


def check_sample(legal):
    """Recompute both selection metrics and verify connectivity on the lattice."""
    data = read("data/connected-sample.json")
    assert len(data) == 132 and len({v["source"] for v in data}) == 132
    seeds = read("data/seed-labels.json")
    assert len(seeds) == 52 and seeds["13_0_78"]["z"] == read("data/initial.json")["z"]
    for seed in seeds.values():
        x, z = seed["x"], seed["z"]
        assert len(x) == len(z) == N and legal[frozenset(x)] == legal[frozenset(z)] == 40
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
        assert len(x) == len(z) == N and legal[frozenset(x)] == legal[frozenset(z)] == 40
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
        assert sum(comb(c, 2) for c in histogram.values()) == 6 * 80 + 3 * v["L4"]

    assert len(used) == 62 and len(layouts) == 132
    assert min(v["L4"] for v in data) == 451
    assert sum(v["L4"] == 451 for v in data) == 94
    selected = min(data, key=lambda v: (v["L4"], -v["doubles"], v["bridges"],
                                        -v["robust"], -v["min_edges"], -v["edges"]))
    alternative = min(data, key=lambda v: (v["L4"], v["bridges"], -v["doubles"], -v["robust"],
                                         -v["min_edges"], -v["edges"]))
    assert (selected["bridges"], selected["edges"]) == (23, 98)
    assert (alternative["bridges"], alternative["edges"]) == (22, 99)
    for name, item in [("selected", selected), ("alternative", alternative)]:
        stored = read(f"data/{name}.json")
        assert all(item[k] == stored[k] for k in ("x", "z", "indices", "switches"))
    print("132 connected candidates with disjoint triples. Both choices reproduced.")


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    double_bound = css_bounds()
    legal = legal_sets()
    check_moments()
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
