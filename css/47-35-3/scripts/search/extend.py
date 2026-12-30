"""Extend 23 double sites by one single site."""

from itertools import combinations, product
from lens import dist
from lattice import far


def orbit(P):
    for _ in range(6):
        yield tuple(sorted(P))
        yield tuple(sorted((j, i) for i, j in P))
        P = [(-j, i + j) for i, j in P]


def options(patterns):
    records = {}
    for k, pts in enumerate(patterns):
        P = list(map(tuple, pts))
        for s in product(range(-9, 10), repeat=2):
            if s in P or sum(dist(s, p) > 13 for p in P) > 13:
                continue
            origin = [(i - s[0], j - s[1]) for i, j in P]
            key = min(orbit(origin))
            if key in records:
                continue
            Q = P + [s]
            G = far(Q)
            if any(len(G[23] & G[i]) >= 8 for i in range(23)):
                continue
            if any(len(G[23] & G[i] & G[j]) >= 4 for i, j in combinations(range(23), 2)):
                continue
            m = sum(bool(v) for v in G)
            n = sum(map(len, G)) // 2
            edges = sum(dist(a, b) == 1 for a, b in combinations(Q, 2))
            records[key] = (n, m, len(G[-1]), -edges, k, s)
    return sorted(records.values())
