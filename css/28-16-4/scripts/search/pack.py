"""Assign qubit pairs on the triangular lattice and choose check bases."""

import numpy as np
from numba import njit

from placement import transform

SITES = [
    (-1, -1),
    (1, 1),
    (2, 0),
    (-1, 2),
    (1, -2),
    (2, -2),
    (2, -1),
    (-1, 0),
    (-1, 1),
    (0, -1),
    (0, 0),
    (0, 1),
    (1, -1),
    (1, 0),
]


def dist(a, b):
    i, j = a[0] - b[0], a[1] - b[1]
    return i * i + i * j + j * j


def info():
    adj = np.array(
        [sum(1 << j for j, q in enumerate(SITES) if dist(p, q) == 1) for p in SITES], np.int32
    )
    assert [(i, j) for i in range(14) for j in range(i) if dist(SITES[i], SITES[j]) > 9] == [
        (1, 0),
        (2, 0),
        (4, 3),
        (5, 3),
    ]
    return adj


@njit
def linked(v, cuts, bit):
    reach = v & (-v)
    while True:
        more = reach
        part = reach
        while part:
            b = part & (-part)
            more |= cuts[bit[b]]
            part ^= b
        more &= v
        if more == reach:
            return more == v
        reach = more


@njit
def scores(adj):
    bit = np.zeros(16384, np.int32)
    for j in range(14):
        bit[1 << j] = j
    out = np.zeros(16384, np.int32)
    for w in range(1, 16384):
        g = adj.copy()
        bad = 0
        bridges = 0
        ends = 0
        edges = 0
        if not linked(w, g, bit):
            bad = 1
        for i in range(14):
            if w >> i & 1:
                d = adj[i] & w
                if d & (d - 1) == 0:
                    ends += 1
                for j in range(i):
                    if d >> j & 1:
                        edges += 1
                        if not bad and not (adj[j] & d):
                            g[i] ^= 1 << j
                            g[j] ^= 1 << i
                            if not linked(w, g, bit):
                                bridges += 1
                            g[i] ^= 1 << j
                            g[j] ^= 1 << i
        out[w] = bad * (260 + ends * 8) + 35 * bridges + 30 - edges
    return out


def allowed(x, blocks):
    rows = []
    for u in range(1, 64):
        r = [i for i, t in enumerate(x) if (u & t).bit_count() & 1]
        if len(r) not in [12, 14]:
            continue
        m = sum(1 << i for i in r)
        if (m & blocks[0] and m & blocks[1]) or (m & blocks[2] and m & blocks[3]):
            continue
        rows.append([u, len(r)] + r + [0] * (14 - len(r)))
    return rows


@njit
def score(rows, cut, p, loss):
    basis = np.zeros(12, np.int32)
    cost = 0
    for start, end, base in ((0, cut, 0), (cut, len(rows), 6)):
        low = np.empty(7, np.int32)
        high = np.full(4, 10**8, np.int32)
        n = 0
        for k in range(start, end):
            u = rows[k, 0]
            s = 0
            for i in range(2, rows[k, 1] + 2):
                s |= 1 << p[rows[k, i]]
            val = loss[s] * 64 + u
            if rows[k, 1] == 12:
                j = n
                n += 1
                while j > 0 and low[j - 1] > val:
                    low[j] = low[j - 1]
                    j -= 1
                low[j] = val
            else:
                if val < high[u & 3]:
                    high[u & 3] = val
        a = 0
        cnt = 0
        for j in range(n):
            u = low[j] & 63
            if cnt == 3 and a == u:
                continue
            a ^= u
            basis[base + cnt] = u
            cost += low[j] >> 6
            cnt += 1
            if cnt == 4:
                break
        assert cnt == 4
        for j in (4, 5):
            i = np.argmin(high)
            assert high[i] < 10**8
            basis[base + j] = high[i] & 63
            cost += high[i] >> 6
            high[i] = 10**8
    return cost, basis


@njit
def anneal(rows, cut, init, moves, seed, steps, loss):
    np.random.seed(seed)
    p = init.copy()
    best = p.copy()
    v, sel = score(rows, cut, p, loss)
    opt = v
    for t in range(steps):
        i, j = moves[np.random.randint(len(moves))]
        if p[i] == p[j]:
            continue
        p[i], p[j] = p[j], p[i]
        new, pick = score(rows, cut, p, loss)
        if new <= v or np.random.rand() < np.exp((v - new) / (0.25 + 105 * (1 - t / steps) ** 3)):
            v = new
            if v < opt:
                opt = v
                sel = pick
                best = p.copy()
        else:
            p[i], p[j] = p[j], p[i]
    return opt, best, sel


def pack(a, b, blocks, seed, loss, steps=6000):
    x = [32 + i for i in a]
    z = [32 + i for i in b]
    A = allowed(x, blocks)
    B = allowed(z, blocks)
    rows = np.asarray(A + B, np.int32)
    rng = np.random.default_rng(seed)
    p = np.full(28, -1, np.int32)
    moves = []
    for start, bits in zip((0, 1, 3, 4, 6), list(blocks) + [((1 << 28) - 1) ^ sum(blocks)]):
        slots = [i for i in range(28) if bits >> i & 1]
        rng.shuffle(slots)
        for j, k in enumerate(slots):
            p[k] = start + j // 2
        moves.extend((i, j) for i in slots for j in slots if i < j)
    assert min(p) >= 0
    cost, p, sel = anneal(rows, len(A), p, np.asarray(moves, np.int32), seed, steps, loss)
    return dict(
        x=transform(x, sel[:6]),
        z=transform(z, sel[6:]),
        indices=[list(SITES[j]) for j in p],
        basis=sel.tolist(),
        seed=seed,
        cost=cost,
        layers=2,
    )
