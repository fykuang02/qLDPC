"""Generate outer matchings while preserving all long-edge exclusions."""

import numpy as np
from shapes import DATA, dist, shape
from pair import labels
from numba import njit


def slots(h):
    G = DATA[h][1][0]
    return [
        i for i in sorted(set(G) - {24}) + [i for i in range(24) if i not in G] for _ in range(2)
    ] + [24]


@njit
def sample(x, order, n, far, seed, size):
    np.random.seed(seed)
    out = np.empty((size, 49), np.int32)
    for k in range(size):
        for _ in range(160):
            a = np.random.randint(n + 1)
            b = np.random.randint(49)
            if a == n:
                a = 48
            order[a], order[b] = order[b], order[a]
            for i, j in far:
                if x[order[i]] & x[order[j]]:
                    order[a], order[b] = order[b], order[a]
                    break
        out[k] = order
    return out


def cards(h, seed, size):
    x = labels(kind=seed % 2)
    G = DATA[h][1][seed % 2]
    P = shape(h)
    s = slots(h)
    n = 2 * (len(G) - 1)
    p = [x.index(v) for i in sorted(G) for v in G[i]]
    p = p[:n] + [i for i in range(49) if i not in p] + p[n:]
    edges = [(i, j) for i in range(49) for j in range(i) if dist(P[s[i]], P[s[j]]) > 16]
    assert all(not (x[p[i]] & x[p[j]]) for i, j in edges)
    return sample(
        np.array(x, np.int32), np.array(p, np.int32), n, np.array(edges, np.int32), seed, size
    )
