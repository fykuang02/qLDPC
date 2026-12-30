"""Improve double recovery by paired exchanges on shared zero-sum quadruples."""

from heapq import heappop, heappush
from itertools import combinations
import numpy as np
from numba import njit
from shapes import dist, shape
from pair import stats


def outer(o):
    pts = shape(o["shape"])
    G = {int(i): p for i, p in o["placed"].items()}
    edges = [
        (u, v)
        for i, j in combinations(G, 2)
        if dist(pts[i], pts[j]) > 13
        for u in G[i]
        for v in G[j]
    ]
    assert all(not (o[s][i] & o[s][j]) for s in ("x", "z") for i, j in edges)
    return np.array(edges, np.int32)


@njit
def neighbors(x, z, tri, far):
    # Group qubit pairs by their two label differences.
    head = np.full(4096, -1, np.int32)
    links = np.empty(2116, np.int32)
    out = []
    for i in range(46):
        for j in range(i + 1, 46):
            t = (x[i] ^ x[j]) | ((z[i] ^ z[j]) << 6)
            r = head[t]
            links[46 * i + j] = r
            head[t] = 46 * i + j
            while r >= 0:
                a, b = r // 46, r % 46
                r = links[r]
                z[a], z[b] = z[b], z[a]
                z[i], z[j] = z[j], z[i]
                keep = True
                for e, f in far:
                    if z[e] & z[f]:
                        keep = False
                        break
                if keep:
                    l3, l4, b2 = stats(x, z, tri)
                    out.append((l3, l4, b2, a, b, i, j, z.copy()))
                z[a], z[b] = z[b], z[a]
                z[i], z[j] = z[j], z[i]
    return out


def order(r):
    l3, l4, b2 = r
    return (l3, -b2, l4)


def explore(o, budget=100):
    far = outer(o)
    x = np.array(o["x"], np.int32)
    tri = np.array(
        [(i, j, k) for i, j, k in combinations(range(46), 3) if x[i] ^ x[j] ^ x[k] == 0], np.int32
    )
    score = (o["l3"], o["l4"], o["b2"])
    initial = tuple(o["z"])
    seen = {initial}
    pool = [(order(score), initial, ())]
    best = (order(score), initial, ())
    low = (score[1], -score[2], initial, ()) if score[0] == 492 else (100000, 0, initial, ())
    good = int(score[0] == 492)
    steps = 0
    while pool and steps < budget:
        rank, z, path = heappop(pool)
        steps += 1
        for l3, l4, b2, a, b, i, j, nxt in neighbors(x, np.array(z, np.int32), tri, far):
            if l3 > max(494, rank[0]):
                continue
            key = tuple(nxt.tolist())
            if key in seen:
                continue
            seen.add(key)
            p = path + ((a, b, i, j),)
            item = (order((l3, l4, b2)), key, p)
            heappush(pool, item)
            best = min(best, item)
            if l3 == 492:
                good += 1
                low = min(low, (l4, -b2, key, p))

    def make(v):
        (l3, nb, l4), z, path = v
        return dict(
            o,
            l3=l3,
            l4=l4,
            b2=-nb,
            z=list(z),
            switches=[list(p) for p in path],
            search_budget=budget,
        )

    return make(best), make(((492, low[1], low[0]), low[2], low[3])), (steps, len(seen), good)


def run(pool, budget=100):
    recs = []
    counts = np.zeros(3, np.int64)
    for k, o in enumerate(pool):
        a, b, c = explore(o, budget)
        counts += c
        if a["l3"] == 492:
            recs.extend([a, b])
        if k % 40 == 0 and recs:
            print(k, counts, max(t["b2"] for t in recs), min(t["l4"] for t in recs), flush=True)
    print("expanded, retained, minimal", counts.tolist(), flush=True)
    return sorted(
        recs,
        key=lambda o: (-o["b2"], o["l4"], len(o["switches"]), o["stream"], o["sample"], o["word"]),
    )
