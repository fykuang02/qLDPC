"""Improve double recovery by paired exchanges on shared zero-sum quadruples."""

from itertools import combinations
import numpy as np
from numba import njit
from pair import stats, disjoint


def outer(o):
    if "placed" not in o:
        return np.empty((0, 2), np.int32)
    from layout import shape, dist

    P = shape(o["shape"])
    G = {int(i): v for i, v in o["placed"].items()}
    edges = [
        (a, b) for j, k in combinations(G, 2) if dist(P[j], P[k]) > 19 for a in G[j] for b in G[k]
    ]
    assert all(not (o[s][i] & o[s][j]) for s in ("x", "z") for i, j in edges)
    return np.asarray(edges, np.int32)


@njit
def neighbors(x, z, tri, far):
    # Group qubit pairs by their two label differences.
    head = np.full(4096, -1, np.int32)
    links = np.empty(2809, np.int32)
    out = []
    for i in range(53):
        for j in range(i + 1, 53):
            t = (x[i] ^ x[j]) | ((z[i] ^ z[j]) << 6)
            r = head[t]
            links[53 * i + j] = r
            head[t] = 53 * i + j
            while r >= 0:
                a, b = r // 53, r % 53
                r = links[r]
                z[a], z[b] = z[b], z[a]
                z[i], z[j] = z[j], z[i]
                keep = True
                for e, f in far:
                    if z[e] & z[f]:
                        keep = False
                        break
                if keep and disjoint(z, tri):
                    l3, l4, b2 = stats(x, z, tri)
                    out.append((l3, l4, b2, a, b, i, j, z.copy()))
                z[a], z[b] = z[b], z[a]
                z[i], z[j] = z[j], z[i]
    return out


def order(r):
    return r[0], -r[2], r[1]
