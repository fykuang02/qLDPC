"""Enumerate all 12 omitted-label complements under six row caps of 23."""

from itertools import combinations, permutations
from collections import Counter


def counts(S):
    c = Counter(a ^ b for a, b in combinations(S, 2))
    return sum(c[a] for a in S) // 3, sum(v * (v - 1) // 2 for v in c.values()) // 3


def generate():
    units = [1 << i for i in range(6)]
    by = {j: [v for v in range(63) if v.bit_count() == j] for j in (2, 3, 4)}
    for zero in [0, 1]:
        for s in range(4, 7):
            for t in range(3):
                for q in range(2):
                    e = 12 - zero - s - t - q
                    if s + 2 * e + 3 * t + 4 * q > 18:
                        continue
                    for u in combinations(units, s):
                        for edges in combinations(by[2], e):
                            A = u + edges
                            r = [3 - sum(1 for v in A if v & b) for b in units]
                            if min(r) < 0:
                                continue
                            for T in combinations(by[3], t):
                                for Q in combinations(by[4], q):
                                    if any(
                                        sum(1 for v in T + Q if v & b) > r[i]
                                        for i, b in enumerate(units)
                                    ):
                                        continue
                                    yield tuple(sorted((0,) * zero + A + T + Q))


def orbit(V):
    return {
        tuple(sorted(sum(1 << p[i] for i in range(6) if v >> i & 1) for v in V))
        for p in permutations(range(6))
    }


def enumerate_sets():
    hist = Counter()
    top = []
    best = 9999
    for V in generate():
        t = 345 - sum(a ^ b ^ c == 63 for a, b, c in combinations(V, 3))
        hist[t] += 1
        if t < best:
            best = t
            top = []
        if t == best:
            top.append(V)
    print("sets", sum(hist.values()), hist)
    todo = set(top)
    allsets = []
    while todo:
        a = min(todo)
        B = orbit(a)
        assert B <= todo
        todo -= B
        S = set(range(1, 64)) - {63 ^ v for v in a}
        t, q = counts(S)
        assert t == best and len(S) == 51
        print(
            len(B),
            a,
            t,
            q,
            sorted(Counter(sum((v & i).bit_count() % 2 for v in S) for i in range(1, 64)).items()),
        )
        sym = [v for v in B if all((u >> 3 | (u & 7) << 3) in v for u in v)]
        print(
            "flip",
            len(sym),
            [(v, sum(((u >> 3 | (u & 7) << 3) == u) for u in v)) for v in sorted(sym)[:4]],
        )
        allsets.append(B)
    return hist, allsets
