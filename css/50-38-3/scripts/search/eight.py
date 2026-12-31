"""Four simultaneous transpositions with cancelling parity changes."""

import numpy as np
from itertools import combinations
from heapq import heappush, heappop
from numba import njit
from pair import stats
from exchange import outer, order


@njit
def shifts(x, z, tri, far, limit=650):
    out = []
    for direction in range(2):
        # Pair by identical differences on one side. Look up quartets whose
        # differences on the other side sum to zero.
        h = x if direction == 0 else z
        v = z if direction == 0 else x
        group = np.empty((64, 25), np.int32)
        n = np.zeros(64, np.int32)
        lo = np.empty(1225, np.int32)
        hi = np.empty(1225, np.int32)
        d = np.empty(1225, np.int32)
        head = np.full((64, 64), -1, np.int32)
        nxt = np.empty(1225, np.int32)
        k = 0
        for i in range(50):
            for j in range(i + 1, 50):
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
                            if valid:
                                l3, l4, b2 = stats(x, z, tri)
                                if l3 <= limit:
                                    out.append((l3, l4, b2, u, w, p, q, m, r1, e1, e2, z.copy()))
                            z[u], z[w] = z[w], z[u]
                            z[p], z[q] = z[q], z[p]
                            z[m], z[r1] = z[r1], z[m]
                            z[e1], z[e2] = z[e2], z[e1]
                            k = nxt[k]
    return out


def explore(o, budget=100):
    far = outer(o)
    x = np.array(o["x"], np.int32)
    tri = np.array(
        [(i, j, k) for i, j, k in combinations(range(50), 3) if x[i] ^ x[j] ^ x[k] == 0], np.int32
    )
    score = (o["l3"], o["l4"], o["b2"])
    initial = tuple(o["z"])
    seen = {initial}
    pool = [(order(score), initial, ())]
    best = (order(score), initial, ())
    low = (score[1], -score[2], initial, ())
    good = 1
    steps = 0
    while pool and steps < budget:
        rank, z, path = heappop(pool)
        steps += 1
        for l3, l4, b2, a, b, i, j, c, d, g, h, nxt in shifts(x, np.array(z, np.int32), tri, far):
            if l3 > 650:
                continue
            key = tuple(nxt.tolist())
            if key in seen:
                continue
            seen.add(key)
            p = path + ((a, b, i, j, c, d, g, h),)
            item = (order((l3, l4, b2)), key, p)
            heappush(pool, item)
            best = min(best, item)
            if l3 == 648:
                good += 1
                low = min(low, (l4, -b2, key, p))

    def make(v):
        (l3, nb, l4), z, path = v
        return dict(
            o, l3=l3, l4=l4, b2=-nb, z=list(z), eight=[list(p) for p in path], eight_budget=budget
        )

    return make(best), make(((648, low[1], low[0]), low[2], low[3])), (steps, len(seen), good)


def run(pool, budget=100):
    recs = []
    counts = np.zeros(3, np.int64)
    for k, o in enumerate(pool):
        a, b, c = explore(o, budget)
        counts += c
        recs.extend([a, b])
        if k % 20 == 0:
            print(k, counts, max(t["b2"] for t in recs), min(t["l4"] for t in recs), flush=True)
    print("expanded, retained, minimal", counts.tolist(), flush=True)
    return sorted(
        recs,
        key=lambda o: (-o["b2"], o["l4"], len(o["eight"]), o["stream"], o["sample"], o["word"]),
    )


def seeds(rows):
    seen = set()
    out = []
    for o in rows:
        if tuple(o["z"]) in seen:
            continue
        out.append(o)
        seen.add(tuple(o["z"]))
        if len(out) == 10:
            break
    return out
