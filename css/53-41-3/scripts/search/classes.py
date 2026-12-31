"""All optimal columns from partitions of six bits into pairs."""

from collections import Counter
from itertools import combinations


def counts(S):
    c = Counter(a ^ b for a, b in combinations(S, 2))
    return sum(c[a] for a in S) // 3, sum(v * (v - 1) // 2 for v in c.values()) // 3


def pairings(S):
    if not S:
        yield ()
        return
    a = min(S)
    for b in sorted(S - {a}):
        for rest in pairings(S - {a, b}):
            yield (a | b,) + rest


def enumerate_sets():
    units = {1, 2, 4, 8, 16, 32}
    sets = {tuple(sorted(units | {0} | set(p))) for p in pairings(units)}
    assert len(sets) == 15
    hist = Counter()
    for V in sorted(sets):
        S = set(range(1, 64)) - {v ^ 63 for v in V}
        assert len(S) == 53 and {sum((v >> j) & 1 for v in S) for j in range(6)} == {24}
        t, q = counts(S)
        assert t == 386 - sum(a ^ b ^ c == 63 for a, b, c in combinations(V, 3)) == 385
        hist[t] += 1
    print(
        "class",
        len(sets),
        t,
        q,
        sorted(Counter(sum((v & i).bit_count() % 2 for v in S) for i in range(1, 64)).items()),
        flush=True,
    )
    return hist, [sets]
