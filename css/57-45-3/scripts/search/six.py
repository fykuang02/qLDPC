"""Three simultaneous transpositions with cancelling parity changes."""

import numpy as np
from numba import njit
from pair import stats, disjoint


@njit
def shifts(x, z, tri, far, limit=960):
    out = []
    for direction in range(2):
        # Pair by identical differences on one side. Look up triples whose
        # differences on the other side sum to zero.
        h = x if direction == 0 else z
        v = z if direction == 0 else x
        group = np.empty((64, 28), np.int32)
        n = np.zeros(64, np.int32)
        lo = np.empty(1596, np.int32)
        hi = np.empty(1596, np.int32)
        d = np.empty(1596, np.int32)
        head = np.full((64, 64), -1, np.int32)
        nxt = np.empty(1596, np.int32)
        k = 0
        for i in range(57):
            for j in range(i + 1, 57):
                a = h[i] ^ h[j]
                b = v[i] ^ v[j]
                group[a, n[a]] = k
                n[a] += 1
                lo[k] = i
                hi[k] = j
                d[k] = b
                nxt[k] = head[a, b]
                head[a, b] = k
                k += 1
        for a in range(1, 64):
            for r in range(n[a]):
                i = group[a, r]
                for s in range(r + 1, n[a]):
                    j = group[a, s]
                    k = head[a, d[i] ^ d[j]]
                    while k > j:
                        u, w, p, q, m, l = lo[i], hi[i], lo[j], hi[j], lo[k], hi[k]
                        z[u], z[w] = z[w], z[u]
                        z[p], z[q] = z[q], z[p]
                        z[m], z[l] = z[l], z[m]
                        valid = True
                        for e, f in far:
                            if z[e] & z[f]:
                                valid = False
                                break
                        if valid and disjoint(z, tri):
                            l3, l4, b2 = stats(x, z, tri)
                            if l3 <= limit:
                                out.append((l3, l4, b2, u, w, p, q, m, l, z.copy()))
                        z[u], z[w] = z[w], z[u]
                        z[p], z[q] = z[q], z[p]
                        z[m], z[l] = z[l], z[m]
                        k = nxt[k]
    return out
