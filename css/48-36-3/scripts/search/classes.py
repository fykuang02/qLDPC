"""Classify the 15 omissions after complementing their six bits."""

from itertools import combinations
from collections import Counter


def generate():
    D = {k: [v for v in range(64) if v.bit_count() == k] for k in range(7)}
    for empty in [1, 0]:
        for n in range(7, -1, -1):
            m = 15 - empty - n
            spare = 24 - (2 * m + n)
            if spare < 0:
                continue
            for singles in combinations(D[1], n):
                fixed = ([0] if empty else []) + list(singles)
                for f in range(spare // 2 + 1):
                    for t in range(spare - 2 * f + 1):
                        for big in combinations(D[4], f):
                            for middle in combinations(D[3], t):
                                h = fixed + list(middle) + list(big)
                                cap = [4 - sum(v >> i & 1 for v in h) for i in range(6)]
                                if min(cap) < 0:
                                    continue
                                # Track unused degree as six base-32 digits.
                                lim = sum((16 + c) << (5 * i) for i, c in enumerate(cap))
                                top = sum(16 << (5 * i) for i in range(6))
                                val = {
                                    v: sum(((v >> i) & 1) << (5 * i) for i in range(6))
                                    for v in D[2]
                                }
                                for pairs in combinations(D[2], m - f - t):
                                    if (lim - sum(map(val.get, pairs))) & top != top:
                                        continue
                                    yield h + list(pairs)


def counts(S):
    c = Counter(a ^ b for a, b in combinations(S, 2))
    return sum(c[a] for a in S) // 3, sum(v * (v - 1) // 2 for v in c.values()) // 3


def enumerate_sets():
    index = Counter()
    ex = []
    for V in generate():
        U = {63 ^ v for v in V}
        a, b = counts(U)
        n, q = 291 - a, 3160 + a + b
        S = set(range(1, 64)) - U
        assert len(S) == 48 and all(sum(v >> i & 1 for v in S) <= 21 for i in range(6))
        index[n, q] += 1
        if n <= 283:
            assert counts(S) == (n, q)
            ex.append(sorted(S))
    return index, ex
