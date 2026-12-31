"""Orient pairs independently by solving all 36 commutation equations."""

from itertools import combinations
import numpy as np
from numba import njit
from shapes import DATA
from shells import cards, slots
from pair import labels, stats


def tables(f, kind):
    x = np.array(labels(f, kind), np.int32)
    T = np.array(
        [[sum(int(b) << (6 * j) for j in range(6) if (a >> j) & 1) for b in x] for a in x], np.int64
    )
    tri = np.array(
        [(i, j, k) for i, j, k in combinations(range(50), 3) if x[i] ^ x[j] ^ x[k] == 0], np.int32
    )
    return x, T, tri


@njit
def solve(x, T, tri, pool, seed, count, n):
    np.random.seed(seed)
    perm = np.arange(50 - n, dtype=np.int32)
    b = np.empty(50, np.int32)
    z = np.empty(50, np.int32)
    cols = np.zeros(36, np.int64)
    words = np.zeros(36, np.int32)
    allowed = np.zeros(36, np.int32)
    keys = np.zeros(25, np.int32)
    lookup = np.zeros(4096, np.int32)
    for i in range(1, 4096):
        lookup[i] = 0 if i & 1 else lookup[i >> 1] + 1
    out = []
    for ix in range(count):
        a = pool[np.random.randint(len(pool))]
        b[:] = pool[np.random.randint(len(pool))]
        np.random.shuffle(perm)
        inner = b[n:50].copy()
        for j in range(50 - n):
            b[n + j] = inner[perm[j]]
        rhs = np.int64(0)
        nt = 0
        for j in range(25):
            u, v = a[2 * j], a[2 * j + 1]
            s, t = b[2 * j], b[2 * j + 1]
            q = T[u, s] ^ T[v, t]
            rhs ^= q
            c = q ^ T[u, t] ^ T[v, s]
            word = 1 << j
            while c:
                if c & 4095:
                    k = lookup[c & 4095]
                elif (c >> 12) & 4095:
                    k = 12 + lookup[(c >> 12) & 4095]
                else:
                    k = 24 + lookup[c >> 24]
                if allowed[k] != ix + 1:
                    allowed[k] = ix + 1
                    cols[k] = c
                    words[k] = word
                    break
                c ^= cols[k]
                word ^= words[k]
            if not c:
                keys[nt] = word
                nt += 1
        word = 0
        while rhs:
            if rhs & 4095:
                k = lookup[rhs & 4095]
            elif (rhs >> 12) & 4095:
                k = 12 + lookup[(rhs >> 12) & 4095]
            else:
                k = 24 + lookup[rhs >> 24]
            if allowed[k] != ix + 1:
                break
            word ^= words[k]
            rhs ^= cols[k]
        if rhs:
            continue
        for flag in range(1 << nt):
            w = word
            for j in range(nt):
                if flag >> j & 1:
                    w ^= keys[j]
            for j in range(50):
                z[a[j]] = x[b[j ^ ((w >> (j // 2)) & 1)]]
            l3, l4, b2 = stats(x, z, tri)
            out.append((l3, l4, b2, ix, w, a.copy(), b.copy()))
    return out


def campaign(f, seed, count=2000000, size=256):
    pool = cards(f, seed, size)
    return solve(
        *tables(6 - 2 * (seed % 2), seed % 2),
        pool,
        seed + 100,
        count,
        2 * len(DATA[f][1][seed % 2]),
    )


def design(f, seed, row, count=2000000, size=256):
    l3, l4, b, ix, word, a, p = row
    x = labels(kind=seed % 2)
    z = [0] * 50
    G = {}
    for j, h in enumerate(slots(f)):
        z[a[j]] = x[p[j ^ ((word >> (j // 2)) & 1)]]
        if j < 2 * len(DATA[f][1][seed % 2]):
            G.setdefault(str(h), []).append(int(a[j]))
    assert all(
        sum((u >> i) & (v >> j) & 1 for u, v in zip(x, z)) % 2 == 0
        for i in range(6)
        for j in range(6)
    )
    return dict(
        l3=l3,
        l4=l4,
        b2=b,
        design=6 - 2 * (seed % 2),
        kind=seed % 2,
        sample=ix,
        word=word,
        x=x,
        z=z,
        stream=seed,
        draws=count,
        card=a.tolist(),
        second=p.tolist(),
        placed=G,
        shape=f,
        size=size,
    )
