"""Generate outer matchings while preserving all long-edge exclusions."""

import numpy as np
from shapes import DATA, shape
from lens import dist
from pair import labels
from numba import njit


def slots(h):
    G = sorted(map(int, DATA[h][1][0]))
    single = DATA[h][3]
    assert single in G
    return [
        i for i in sorted(G) + [i for i in range(29) if i not in G] if i != single for _ in range(2)
    ] + [single]


@njit
def sample(x, order, n, far, seed, size):
    np.random.seed(seed)
    out = np.empty((size, 57), np.int32)
    for k in range(size):
        for _ in range(160):
            a = np.random.randint(n + 1)
            a = 56 if a == n else a
            b = np.random.randint(57)
            order[a], order[b] = order[b], order[a]
            for i, j in far:
                if x[order[i]] & x[order[j]]:
                    order[a], order[b] = order[b], order[a]
                    break
        out[k] = order
    return out


def cards(h, seed, size):
    x = labels(kind=seed % 3)
    G = {int(i): v for i, v in DATA[h][1][seed % 3].items()}
    P = shape(h)
    s = slots(h)
    n = 2 * len(G) - 2
    single = DATA[h][3]
    p = [x.index(v) for i in sorted(G) if i != single for v in G[i]] + [x.index(G[single][0])]
    p = p[:n] + [i for i in range(57) if i not in p] + p[n:]
    edges = [(i, j) for i in range(57) for j in range(i) if dist(P[s[i]], P[s[j]]) > 21]
    assert all(not (x[p[i]] & x[p[j]]) for i, j in edges)
    return sample(
        np.array(x, np.int32), np.array(p, np.int32), n, np.array(edges, np.int32), seed, size
    )
