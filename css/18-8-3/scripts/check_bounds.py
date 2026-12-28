"""Check the weight and triple bounds for binary CSS codes at [[18,8,3]].

Run python -B scripts/check_bounds.py from the study directory. This
standard-library check also counts physical Paulis for all six designs.
The separate classification of commuting pairs gives the global bounds
on logical quadruples and double-error recovery at equality.
"""

import json
from collections import Counter
from functools import reduce
from itertools import combinations, permutations, product
from math import comb
from operator import xor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N, K, M = 18, 8, 5
MAX_ROW = 7
LABELS = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 16, 17, 18, 20, 25, 26, 28)
PURE = {7: 5, 8: 3, 9: 7, 10: 12, 11: 3, 13: 1}


def css_bounds():
    """Allow degeneracy, n <= 18, k >= 8 and distance at least three.

    Given t distinct nonzero columns on one side, mark one representative
    of each. Every unmarked site gives a kernel vector supported on that
    site alone for a zero or paired with the representative for a repeat.
    The n-t vectors are independent by their unmarked coordinates. Distance
    puts them in the opposite row space. Thus t >= k + rank on each side.
    """
    surviving = []
    for n in range(K, N + 1):
        for k in range(K, n + 1):
            for r in range(n - k + 1):
                s = n - k - r
                if any(2**j - 1 < k + j for j in (r, s)):
                    continue
                assert min(r, s) >= 4
                if min(r, s) == 4:
                    # Orient the rank-four side first. At most 15 nonzero
                    # labels there force at least b-3 independent short
                    # checks on the other side. Extend these to a basis.
                    # Only three rows can contribute outside their support.
                    b = max(r, s)
                    assert 4 <= b <= 6 and n - 15 >= b - 3
                    assert 2 * (b - 3) + (2**3 - 1) < k + b
                    continue
                surviving.append((n, k, r, s))
    assert surviving == [(N, K, M, M)]

    # Invertible row operations preserve the number of nonzero labels.
    # In a basis beginning with j independent checks of weight <= 2, at
    # most 2j sites meet them. Outside, only M-j bits can be nonzero.
    def label_cap(j):
        return 2 * j + 2 ** (M - j) - 1

    assert label_cap(2) == 11 < K + M
    assert label_cap(1) == 17 < N
    # One short check therefore forces a short check on the opposite
    # side as well. Either side with <= 16 labels would force two on the
    # opposite side, an impossibility. Both must attain 17. The short
    # support then has size two, and all 15 distinct nonzero four-bit
    # labels occur outside it. Any generator independent of the short
    # check evaluates a nonzero functional on those labels.
    outside = range(1, 2 ** (M - 1))
    assert label_cap(1) - 2 == len(outside) == 15
    for mask in outside:
        assert sum((v & mask).bit_count() % 2 for v in outside) == 8 > MAX_ROW

    # At cap seven both sides therefore have 18 distinct nonzero columns.
    lightest = sorted(v.bit_count() for v in range(1, 2**M))[:N]
    assert Counter(lightest) == {1: 5, 2: 10, 3: 3}
    assert M * (MAX_ROW - 1) < sum(lightest) == 34 <= M * MAX_ROW


def rows(columns):
    return [sum(1 << i for i, v in enumerate(columns) if v >> j & 1) for j in range(M)]


def spectrum(checks):
    span = {0}
    for check in checks:
        span |= {word ^ check for word in span}
    assert len(span) == 2**M
    return Counter(word.bit_count() for word in span if word)


def triples(columns):
    return {
        (i, j, k)
        for i, j, k in combinations(range(N), 3)
        if columns[i] ^ columns[j] ^ columns[k] == 0
    }


def legal_sets():
    """Enumerate every unordered set of labels with all five row weights <= 7."""
    labels = sorted(range(1, 2**M), key=int.bit_count)
    prefix = [0]
    for v in labels:
        prefix.append(prefix[-1] + v.bit_count())

    def generate(chosen, start, budget):
        need = N - len(chosen)
        if not need:
            if max(row.bit_count() for row in rows(chosen)) <= MAX_ROW:
                yield tuple(sorted(chosen))
            return
        for i in range(start, len(labels) - need + 1):
            # The lightest possible completion from i already exceeds
            # the remaining budget. Every later start costs at least as much.
            if prefix[i + need] - prefix[i] > budget:
                break
            yield from generate(chosen + (labels[i],), i + 1, budget - labels[i].bit_count())

    counts = {}
    for columns in generate((), 0, M * MAX_ROW):
        # A mixed stabilizer has the union of its two component supports.
        # This lower bound therefore excludes all stabilizers of weights 1-4.
        assert min(spectrum(rows(columns))) > 4
        counts[columns] = len(triples(columns))
    assert len(counts) == 115
    assert Counter(counts.values()) == {28: 10, 29: 60, 30: 45}
    best = {columns for columns, count in counts.items() if count == min(counts.values())}
    orbit = set()
    for perm in permutations(range(M)):
        image = [sum(((v >> j) & 1) << perm[j] for j in range(M)) for v in LABELS]
        orbit.add(tuple(sorted(image)))
    assert best == orbit and len(best) == 10
    for columns in best:
        checks = rows(columns)
        assert all(row.bit_count() == MAX_ROW for row in checks)
        assert spectrum(checks) == PURE
    # Each nonzero component of an undetected error uses >= 3 sites.
    # The two pure triple families contribute separately. Each shared
    # triple contributes another operator, with Y on all three sites.
    assert 2 * min(counts.values()) == 56
    print(
        "115 legal sets, one orbit of 10 minimizers, maximum check weight >= 7, L3 >= 56 at cap 7."
    )
    return best


def analyze(name, best):
    data = json.loads((ROOT / "data" / f"{name}.json").read_bytes())
    x, z = data["x"], data["z"]
    for columns in (x, z):
        assert all(type(v) is int for v in columns)
        assert tuple(sorted(columns)) in best
        assert spectrum(rows(columns)) == PURE
    assert all((u & v).bit_count() % 2 == 0 for u in rows(x) for v in rows(z))
    assert N - 2 * M == K and triples(x).isdisjoint(triples(z))

    # Pack H_X v in the low bits and H_Z u in the high bits for X^u Z^v.
    # Enumerate distinct supports, with all three Pauli choices at each site.
    sites = [(b << M, a | (b << M), a) for a, b in zip(x, z)]
    hist = {}
    for w in range(1, 5):
        counts = Counter(
            reduce(xor, word) for support in combinations(sites, w) for word in product(*support)
        )
        assert sum(counts.values()) == comb(N, w) * 3**w
        hist[w] = counts
    # There are no nonidentity stabilizers through weight four.
    assert [hist[w][0] for w in range(1, 4)] == [0, 0, 56]
    l3, l4 = hist[3][0], hist[4][0]

    # Two distinct doubles in the same syndrome multiply to a logical
    # triple or quadruple. Each triple gives three choices of overlap
    # and two ways to split its letter. Each quadruple has three pairings.
    collisions = sum(comb(c, 2) for c in hist[2].values())
    assert collisions == 6 * l3 + 3 * l4
    # Reserve the identity and every single. No two distinct errors of
    # weight <= 2 differ by a stabilizer, so each new syndrome corrects
    # exactly one double under a minimum-weight recovery.
    assert len(hist[1]) == 3 * N
    recovered = len(set(hist[2]) - set(hist[1]) - {0})
    assert l4 >= 278 and recovered <= 688
    expected = dict(
        zip(
            ("initial", "selected", "alternative", "recovery-max", "compact-max", "fewest-bridges"),
            [(292, 664), (288, 670), (278, 684), (280, 688), (292, 672), (300, 662)],
        )
    )
    assert (l4, recovered) == expected[name]
    print(f"{name}  L3={l3}  L4={l4}  correctable doubles={recovered}/{9 * comb(N, 2)}")


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    css_bounds()
    best = legal_sets()
    for name in (
        "initial",
        "selected",
        "alternative",
        "recovery-max",
        "compact-max",
        "fewest-bridges",
    ):
        analyze(name, best)


if __name__ == "__main__":
    main()
