"""Anneal two-layer placements using an on-demand cache for projected checks."""

import numpy as np
from numba import njit
from patches import patches
from lens import dist
from functools import lru_cache


@lru_cache(None)
def shape(k):
    return patches()[k][-1]


def rows(o):
    return np.asarray(
        [
            (lambda ids: ids + [ids[-1]] * (26 - len(ids)))(
                [i for i, u in enumerate(o[s]) if u >> b & 1]
            )
            for s in "xz"
            for b in range(6)
        ],
        np.int32,
    )


def table(k):
    P = shape(k)
    D = np.array([[dist(a, b) for b in P] for a in P], np.int32)

    def mask(A):
        return np.asarray([sum(1 << i for i, t in enumerate(row) if t) for row in A], np.int32)

    return (
        mask(D == 1),
        mask(D > 19),
        mask(D == 19),
        np.zeros(1 << 21, np.int32),
        np.zeros((1 << 21, 4), np.int32),
    )


@njit
def low(x):
    return ((x & (-x)) * 130329821 >> 27) & 31


# The rank of a singleton bit is looked up by a de Bruijn hash.
BIT = np.zeros(32, np.int32)
for i in range(28):
    BIT[((1 << i) * 130329821 >> 27) & 31] = i
assert len(set(((1 << i) * 130329821 >> 27) & 31 for i in range(28))) == 28


@njit
def linked(w, adj, cut, one, two):
    seen = w & (-w)
    add = seen
    while add:
        bit = add & (-add)
        add -= bit
        i = BIT[low(bit)]
        more = adj[i] & w & ~seen
        if cut:
            if bit == one:
                more &= ~two
            if bit == two:
                more &= ~one
        seen |= more
        add |= more
    return seen == w


@njit
def pop(x):
    a = 0
    while x:
        x &= x - 1
        a += 1
    return a


@njit
def penalty(w, t):
    adj, far, wide, tag, buf = t
    slot = ((w * 2654435761) >> 11) & 2097151
    if tag[slot] != w:
        tag[slot] = w
        good = linked(w, adj, False, 0, 0)
        a = w
        f = m = e = b = 0
        while a:
            bit = a & (-a)
            a -= bit
            i = BIT[low(bit)]
            f += pop(far[i] & a)
            m += pop(wide[i] & a)
            d = adj[i] & a
            e += pop(d)
            if good:
                while d:
                    u = d & (-d)
                    d -= u
                    j = BIT[low(u)]
                    if not (adj[i] & adj[j] & w) and not linked(w, adj, True, bit, u):
                        b += 1
        buf[slot, 0] = f
        buf[slot, 1] = m
        buf[slot, 2] = b + 100 * (1 - int(good))
        buf[slot, 3] = e
    return buf[slot, 0], buf[slot, 1], buf[slot, 2], buf[slot, 3]


@njit
def evaluate(R, order, t):
    f = m = b = e = 0
    for row in R:
        mask = 0
        for j in row:
            mask |= 1 << order[j]
        a1, a2, a3, a4 = penalty(mask, t)
        f += a1
        m += a2
        b += a3
        e += a4
    return f, m, b, e


@njit
def energy(R, order, t, hard, mid):
    a, b, c, d = evaluate(R, order, t)
    return hard * a + mid * b + 40 * c - d


@njit
def walk(R, start, t, seed, steps, hard, mid, temp, polish):
    np.random.seed(seed)
    order = start.copy()
    best = order.copy()
    v = energy(R, order, t, hard, mid)
    optimum = v
    for it in range(steps):
        i = np.random.randint(55)
        j = np.random.randint(55)
        if order[i] == order[j]:
            continue
        k = j
        if polish and np.random.rand() < 0.3:
            k = np.random.randint(55)
        order[i], order[j] = order[j], order[i]
        order[j], order[k] = order[k], order[j]
        a = energy(R, order, t, hard, mid)
        if a <= v or np.random.rand() < np.exp((v - a) / (0.18 + temp * (1 - it / steps) ** 3)):
            v = a
            if v < optimum:
                best = order.copy()
                optimum = v
        else:
            order[j], order[k] = order[k], order[j]
            order[i], order[j] = order[j], order[i]
    for _ in range(10 if steps else 0):
        order = best.copy()
        v = optimum
        for i in range(55):
            for j in range(i):
                order[i], order[j] = order[j], order[i]
                for k in range(0 if polish else j, j + 1):
                    order[j], order[k] = order[k], order[j]
                    val = energy(R, order, t, hard, mid)
                    if val < optimum:
                        optimum = val
                        best = order.copy()
                    order[j], order[k] = order[k], order[j]
                order[i], order[j] = order[j], order[i]
        if optimum == v:
            break
    return best


def trial(o, h, t, seed, steps=27000, hard=240, mid=1, temp=62, polish=False, previous=None):
    P = shape(h)
    R = rows(o)
    if previous is None:
        order = np.random.default_rng(seed).permutation(56).astype(np.int32)[:55] // 2
        path = []
    else:
        order = np.asarray([P.index(tuple(p)) for p in previous["indices"]], np.int32)
        path = previous["route"]
    order = walk(R, order, t, seed, steps, hard, mid, temp, polish)
    losses = list(evaluate(R, order, t))
    return dict(
        o,
        shape=h,
        route=path + [[seed, steps, hard, mid, temp, polish]],
        indices=[list(P[i]) for i in order],
        losses=losses,
    )
