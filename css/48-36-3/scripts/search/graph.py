import numpy as np
from numba import njit, prange
import os

DUAL = os.environ.get("QEC_LAYOUT_THREADS") == "2" and os.environ.get("NUMBA_NUM_THREADS") == "2"


def dist(a, b):
    i, j = a[0] - b[0], a[1] - b[1]
    return i * i + i * j + j * j


def info(sites):
    adj = np.array(
        [sum(1 << j for j, q in enumerate(sites) if dist(p, q) == 1) for p in sites], np.int32
    )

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


@njit(parallel=DUAL)
def scores(adj):
    bit = np.zeros(16777216, np.int32)
    for j in range(24):
        bit[1 << j] = j
    out = np.zeros(16777216, np.int32)
    for idx in prange(1, 16777216):
        w = np.int64(idx)
        g = adj.copy()
        bad = 0
        bridges = 0
        ends = 0
        edges = 0
        if not linked(w, g, bit):
            bad = 1
        for i in range(24):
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
        out[w] = bad * (500 + ends * 8) + 45 * bridges + 40 - edges
    return out
