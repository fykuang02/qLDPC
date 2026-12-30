"""Optimize nearest-neighbor graphs by changing both row bases after a move."""

from algebra import family
import numpy as np
from numba import njit
from graph import scores, info, dist


def shape(h):
    corners = [(2, 0), (0, 2), (-2, 2), (-2, 0), (0, -2), (2, -2)]
    keep = [0, 2, 4] if h == 0 else [0, 1, 2]
    return [
        (i, j)
        for i in range(-2, 3)
        for j in range(-2, 3)
        if i * i + j * j + i * j < 4 or (i, j) in [corners[k] for k in keep]
    ]


def prepare(h):
    sites = shape(h)
    assert len(sites) == 16 and max(dist(i, j) for i in sites for j in sites) == 13
    loss = scores(info(sites))
    E = np.asarray(
        [(i, j) for i in range(16) for j in range(i) if dist(sites[i], sites[j]) > 12], np.int64
    )
    return loss, penalties(E)


@njit
def penalties(E):
    result = np.zeros(65536, np.int32)
    for mask in range(65536):
        for i, j in E:
            if (mask >> i) & (mask >> j) & 1:
                result[mask] += 1
    return result


def rows(x, z):
    return np.asarray(
        [
            [i for i, v in enumerate(side) if (u & v).bit_count() % 2]
            for side in (x, z)
            for u in range(1, 64)
            if u != 32
        ],
        np.int32,
    )


@njit
def evaluate(o, R, loss):
    val = np.empty(62, np.int32)
    base = np.empty(12, np.int32)
    total = 0
    for side in range(2):
        for k in range(62):
            bit = 0
            for i in range(16):
                bit |= 1 << o[R[side * 62 + k, i]]
            val[k] = loss[bit] * 64 + 1 + k + int(k >= 31)
        span = np.zeros(6, np.int32)
        n = 0
        while n < 6:
            j = np.argmin(val)
            v = val[j]
            val[j] = 10**8
            a = v & 63
            for i in range(6):
                if a >> i & 1:
                    if span[i]:
                        a ^= span[i]
                    else:
                        span[i] = a
                        total += v >> 6
                        base[6 * side + n] = v & 63
                        n += 1
                        break
    return total, base


@njit
def work(seed, steps, init, R, loss, temperature):
    np.random.seed(seed)
    o = init.copy()
    v, sel = evaluate(o, R, loss)
    opt = v
    best = o.copy()
    for t in range(steps):
        i = np.random.randint(32)
        j = np.random.randint(32)
        if o[i] == o[j]:
            continue
        o[i], o[j] = o[j], o[i]
        value, nxt = evaluate(o, R, loss)
        if value <= v or np.random.rand() < np.exp(
            (v - value) / (0.32 + temperature * (1 - t / steps) ** 3)
        ):
            v = value
            if v < opt:
                opt = v
                sel = nxt
                best = o.copy()
        else:
            o[i], o[j] = o[j], o[i]
    return opt, sel, best


def transform(x, basis):
    return [sum(1 << j for j, u in enumerate(basis) if (int(u) & v).bit_count() % 2) for v in x]


def design(k, h, seed, steps, penalty, tables):
    x, z = family(k)
    sites = shape(h)
    R = rows(x, z)
    loss, far = tables
    o = np.arange(32, dtype=np.int32) // 2
    np.random.default_rng(seed).shuffle(o)
    val, basis, p = work(seed, steps, o, R, loss + penalty * far, 15 + penalty * 1.6)
    a = transform(x, basis[:6])
    b = transform(z, basis[6:])
    masks = [
        sum(1 << int(j) for j in set(p[r]))
        for side in [a, b]
        for r in [[i for i, u in enumerate(side) if (u >> t) & 1] for t in range(6)]
    ]
    assert val == int(sum((loss + penalty * far)[m] for m in masks))
    return dict(
        x=a,
        z=b,
        seed=seed,
        steps=steps,
        penalty=penalty,
        h=h,
        k=k,
        indices=[list(sites[j]) for j in p],
        layers=2,
        basis=basis.tolist(),
        far=sum(int(far[m]) for m in masks),
        cost=sum(int(loss[m]) for m in masks),
    )
