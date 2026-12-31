"""Enumerate degree-two graphs representing tight column sets."""

from itertools import combinations
from collections import Counter


def counts(S):
    c = Counter(a ^ b for a, b in combinations(S, 2))
    return sum(c[a] for a in S) // 3, sum(v * (v - 1) // 2 for v in c.values()) // 3


def enumerate_sets():
    base = [v for v in range(1, 64) if v.bit_count() <= 3]
    E = [v for v in range(1, 64) if v.bit_count() == 2]
    hist = Counter()
    ex = []
    allS = []
    for F in combinations(E, 6):
        if any(sum(v >> i & 1 for v in F) != 2 for i in range(6)):
            continue
        S = sorted(base + [v ^ 63 for v in E if v not in F])
        assert len(S) == 50 and all(sum(v >> i & 1 for v in S) == 22 for i in range(6))
        t, q = counts(S)
        h = Counter(sum((v & a).bit_count() % 2 for v in S) for a in range(1, 64))
        hist[t, q, tuple(sorted(h.items()))] += 1
        if t == 324:
            ex.append(S)
        allS.append(S)
    return hist, ex
