"""Enumerate every connected compact placement in the two-hole hexagon.

Run with Python 3.10+, NumPy and Numba. All loops are single threaded.
"""

from classify import classify_all, LABELS
from numba import njit
from itertools import permutations, combinations
from pathlib import Path
import json
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
x = list(LABELS)
grid = np.array([(i, j) for i in range(-3, 4) for j in range(-3, 4) if abs(i + j) <= 3])
a = grid[:, None, :] - grid[None, :, :]
D = (a * a).sum(axis=2) + a[:, :, 0] * a[:, :, 1]


def labels_to_checks(x, z):
    return {
        s: [[i for i, t in enumerate(vals) if t >> j & 1] for j in range(5)]
        for s, vals in [("X", x), ("Z", z)]
    }


def shape(hole, lim):
    t = [
        i
        for i, (a, b) in enumerate(grid)
        if max(abs(a), abs(b), abs(a + b)) <= 2 and (a, b) not in hole
    ]
    deg = lambda j: sum(D[i, j] > lim for i in t)
    f = []
    remaining = [j for j in t if deg(j)]
    while remaining:
        j = max(remaining, key=lambda k: (sum(D[k, i] > lim for i in f), deg(k)))
        remaining.remove(j)
        f.append(j)
    a = np.array(f + [j for j in t if j not in f])
    h = np.array(
        [
            [i for i, u in enumerate(f[:j]) if D[u, v] > lim]
            + [-1] * (12 - sum(D[v, u] > lim for u in f[:j]))
            for j, v in enumerate(f)
        ]
    )
    return a, h, np.array([deg(i) for i in f])


@njit
def embeddings(x, s, h, deg, cap, per):
    m = len(deg)
    opts = np.zeros(m, np.int64)
    choices = opts.copy()
    free = np.empty(m + 1, np.int64)
    dom = np.zeros(17, np.int64)
    rows = np.empty((cap, 1 + m), np.int32)
    ptr = 0
    u = np.zeros(m, np.int32)
    for idx in range(len(s)):
        z = s[idx, 2:]
        opts[:] = 0
        for i in range(17):
            mask = 0
            count = 0
            for j in range(17):
                if (x[i] & x[j]) == 0 and (z[i] & z[j]) == 0:
                    mask |= 1 << j
                    count += 1
            dom[i] = mask
            for k in range(m):
                if count >= deg[k]:
                    opts[k] |= 1 << i
        need = 0
        for k in range(m):
            if deg[k] != deg[0]:
                break
            need += 1
        if opts[0] == 0 or (need > 1 and (opts[0] & (opts[0] - 1)) == 0):
            continue
        p0 = ptr
        free[0] = (1 << 17) - 1
        choices[0] = opts[0]
        depth = 0
        while depth >= 0:
            if choices[depth] == 0:
                depth -= 1
                continue
            bit = choices[depth] & (-choices[depth])
            choices[depth] ^= bit
            j = 0
            while bit >> j != 1:
                j += 1
            u[depth] = j
            if depth + 1 == m:
                rows[ptr, 0] = idx
                rows[ptr, 1:] = u
                ptr += 1
                assert ptr < cap
                assert ptr - p0 < per
                continue
            free[depth + 1] = free[depth] ^ bit
            depth += 1
            cand = opts[depth] & free[depth]
            for b in h[depth]:
                if b < 0:
                    break
                cand &= dom[u[b]]
            choices[depth] = cand
    return rows[:ptr].copy()


@njit
def tables(D):
    n = len(D)
    adj = np.zeros(n, np.int64)
    for i in range(n):
        for j in range(n):
            if D[i, j] == 1:
                adj[i] |= 1 << j
    ok = np.zeros(1 << n, np.int8)
    for m in range(1, 1 << n):
        b = m & (-m)
        for step in range(7):
            r = b
            for i in range(n):
                if b >> i & 1:
                    r |= adj[i] & m
            if r == b:
                break
            b = r
        if b == m:
            ok[m] = 1
    return ok


@njit
def innerarr(perms):
    n = len(perms[0])
    table = np.empty((1 << n, len(perms)), np.int32)
    for j in range(1 << n):
        for k, p in enumerate(perms):
            b = 0
            for t in range(n):
                if j >> p[t] & 1:
                    b |= 1 << (t + 17 - n)
            table[j, k] = b
    return table


@njit
def connect(rows, labels, sol, ok, table, perms, cap):
    n = len(sol[0]) - 1
    small = np.empty(10, np.int32)
    big = np.empty(10, np.int32)
    res = np.empty((cap, 18), np.int32)
    v = np.empty(17, np.int32)
    count = 0
    for a in sol:
        used = 0
        for i in range(n):
            j = a[i + 1]
            used |= 1 << j
            v[i] = j
        pos = n
        for j in range(17):
            if not (used >> j & 1):
                v[pos] = j
                pos += 1
        for i in range(10):
            r = rows if i < 5 else labels[a[0], 2:]
            b = 0
            for j in range(17):
                b |= ((r[v[j]] >> (i % 5)) & 1) << j
            big[i] = b & ((1 << n) - 1)
            small[i] = b >> n
        for k, perm in enumerate(perms):
            good = True
            for j in range(10):
                if not ok[big[j] | table[small[j], k]]:
                    good = False
                    break
            if good:
                res[count, 0] = a[0]
                for i in range(n):
                    res[count, 1 + i] = v[i]
                for i in range(17 - n):
                    res[count, 1 + n + i] = v[n + perm[i]]
                count += 1
                assert count < cap
    return res[:count].copy()


def orbits():
    points = [(int(a), int(b)) for a, b in grid if max(abs(a), abs(b), abs(a + b)) <= 2]
    for pair in combinations(points, 2):
        ori = pair
        images = []
        for _ in range(6):
            images.append(tuple(sorted(ori)))
            images.append(tuple(sorted((b, a) for a, b in ori)))
            ori = tuple((-b, a + b) for a, b in ori)
        if pair == min(images):
            yield pair


def completions(data, lim):
    xx = np.array(x, np.int16)
    outer = 0
    for i, hole in enumerate(orbits()):
        a, h, deg = shape(hole, lim)
        sol = embeddings(xx, data, h, deg, 100000, 100000)
        outer += len(sol)
        if not len(sol):
            continue
        ok = tables(D[np.ix_(a, a)])
        perm = np.array(list(permutations(range(17 - len(h)))), dtype=np.int32)
        table = innerarr(perm)
        con = connect(xx, data, sol, ok, table, perm, 200000)
        print(hole, "outer", len(sol), "connected", len(con), flush=True)
        yield a, con
    print("All partial assignments", outer)


def summarize(data, assignments):
    from functools import lru_cache
    from collections import Counter

    @lru_cache(None)
    def stats(row):
        def d(p, q):
            a = p[0] - q[0]
            b = p[1] - q[1]
            return a * a + a * b + b * b

        rad = max(d(i, j) for i, j in combinations(row, 2))
        graph = [(i, j) for i, j in combinations(row, 2) if d(i, j) == 1]

        def connected(skip=None):
            seen = {row[0]}
            for _ in range(6):
                for e in graph:
                    if e != skip and (e[0] in seen or e[1] in seen):
                        seen.update(e)
            return len(seen) == 7

        assert connected()
        return rad, sum(not connected(e) for e in graph), len(graph)

    @lru_cache(None)
    def checks(k):
        q = labels_to_checks(x, data[k, 2:].tolist())
        return q["X"] + q["Z"]

    rows = []
    for a, con in assignments:
        for row in con:
            idx = int(row[0])
            pts = [None] * 17
            for j, site in enumerate(a):
                pts[row[1 + j]] = tuple(map(int, grid[site]))
            diam, br, edges = zip(*(stats(tuple(sorted(pts[i] for i in g))) for g in checks(idx)))
            rows.append(
                (
                    max(diam),
                    int(data[idx, 0]),
                    -int(data[idx, 1]),
                    sum(br),
                    -br.count(0),
                    -min(edges),
                    -sum(edges),
                    idx,
                    pts,
                )
            )
    rows.sort()
    print("total", len(rows), "matrices", len(set(r[7] for r in rows)), Counter(r[0] for r in rows))
    print(
        "min L4 count", sum(r[1] == 228 for r in rows), "min bridge count", min(r[3] for r in rows)
    )
    if len(data) > 4:
        assert len(rows) == 50952 and len(set(r[7] for r in rows)) == 2216
        assert all(r[0] == 9 for r in rows)
        assert sum(r[1] == 228 for r in rows) == 656
        assert sum(r[1:3] == (228, -710) for r in rows) == 572
        assert rows[0][:4] == (9, 228, -710, 22) and min(r[2] for r in rows) == -710
        assert min(r[3] for r in rows) == 11 and min(r[4] for r in rows) == -6
    else:
        assert len(rows) == 312 and all(r[0] == 12 for r in rows)
        assert rows[0][:4] == (12, 228, -713, 24)
    picks = {
        "selected": rows[0],
        "fewest-bridges": min(rows, key=lambda r: (r[3], r[1], r[2], r[4:])),
        "robust": min(rows, key=lambda r: (r[4], r[3], r[1], r[2], r[5:])),
    }
    for name, r in picks.items():
        print(name, r[:8])
    return picks


def main():
    data = classify_all()
    ranked = data[np.lexsort((-data[:, 1], data[:, 0]))]
    picks = summarize(ranked, completions(ranked, 9))
    wide = ranked[:4]
    assert all(row[1] == 713 for row in wide)
    picks["alternative"] = summarize(wide, completions(wide, 12))["selected"]
    for name, r in picks.items():
        saved = json.loads((ROOT / "data" / (name + ".json")).read_bytes())
        assert saved["x"] == x and saved["z"] == ranked[r[7], 2:].tolist()
        assert saved["indices"] == list(map(list, r[8]))
    print("Compact and alternative choices verified.")


if __name__ == "__main__":
    main()
