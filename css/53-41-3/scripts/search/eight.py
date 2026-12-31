"""Four simultaneous transpositions with cancelling parity changes."""

import numpy as np
from numba import njit
from pair import stats, disjoint


@njit
def shifts(x, z, tri, far, limit=770):
    out = []
    for direction in range(2):
        # Pair by identical differences on one side. Look up quartets whose
        # differences on the other side sum to zero.
        h = x if direction == 0 else z
        v = z if direction == 0 else x
        group = np.empty((64, 26), np.int32)
        n = np.zeros(64, np.int32)
        lo = np.empty(1378, np.int32)
        hi = np.empty(1378, np.int32)
        d = np.empty(1378, np.int32)
        head = np.full((64, 64), -1, np.int32)
        nxt = np.empty(1378, np.int32)
        k = 0
        for i in range(53):
            for j in range(i + 1, 53):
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
                    for t in range(s + 1, n[a]):
                        l = group[a, t]
                        k = head[a, d[i] ^ d[j] ^ d[l]]
                        while k > l:
                            u, w, p, q, m, r1, e1, e2 = (
                                lo[i],
                                hi[i],
                                lo[j],
                                hi[j],
                                lo[l],
                                hi[l],
                                lo[k],
                                hi[k],
                            )
                            z[u], z[w] = z[w], z[u]
                            z[p], z[q] = z[q], z[p]
                            z[m], z[r1] = z[r1], z[m]
                            z[e1], z[e2] = z[e2], z[e1]
                            valid = True
                            for e, f in far:
                                if z[e] & z[f]:
                                    valid = False
                                    break
                            if valid and disjoint(z, tri):
                                l3, l4, b2 = stats(x, z, tri)
                                if l3 <= limit:
                                    out.append((l3, l4, b2, u, w, p, q, m, r1, e1, e2, z.copy()))
                            z[u], z[w] = z[w], z[u]
                            z[p], z[q] = z[q], z[p]
                            z[m], z[r1] = z[r1], z[m]
                            z[e1], z[e2] = z[e2], z[e1]
                            k = nxt[k]
    return out
