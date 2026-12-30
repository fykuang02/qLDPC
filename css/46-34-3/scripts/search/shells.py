"""Generate outer matchings while preserving all long-edge exclusions."""

import numpy as np
from shapes import DATA, dist, shape
from pair import labels
from numba import njit


def slots(h):
    G = DATA[h][1]
    return [i for i in sorted(G) + [i for i in range(23) if i not in G] for _ in range(2)]


@njit
def sample(x, order, n, far, seed, size):
    np.random.seed(seed)
    out = np.empty((size, 46), np.int32)
    for k in range(size):
        for _ in range(160):
            a = np.random.randint(n)
            b = np.random.randint(46)
            order[a], order[b] = order[b], order[a]
            for i, j in far:
                if x[order[i]] & x[order[j]]:
                    order[a], order[b] = order[b], order[a]
                    break
        out[k] = order
    return out


def cards(h, seed, size):
    x = labels(0)
    G = DATA[h][1]
    P = shape(h)
    s = slots(h)
    n = 2 * len(G)
    p = [x.index(v) for i in sorted(G) for v in G[i]]
    p.extend(i for i in range(46) if i not in p)
    edges = [(i, j) for i in range(46) for j in range(i) if dist(P[s[i]], P[s[j]]) > 13]
    assert all(not (x[p[i]] & x[p[j]]) for i, j in edges)
    return sample(
        np.array(x, np.int32), np.array(p, np.int32), n, np.array(edges, np.int32), seed, size
    )
