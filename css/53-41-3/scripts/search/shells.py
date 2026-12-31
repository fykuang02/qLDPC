"""Generate outer matchings while preserving all long-edge exclusions."""

import numpy as np
from shapes import DATA
from lens import dist
from pair import labels
from numba import njit


def slots(h):
    P, L, k, s = DATA[h]
    G = sorted(i for i in map(int, L[0]) if i != s)
    return [i for i in G + [j for j in range(27) if j != s and j not in G] for _ in range(2)] + [s]


@njit
def sample(x, order, n, far, seed, size):
    np.random.seed(seed)
    out = np.empty((size, 53), np.int32)
    for k in range(size):
        for _ in range(160):
            a = np.random.randint(n)
            b = np.random.randint(53)
            order[a], order[b] = order[b], order[a]
            for i, j in far:
                if x[order[i]] & x[order[j]]:
                    order[a], order[b] = order[b], order[a]
                    break
        out[k] = order
    return out


def cards(h, seed, size):
    x = labels(kind=seed % 3)
    P, L, k, one = DATA[h]
    G = {int(i): v for i, v in L[seed % 3].items()}
    s = slots(h)
    n = 2 * (len(G) - 1)
    p = [x.index(v) for i in sorted(G) if i != one for v in G[i]] + [x.index(G[one][0])]
    p = p[:n] + [i for i in range(53) if i not in p] + p[n:]
    edges = [(i, j) for i in range(53) for j in range(i) if dist(P[s[i]], P[s[j]]) > 19]
    assert all(not (x[p[i]] & x[p[j]]) for i, j in edges)
    return sample(
        np.array(x, np.int32), np.array(p, np.int32), n, np.array(edges, np.int32), seed, size
    )
