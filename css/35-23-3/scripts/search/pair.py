"""Commuting orbit matchings at the column weight bound for CSS [[35,23,3]]."""

from itertools import combinations
import numpy as np
from numba import njit

REPS = [1, 8, 3, 9, 10, 12, 24, 13, 14, 26, 28]


def rot(v):
    return ((v & 27) << 1) | ((v & 36) >> 2)


def orbit(v):
    return [v, rot(v), rot(rot(v))]


def columns(p, s):
    x = sum((orbit(v) for v in REPS), []) + [7, 56]
    z = [x[3 * p[j] + (s[j] + q) % 3] for j in range(11) for q in range(3)] + [7, 56]
    return x, z


def table():
    # X rows 0 and 3 against all six Z rows generate all cross constraints.
    T = np.zeros((11, 11, 3), np.int32)
    x = sum((orbit(v) for v in REPS), []) + [7, 56]
    for i, j, a in np.ndindex(T.shape):
        for q in range(3):
            v = x[3 * i + q]
            u = x[3 * j + (a + q) % 3]
            if v & 1:
                T[i, j, a] ^= u
            if v & 8:
                T[i, j, a] ^= u << 6
    return T, np.array(x, np.int32)


@njit
def stats(x, z, tri):
    common = 0
    for i, j, k in tri:
        if z[i] ^ z[j] ^ z[k] == 0:
            common += 1
    A = np.zeros(4096, np.int32)
    L = np.zeros((35, 3), np.int32)
    for i in range(35):
        L[i, 0] = x[i]
        L[i, 1] = z[i] << 6
        L[i, 2] = L[i, 0] ^ L[i, 1]
    for i in range(35):
        for j in range(i):
            for a in range(3):
                for b in range(3):
                    A[L[i, a] ^ L[j, b]] += 1
    pairs = 0
    B = 0
    for v in A:
        if v > 0:
            B += 1
            pairs += v * (v - 1) // 2
    for i in range(35):
        for a in range(3):
            if A[L[i, a]]:
                B -= 1
    return 232 + common, (pairs - 6 * (232 + common)) // 3, B


@njit
def meet(T, x, perms, tri):
    out = []
    # Low five and high six digits of the ternary shift word.
    for ix in range(len(perms)):
        p = perms[ix]
        head = np.full(4096, -1, np.int32)
        nxt = np.empty(243, np.int32)
        for lo in range(243):
            a = lo
            v = 0
            for i in range(5):
                v ^= T[i, p[i], a % 3]
                a //= 3
            nxt[lo] = head[v]
            head[v] = lo
        for hi in range(729):
            a = hi
            v = 7 ^ (56 << 6)
            for i in range(5, 11):
                v ^= T[i, p[i], a % 3]
                a //= 3
            lo = head[v]
            while lo >= 0:
                z = np.empty(35, np.int32)
                z[33] = 7
                z[34] = 56
                a = lo + 243 * hi
                for i in range(11):
                    for q in range(3):
                        z[3 * i + q] = x[3 * p[i] + (q + a % 3) % 3]
                    a //= 3
                l3, l4, b = stats(x, z, tri)
                out.append((l3, l4, b, ix, lo + 243 * hi))
                lo = nxt[lo]
    return out


def number(s):
    return [s // (3**i) % 3 for i in range(11)]


def sample(count=6000, seed=352303):
    T, x = table()
    rng = np.random.default_rng(seed)
    perms = np.asarray([rng.permutation(11) for _ in range(count)], np.int32)
    tri = np.array(
        [(i, j, k) for i, j, k in combinations(range(35), 3) if x[i] ^ x[j] ^ x[k] == 0], np.int32
    )
    assert len(tri) == 116
    records = meet(T, x, perms, tri)
    return records, perms


def make(row, perms):
    l3, l4, b, ix, word = row
    p = perms[ix].tolist()
    s = number(word)
    x, z = columns(p, s)
    return dict(l3=l3, l4=l4, b2=b, permutation=p, shifts=s, sample=ix, word=word, x=x, z=z)
