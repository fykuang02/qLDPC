"""Verify the check-weight and logical-triple bounds at [[17,7,3]].

Run python -B scripts/check_bounds.py from the study directory. This
standard-library check independently counts physical errors on five designs.
The separate classification of commuting pairs establishes the extrema
for logical quadruples and double recovery at equality.
"""

import json
from collections import Counter
from functools import reduce
from itertools import combinations, permutations, product
from math import comb
from operator import xor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N, K, M = 17, 7, 5
MAX_ROW = 7
LABELS = (1, 2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 18, 20, 22, 24, 26, 28)
PURE = {7: 5, 8: 9, 9: 10, 10: 5, 11: 1, 14: 1}
EXPECTED = {
    "initial": (242, 689),
    "selected": (228, 710),
    "alternative": (228, 713),
    "fewest-bridges": (248, 686),
    "robust": (236, 699),
}


def label_cap(rank, short):
    """Upper bound on distinct nonzero labels given independent short words.

    Begin a basis with the specified words of weight at most two. At most
    twice their number of sites meet them. Only the remaining basis rows
    can contribute elsewhere. Invertible row changes preserve label counts.
    """
    assert 0 <= short <= rank
    return 2 * short + 2 ** (rank - short) - 1


def css_bounds():
    """Allow degeneracy, n <= 17, k >= 7, d >= 3 and check weights <= 7.

    Mark one representative of each of the t distinct nonzero columns on
    a side. A zero gives a unit kernel word and each repeat gives a weight-two
    word by pairing it with the representative. The n-t unmarked sites prove
    independence. Distance forces these short words into the opposite row
    space, hence t >= k + rank on each side.
    """
    # Every nonzero functional is one on eight nonzero four-bit labels.
    four = range(1, 16)
    for mask in four:
        assert sum((mask & v).bit_count() % 2 for v in four) == 8 > MAX_ROW

    surviving = []
    for n in range(K, N + 1):
        for k in range(K, n + 1):
            for r in range(n - k + 1):
                s = n - k - r
                if any(2**j - 1 < k + j for j in (r, s)):
                    continue
                assert min(r, s) >= 4
                if min(r, s) == 4:
                    # Orient X as the rank-four side. If t_X=15 then all
                    # nonzero generators weigh at least eight. For t_X<=14
                    # we have at least b-3 independent short Z words.
                    b = max(r, s)
                    assert 4 <= b <= 6 and n - 14 >= b - 3
                    upper = label_cap(b, b - 3)
                    assert upper == 2 * b + 1 <= k + b
                    if upper == k + b:
                        # Equality would force t_Z=13, hence four short X
                        # words. These would leave too few X labels.
                        assert (n, k, b, upper) == (17, 7, 6, 13)
                        assert label_cap(4, n - upper) == 8 < k + 4
                    continue
                surviving.append((n, k, r, s))
    assert surviving == [(N, K, M, M)]

    # Either side with <=15 distinct nonzero labels would force two
    # independent short words on the opposite side.
    assert label_cap(M, 2) == 11 < K + M
    lower = N - 1
    assert lower == 16
    # A zero or repeat would give a short word h on the opposite side.
    # In a basis beginning with h, outside its support at least 14 distinct
    # nonzero four-bit labels occur. Each original generator independent
    # of h therefore has weight >=7 there, exhausting the check budget.
    # All such rows vanish on the support. Rows dependent on h are zero
    # or h itself, so the support contributes at most one distinct label.
    for support in (1, 2):
        outside = lower - support
        assert 14 <= outside <= 15
        assert 8 - (len(four) - outside) >= MAX_ROW
        # The outside must now contain all 15 labels, forcing weight >=8.
        assert lower - 1 == len(four)

    # Both sides must have 17 distinct nonzero columns. The lightest
    # possible set already exceeds the budget of five weight-six rows.
    lightest = sorted(v.bit_count() for v in range(1, 2**M))[:N]
    assert Counter(lightest) == {1: 5, 2: 10, 3: 2}
    assert M * (MAX_ROW - 1) < sum(lightest) == 31 <= M * MAX_ROW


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
    """Enumerate all unordered label sets with every row of weight <= 7."""
    labels = sorted(range(1, 2**M), key=int.bit_count)
    prefix = [0]
    for v in labels:
        prefix.append(prefix[-1] + v.bit_count())

    def generate(chosen, start, budget, counts):
        need = N - len(chosen)
        if not need:
            yield tuple(sorted(chosen))
            return
        for i in range(start, len(labels) - need + 1):
            # Even the lightest completion from this index costs too
            # much. Every later start costs at least as much.
            if prefix[i + need] - prefix[i] > budget:
                break
            v = labels[i]
            updated = tuple(c + ((v >> j) & 1) for j, c in enumerate(counts))
            if max(updated) <= MAX_ROW:
                yield from generate(chosen + (v,), i + 1, budget - v.bit_count(), updated)

    counts = {}
    for columns in generate((), 0, M * MAX_ROW, (0,) * M):
        # A mixed stabilizer has the union of its two component supports.
        # At this stage we only need to exclude stabilizers through weight 3.
        assert min(spectrum(rows(columns))) >= 4
        counts[columns] = len(triples(columns))
    assert len(counts) == 15335
    assert Counter(counts.values()) == {
        18: 10,
        20: 120,
        21: 600,
        22: 2135,
        23: 5280,
        24: 4710,
        25: 1960,
        26: 435,
        27: 60,
        28: 25,
    }
    minimum = min(counts.values())
    best = {columns for columns, count in counts.items() if count == minimum}
    orbit = set()
    for perm in permutations(range(M)):
        image = [sum(((v >> j) & 1) << perm[j] for j in range(M)) for v in LABELS]
        orbit.add(tuple(sorted(image)))
    assert best == orbit and len(best) == 10
    for columns in best:
        checks = rows(columns)
        assert all(row.bit_count() == MAX_ROW for row in checks)
        assert spectrum(checks) == PURE
    # Each nonzero component of an undetected error uses >=3 sites.
    # Each shared triple adds YYY to the two pure families.
    assert 2 * minimum == 36
    print("15335 legal sets, one orbit of 10 minimizers, minimum check cap 7, L3 >= 36 at cap 7.")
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
    sites = [(b << M, a | (b << M), a) for a, b in zip(x, z)]
    hist = {}
    for w in range(1, 5):
        counts = Counter(
            reduce(xor, word) for support in combinations(sites, w) for word in product(*support)
        )
        assert sum(counts.values()) == comb(N, w) * 3**w
        hist[w] = counts
    # These minimizing sets have no nonidentity stabilizers below weight seven.
    assert [hist[w][0] for w in range(1, 4)] == [0, 0, 36]
    l3, l4 = hist[3][0], hist[4][0]
    # Two distinct doubles with a common syndrome multiply to a logical
    # triple or quadruple. Each triple has three choices of shared site
    # and two ways to split its letter. Each quadruple has three pairings.
    assert sum(comb(c, 2) for c in hist[2].values()) == 6 * l3 + 3 * l4
    # Reserve identity and singles. Each new syndrome corrects one double,
    # since no two errors of weight <=2 differ by a nontrivial stabilizer.
    assert len(hist[1]) == 3 * N
    recovered = len(set(hist[2]) - set(hist[1]) - {0})
    assert l4 >= 228 and recovered <= 713
    assert (l4, recovered) == EXPECTED[name]
    print(f"{name}  L3={l3}  L4={l4}  correctable doubles={recovered}/{9 * comb(N, 2)}")


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    css_bounds()
    best = legal_sets()
    for name in EXPECTED:
        analyze(name, best)


if __name__ == "__main__":
    main()
