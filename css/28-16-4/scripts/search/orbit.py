"""Pair the CSS columns in orbits of a common order-three action."""

import numpy as np
from numba import njit

cycle = [0, 2, 3, 1]


def rot(x):
    return (x & 16) + 4 * cycle[(x >> 2) & 3] + cycle[x & 3]


def orbit(x):
    return [x, rot(x), rot(rot(x))]


O = [orbit(x) for x in [17, 4, 5, 6, 7, 20, 21, 22, 23]]
X = [16] + sum(O, [])
assert sorted(X) == list(range(4, 32))


def tensor(x, y):
    return sum(y << (5 * i) for i in range(5) if x >> i & 1)


def prep():
    C = np.zeros((9, 27), np.int32)
    M = np.zeros((9, 27), np.int64)
    for i, g in enumerate(O):
        for j, v in enumerate(sum(O, [])):
            for x, y in zip(g, orbit(v)):
                C[i, j] ^= tensor(x, y)
                M[i, j] |= 1 << (7 * (x >> 2) + (y >> 2))
    return C, M


@njit
def scan(X, Y, C, M, c0):
    used = np.zeros(10, np.int32)
    t = np.zeros(10, np.int32)
    t[0] = c0
    mask = np.zeros(10, np.int64)
    mask[0] = 1 << 32
    nxt = np.zeros(10, np.int32)
    z = np.empty(28, np.int32)
    z[0] = 16
    d = np.empty(28, np.int32)
    counts = np.zeros(1024, np.int32)
    log = np.zeros(715, np.int64)
    out = np.empty((20000, 28), np.int32)
    num = 0
    first = np.empty(28, np.int32)
    best = 200
    k = 0
    while k >= 0:
        j = nxt[k]
        if j >= 27:
            k -= 1
            continue
        nxt[k] += 1
        if k == 0 and j != 3 and j != 15:
            continue
        flag = 1 << (j // 3)
        if used[k] & flag or mask[k] & M[k, j]:
            continue
        for h in range(3):
            z[3 * k + 1 + h] = Y[j, h]
        used[k + 1] = used[k] | flag
        t[k + 1] = t[k] ^ C[k, j]
        mask[k + 1] = mask[k] | M[k, j]
        if k != 8:
            k += 1
            nxt[k] = 0
            continue
        log[0] += 1
        if t[9]:
            continue
        if not log[1]:
            first[:] = z
        log[1] += 1
        counts[:] = 0
        err = 0
        for i in range(28):
            d[i] = (X[i] << 5) | z[i]
            for a in range(i):
                q = d[i] ^ d[a]
                err += counts[q]
                counts[q] += 1
        assert err % 3 == 0
        I = err // 3
        log[2 + I] += 1
        if I < best:
            best = I
            num = 0
        if I == best:
            assert num < len(out)
            out[num] = z
            num += 1
    return log, best, out[:num].copy(), first


def family():
    C, M = prep()
    Y = np.array([orbit(v) for v in sum(O, [])], np.int32)
    log, best, out, first = scan(np.array(X, np.int32), Y, C, M, tensor(16, 16))
    print(
        "leaves", log[:2], "common", [(i, int(k)) for i, k in enumerate(log[2:]) if k], flush=True
    )
    assert tuple(log[:2]) == (110481408, 279792) and best == 9 and len(out) == 6768
    return first.tolist(), out.tolist()
