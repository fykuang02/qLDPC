"""Search three blocks of sizes 10, 10 and 6 for disjoint four-set families."""

from itertools import combinations, permutations
import numpy as np
from numba import njit

B = [1, 2, 3, 4, 8, 12]
A = sorted(set(range(16)) - set(B))
X = [32 + x for x in A] + [48 + x for x in A + B]


def actions():
    group = []
    for p in permutations(B):
        # Any permutation of B extends uniquely to an affine map.
        f = {u: v for u, v in zip(B, p)}
        for a, b, c in combinations(B, 3):
            f[a ^ b ^ c] = f[a] ^ f[b] ^ f[c]
        assert len(f) == 16
        group.append(tuple(A.index(f[a]) for a in A))
    assert len(set(group)) == 720
    return sorted(group)


def first_reps():
    g = actions()
    leaves = []

    def visit(prefix, stab):
        if len(prefix) == 10:
            leaves.append(prefix)
            return
        used = set(prefix)
        for j in range(10):
            if j in used:
                continue
            vals = {u[j] for u in stab}
            used.update(vals)
            visit(prefix + (j,), [u for u in stab if u[j] == j])

    visit((), g)
    assert len(leaves) == 5040
    # Canonicalize left orbits by successive point stabilizers.
    table = {}

    def canon(p):
        out = []
        gs = g
        for v in p:
            if len(gs) == 1:
                return tuple(gs[0][a] for a in p)
            j = min(f[v] for f in gs)
            gs = [f for f in gs if f[v] == j]
            out.append(j)
        return tuple(out)

    for p in leaves:
        if p in table:
            continue
        for h in g:
            table[canon([p[a] for a in h])] = p
    return sorted(set(table.values()))


def outer(a, b):
    return sum(a << (4 * i) for i in range(4) if (b >> i) & 1)


def cross(a, p):
    v = 0
    for i, j in zip(a, p):
        v ^= outer(i, j)
    return v


def edges(a, p):
    v = [0] * 16
    for i, j in combinations(range(len(p)), 2):
        g = a[i] ^ a[j]
        b = 1 << (p[i] ^ p[j])
        if v[g] & b:
            return None
        v[g] |= b
    return v


def tables():
    allp = first_reps()
    ps = [[A[i] for i in p] for p in allp]
    ps = [p for p in ps if edges(A, p)]
    rs = list(permutations(B))
    idx = np.full(65536, -1, np.int32)
    for i, r in enumerate(rs):
        v = cross(B, r)
        assert idx[v] < 0
        idx[v] = i
    t = np.array([[outer(i, j) for j in range(16)] for i in range(16)], np.int32)
    print(
        "double cosets",
        len(allp),
        "eligible first blocks",
        len(ps),
        "R keys",
        int((idx >= 0).sum()),
        flush=True,
    )
    return [
        np.array(v, np.int32)
        for v in (
            A,
            ps,
            [cross(A, p) for p in ps],
            [edges(A, p) for p in ps],
            rs,
            idx,
            [edges(B, p) for p in rs],
            t,
        )
    ]


@njit
def scan(A, ps, keys, flags, rs, idx, rf, t):
    q = A.copy()
    log = np.zeros(5, np.int64)
    out = np.empty((20000, 26), np.int32)
    used = np.zeros(16, np.int32)
    first = np.empty(26, np.int32)
    while True:
        used[:] = 0
        ok = True
        v = 0
        for i in range(10):
            v ^= t[A[i], q[i]]
            for j in range(i):
                k = A[i] ^ A[j]
                e = 1 << (q[i] ^ q[j])
                if used[k] & e:
                    ok = False
                    break
                used[k] |= e
            if not ok:
                break
        log[0] += 1
        if ok:
            log[1] += 1
            for h in range(len(ps)):
                l = idx[keys[h] ^ v]
                if l < 0:
                    continue
                if log[2] == 0:
                    first[:10] = 48 + ps[h]
                    first[10:20] = 32 + q
                    first[20:] = 48 + rs[l]
                log[2] += 1
                good = True
                for k in range(1, 16):
                    if used[k] & flags[h, k]:
                        good = False
                        break
                if not good:
                    continue
                log[3] += 1
                for k in range(1, 16):
                    if (used[k] | flags[h, k]) & rf[l, k]:
                        good = False
                        break
                if good:
                    j = log[4]
                    assert j < len(out)
                    out[j, :10] = 48 + ps[h]
                    out[j, 10:20] = 32 + q
                    out[j, 20:] = 48 + rs[l]
                    log[4] += 1
        i = 8
        while i >= 0 and q[i] > q[i + 1]:
            i -= 1
        if i < 0:
            break
        j = 9
        while q[j] < q[i]:
            j -= 1
        q[i], q[j] = q[j], q[i]
        i += 1
        j = 9
        while i < j:
            q[i], q[j] = q[j], q[i]
            i += 1
            j -= 1
    return log, out[: log[4]].copy(), first.copy()


def run():
    d = tables()
    log, v, first = scan(*d)
    print("visits, simple, commuting, disjoint A, all disjoint", log, flush=True)
    assert log.tolist() == [3628800, 996480, 63488, 6, 6]
    return first.tolist(), v.tolist()
