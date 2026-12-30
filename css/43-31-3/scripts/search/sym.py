"""Generate two independent admissible labelings of the outer twelve sites."""

import numpy as np
from numba import njit
from itertools import combinations
from pair import table, stats, columns


@njit
def cards(x, seed, size):
    np.random.seed(seed)
    masks = np.array([7, 14, 21, 28, 35, 42, 49, 56])
    pool = np.empty((size, 20), np.int32)
    done = 0
    trials = 0
    order = np.arange(40, dtype=np.int32)
    while done < size:
        trials += 1
        if trials > 4000000:
            raise ValueError("no cards")
        seen = 0
        valid = True
        for a in range(4):
            if a < 2:
                h = masks[np.random.randint(8)]
            else:
                b = 2 if a == 2 else 6
                h = 63 ^ (x[pool[done, b]] | x[pool[done, b + 1]])
            j = [0, 4, 8, 10][a]
            goal = [4, 8, 10, 12][a]
            for i in range(40):
                k = np.random.randint(i, 40)
                order[i], order[k] = order[k], order[i]
                r = order[i]
                if (seen >> (r // 2)) & 1 or (x[r] & h) != x[r]:
                    continue
                if a == 1 and j < 6 and ((x[pool[done, 0]] | x[pool[done, 1]]) & x[r ^ 1]):
                    continue
                seen |= 1 << (r // 2)
                pool[done, j] = r
                j += 1
                if j == goal:
                    break
            if j < goal:
                valid = False
                break
        if not valid:
            continue
        j = 12
        for i in range(20):
            if not (seen >> i) & 1:
                pool[done, j] = 2 * i
                j += 1
        assert j == 20
        done += 1
    return pool


@njit
def draw(T, F, x, pool, tri, seed, count):
    np.random.seed(seed)
    p = np.zeros(20, np.int32)
    q = np.arange(3, dtype=np.int32)
    free = np.arange(12, 20, dtype=np.int32)
    V = np.zeros(256, np.int32)
    W = np.zeros(256, np.int32)
    out = []
    for ix in range(count):
        a = pool[np.random.randint(len(pool))]
        b = pool[np.random.randint(len(pool))]
        np.random.shuffle(free)
        np.random.shuffle(q)
        w = 0
        v = 0
        for i in range(3):
            v ^= F[i, q[i]]
        for j in range(20):
            r = a[j] // 2
            u = b[free[j - 12] if j >= 12 else j]
            p[r] = u // 2
            t = (a[j] ^ u) & 1
            w |= t << r
            v ^= T[r, p[r], t]
        if (v ^ (v >> 3)) & (7 | (7 << 6) | (7 << 12)):
            continue
        V[0] = v
        W[0] = w
        for i in range(8):
            r = a[12 + i] // 2
            for j in range(1 << i):
                V[j + (1 << i)] = V[j] ^ T[r, p[r], 1] ^ T[r, p[r], 0]
                W[j + (1 << i)] = W[j] ^ (1 << r)
        for j in range(256):
            if V[j]:
                continue
            z = x.copy()
            for i in range(40):
                z[i] = x[2 * p[i // 2] + ((i ^ (W[j] >> (i // 2))) & 1)]
            for i in range(3):
                z[40 + i] = x[40 + q[i]]
            l3, l4, b2 = stats(x, z, tri)
            out.append((l3, l4, b2, ix, W[j], p.copy(), q.copy(), a.copy()))
    return out


def campaign(f, seed, count=1800000):
    T, F, x = table(f)
    pool = cards(x, seed, 4096)
    tri = np.array(
        [(i, j, k) for i, j, k in combinations(range(43), 3) if x[i] ^ x[j] ^ x[k] == 0], np.int32
    )
    assert len(tri) == 203
    return draw(T, F, x, pool, tri, seed + 100, count)


def design(f, seed, row, count=1800000):
    l3, l4, b, ix, word, p, q, a = row
    x, z = columns(f, p.tolist(), q.tolist(), word)
    assert all(
        sum((u >> i) & (v >> j) & 1 for u, v in zip(x, z)) % 2 == 0
        for i in range(6)
        for j in range(6)
    )
    return dict(
        l3=l3,
        l4=l4,
        b2=b,
        permutation=p.tolist(),
        fixed_order=q.tolist(),
        fixed=3,
        design=f,
        sample=ix,
        word=word,
        x=x,
        z=z,
        stream=seed,
        draws=count,
        card=a.tolist(),
        shape=9007,
    )
