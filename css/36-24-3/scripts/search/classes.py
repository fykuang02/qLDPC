"""Enumerate admissible six-row label sets at n=36 and check cap 14."""

from itertools import combinations, permutations
from collections import Counter, defaultdict
from functools import lru_cache
import numpy as np

LOW = {i for i in range(1, 64) if i.bit_count() <= 2}
TRIPLES = [i for i in range(1, 64) if i.bit_count() == 3]
OTHER = sorted(set(range(1, 64)) - set(TRIPLES))


def transforms():
    for p in permutations(range(6)):
        yield [sum(((v >> i) & 1) << p[i] for i in range(6)) for v in range(64)]


def row_bits(s):
    return np.asarray([[(v >> i) & 1 for i in range(6)] for v in s], dtype=np.int16)


def deviations():
    seen = set()
    perms = list(transforms())
    for size in range(4):
        for change in combinations(OTHER, size):
            delta = sum(abs(v.bit_count() - 3) for v in change)
            if delta > 3 or change in seen:
                continue
            orbit = {tuple(sorted(p[v] for v in change)) for p in perms}
            seen.update(orbit)
            yield change, delta, len(orbit)


@lru_cache(maxsize=1)
def choices(t):
    I = np.asarray(list(combinations(range(20), t)), dtype=np.int16)
    M = np.zeros((len(I), 20), np.int8)
    M[np.arange(len(I))[:, None], I] = 1
    return M, M @ row_bits(TRIPLES)


def cases():
    for diff, cost, size in sorted(deviations(), key=lambda t: len(LOW ^ set(t[0]))):
        base = LOW ^ set(diff)
        t = 36 - len(base)
        M, W = choices(t)
        w0 = row_bits(sorted(base)).sum(axis=0)
        X = M[np.all(W + w0 <= 14, axis=1)]
        if not len(X):
            continue
        c = sum((a ^ b) in base for a, b in combinations(base, 2)) // 3
        L = np.array([sum((a ^ b) == v for a, b in combinations(base, 2)) for v in TRIPLES])
        Q = np.array([[int(a < b and (a ^ b) in base) for b in TRIPLES] for a in TRIPLES], np.int16)
        N = c + X @ L + ((X @ Q) * X).sum(axis=1)
        yield diff, cost, size, N, X


def enumerate_sets():
    hist = defaultdict(Counter)
    minima = {}
    winners = []
    for diff, cost, size, N, X in cases():
        v = int(N.min())
        subset = [
            sorted((LOW ^ set(diff)) | {a for a, b in zip(TRIPLES, row) if b})
            for row in X[N == v][:1]
        ]
        if v < minima.get(cost, 999):
            minima[cost] = v
            winners = [w for w in winners if w[1] != cost]
        if v == minima[cost]:
            winners.append([diff, cost, v, subset[0]])
        for val, freq in zip(*np.unique(N, return_counts=True)):
            hist[cost][int(val)] += int(freq) * size
    print("deviations", len(list(deviations())))
    print(
        "total incidences, minimum triples, multiplicity, total",
        [(81 + k, min(h), h[min(h)], sum(h.values())) for k, h in sorted(hist.items())],
    )
    return hist, winners
