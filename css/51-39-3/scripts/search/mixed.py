"""Search connected components under two, three and four simultaneous pair exchanges."""

import numpy as np
from itertools import combinations
from heapq import heappop, heappush
from exchange import outer, neighbors
from six import shifts as three
from eight import shifts as four


def explore(obj, cap=682, budget=190, broad=32):
    x = np.array(obj["x"], np.int32)
    far = outer(obj)
    tri = np.array(
        [(i, j, k) for i, j, k in combinations(range(51), 3) if x[i] ^ x[j] ^ x[k] == 0], np.int32
    )
    origin = bytes(obj["z"])
    heap = [(obj["l3"], -obj["b2"], obj["l4"], origin)]
    parent = {origin: None}
    steps = 0
    score = {origin: heap[0][:3]}
    while heap and steps < budget:
        l, nb, q, state = heappop(heap)
        steps += 1
        z = np.frombuffer(state, np.uint8).astype(np.int32)
        limit = max(cap, l)
        moves = neighbors(x, z, tri, far) + three(x, z, tri, far, limit)
        if steps <= broad:
            moves += four(x, z, tri, far, limit)
        for item in moves:
            t, w, b = item[:3]
            if t > limit:
                continue
            key = bytes(item[-1].astype(np.uint8))
            if key in parent:
                continue
            parent[key] = state, item[3:-1]
            score[key] = (t, -b, w)
            heappush(heap, (t, -b, w, key))
    valid = [(nb, w, key) for key, (l, nb, w) in score.items() if l == 682]

    def result(row):
        nb, w, k = row
        path = []
        p = k
        while parent[p]:
            p, m = parent[p]
            path.append(list(m))
        return dict(
            obj, l3=682, l4=w, b2=-nb, z=list(k), mixed=path[::-1], settings=[cap, budget, broad]
        )

    if not valid:
        return [], steps
    low = min(valid, key=lambda v: (v[1], v[0], v[2]))
    return [result(d) for d in sorted(valid)[:5] + [low]], steps


def run(pool, cap=682, budget=190, broad=32):
    out = []
    size = 0
    for i, o in enumerate(pool):
        a, n = explore(o, cap, budget, broad)
        out += a
        size += n
        if i % 20 == 0 or i == len(pool) - 1:
            print("mixed", i, size, len(out), max((v["b2"] for v in out), default=0), flush=True)
    return sorted(
        out, key=lambda o: (-o["b2"], o["l4"], len(o["mixed"]), o["stream"], o["sample"], o["word"])
    )


def restart(starts, results, count):
    key = lambda v: (v["stream"], v["sample"], v["word"])
    init = {key(a): a for a in starts}
    ids = list(dict.fromkeys(key(r) for r in results))
    return [init[k] for k in ids[:count]]
