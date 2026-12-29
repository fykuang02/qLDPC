"""Search a 14-site shape with two disjoint sets of long pairs."""

from itertools import combinations
import numpy as np
from numba import njit


def capacity():
    ok = np.zeros(128, np.bool_)
    for p in combinations(range(7), 4):
        a, b, c, d = [i + 1 for i in p]
        if a ^ b ^ c ^ d:
            r = sum(1 << i for i in p)
            for j in range(128):
                if j & r == r:
                    ok[j] = True
    return ok


def prep(x):
    forms = [32 + 4 * i for i in range(1, 8)] + [4 * i + j for j in [1, 2, 3] for i in range(16)]
    return np.array(
        [sum(1 << j for j, u in enumerate(forms) if ((32 + v) & u).bit_count() & 1) for v in x],
        np.int64,
    )


@njit
def valid(v, low):
    if not low[v & 127]:
        return False
    return (
        int(bool(v & (65535 << 7))) + int(bool(v & (65535 << 23))) + int(bool(v & (65535 << 39)))
        >= 2
    )


@njit
def stars(x, y, low, cap):
    buf = np.empty((cap, 5), np.int64)
    n = 0
    for i in range(28):
        for j in range(i):
            p = (1 << i) | (1 << j)
            a = x[i] | x[j]
            b = y[i] | y[j]
            xx = np.empty(28, np.int64)
            yy = np.empty(28, np.int64)
            for k in range(28):
                xx[k] = ((1 << 55) - 1) ^ (a & x[k])
                yy[k] = ((1 << 55) - 1) ^ (b & y[k])
            avail = np.empty((5, 3), np.int64)
            avail[0, 0] = avail[0, 1] = (1 << 55) - 1
            avail[0, 2] = 0
            idx = np.zeros(5, np.int32)
            r = 0
            while r >= 0:
                k = idx[r]
                if k >= 28:
                    r -= 1
                    continue
                idx[r] += 1
                if k == i or k == j:
                    continue
                u = avail[r, 0] & xx[k]
                v = avail[r, 1] & yy[k]
                if not valid(u, low) or not valid(v, low):
                    continue
                mark = avail[r, 2] | (1 << k)
                if r < 3:
                    r += 1
                    avail[r, 0] = u
                    avail[r, 1] = v
                    avail[r, 2] = mark
                    idx[r] = k + 1
                else:
                    assert n < cap
                    buf[n, 0] = u
                    buf[n, 1] = v
                    buf[n, 2] = p | mark
                    buf[n, 3] = p
                    buf[n, 4] = mark
                    n += 1
    return buf[:n].copy()


@njit
def join(buf, low, limit):
    ans = np.empty((limit, 4), np.int64)
    n = 0
    for i in range(len(buf)):
        for j in range(i):
            if buf[i, 2] & buf[j, 2]:
                continue
            if valid(buf[i, 0] & buf[j, 0], low) and valid(buf[i, 1] & buf[j, 1], low):
                ans[n, 0:2] = buf[i, 3:5]
                ans[n, 2:4] = buf[j, 3:5]
                n += 1
                if n == limit:
                    return ans
    return ans[:n].copy()


def groups(a, b, limit=100):
    low = capacity()
    buf = stars(prep(a), prep(b), low, 1200000)
    arr = join(buf, low, limit)
    return len(buf), arr.tolist()
