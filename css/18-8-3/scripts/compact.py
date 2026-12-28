"""Enumerate every connected compact placement in the one-hole hexagon.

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
        if max(abs(a), abs(b), abs(a + b)) <= 2 and (a, b) != hole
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
    dom = np.zeros(18, np.int64)
    rows = np.empty((cap, 1 + m), np.int32)
    ptr = 0
    u = np.zeros(m, np.int32)
    for idx in range(len(s)):
        z = s[idx, 2:]
        opts[:] = 0
        for i in range(18):
            mask = 0
            count = 0
            for j in range(18):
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
        free[0] = (1 << 18) - 1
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
                    b |= 1 << (t + 18 - n)
            table[j, k] = b
    return table


@njit
def connect(rows, labels, sol, ok, table, perms, cap):
    n = len(sol[0]) - 1
    small = np.empty(10, np.int32)
    big = np.empty(10, np.int32)
    res = np.empty((cap, 19), np.int32)
    v = np.empty(18, np.int32)
    count = 0
    for a in sol:
        used = 0
        for i in range(n):
            j = a[i + 1]
            used |= 1 << j
            v[i] = j
        pos = n
        for j in range(18):
            if not (used >> j & 1):
                v[pos] = j
                pos += 1
        for i in range(10):
            r = rows if i < 5 else labels[a[0], 2:]
            b = 0
            for j in range(18):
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
                for i in range(18 - n):
                    res[count, 1 + n + i] = v[n + perm[i]]
                count += 1
                assert count < cap
    return res[:count].copy()


def detail(z, idx):
    rows = labels_to_checks(x, z)

    def dist(a, b):
        i, j = idx[a][0] - idx[b][0], idx[a][1] - idx[b][1]
        return i * i + i * j + j * j

    rad = max(dist(i, j) for v in rows.values() for row in v for i, j in combinations(row, 2))
    edges = []
    bridges = []
    for v in rows.values():
        for row in v:
            e = [(i, j) for i, j in combinations(row, 2) if dist(i, j) == 1]

            def connected(ban=None):
                reached = {row[0]}
                for n in range(6):
                    for i, j in e:
                        if (i, j) != ban and (i in reached or j in reached):
                            reached.update([i, j])
                return len(reached) == 7

            assert connected()
            edges.append(len(e))
            bridges.append(sum(not connected(a) for a in e))
    return [rad, sum(bridges), -bridges.count(0), -min(edges), -sum(edges)]


def compact(data):
    # The four deleted sites represent the orbits of the hexagon symmetries.
    rows = []
    for hole in [(-2, 0), (-2, 1), (-1, 0), (0, 0)]:
        a, h, deg = shape(hole, 9)
        xx = np.array(x, dtype=np.int16)
        sol = embeddings(xx, data, h, deg, 5000, 5000)
        ok = tables(D[np.ix_(a, a)])
        perm = np.array(list(permutations(range(18 - len(h)))), dtype=np.int32)
        table = innerarr(perm)
        con = connect(xx, data, sol, ok, table, perm, 5000)
        print("Hole", hole, "outer assignments", len(sol), "connected placements", len(con))
        for row in con:
            ix = np.empty(18, dtype=int)
            ix[row[1:]] = a
            inds = grid[ix].tolist()
            f, co, *z = data[row[0]].tolist()
            # Minimize quadruples, maximize recoverable doubles, then minimize bridges.
            rows.append([f, -co, *detail(z, inds), int(row[0]), inds])
    rows.sort()
    assert len(rows) == 980 and len(set(r[7] for r in rows)) == 85
    assert rows[0][:4] == [288, -670, 9, 35] and all(r[2] == 9 for r in rows)
    assert sum(r[0] == 288 for r in rows) == 8
    assert min(r[1] for r in rows) == -672 and min(r[3] for r in rows) == 27
    checks = {
        "selected": rows[0],
        "compact-max": min(rows, key=lambda q: q[1:7]),
        "fewest-bridges": min(rows, key=lambda q: q[3:7]),
    }
    for name, row in checks.items():
        saved = json.loads((ROOT / "data" / (name + ".json")).read_bytes())
        assert saved["x"] == x and saved["z"] == data[row[7], 2:].tolist()
        assert saved["indices"] == row[-1]
    for name, index in [("alternative", 0), ("recovery-max", 19)]:
        saved = json.loads((ROOT / "data" / (name + ".json")).read_bytes())
        assert saved["x"] == x and saved["z"] == data[index, 2:].tolist()
    print("All 980 connected assignments checked and five choices reproduced.")


if __name__ == "__main__":
    data = classify_all()
    compact(data[np.lexsort((-data[:, 1], data[:, 0]))])
