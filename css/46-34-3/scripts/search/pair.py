"""Match the 46 column labels under an order-two row permutation."""

from itertools import combinations
import numpy as np
from numba import njit


def flip(v):
    return ((v & 7) << 3) | (v >> 3)


def labels(f):
    if f == 0:
        return [
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            23,
            24,
            25,
            27,
            28,
            29,
            32,
            33,
            34,
            35,
            36,
            38,
            39,
            40,
            41,
            42,
            44,
            46,
            48,
            49,
            50,
            52,
            54,
            56,
            58,
            60,
        ]
    assert f == 2
    S = {v for v in range(1, 64) if v.bit_count() <= 3 and v not in (22, 36, 50)}
    S.update([23, 30, 39, 46, 51, 53, 58, 60])
    reps = sorted(i for i in S if i < flip(i))
    fixed = sorted(i for i in S if i == flip(i))
    assert len(fixed) == f and all(flip(i) in S for i in S)
    return sum(([i, flip(i)] for i in reps), []) + fixed


def columns(f, p, q, word):
    x = labels(f)
    m = len(p)
    z = [x[2 * p[i] + (t ^ ((word >> i) & 1))] for i in range(m) for t in range(2)] + [
        x[2 * m + j] for j in q
    ]
    return x, z


def table(f):
    x = labels(f)
    m = (46 - f) // 2

    # Pack X rows 0, 1 and 2 against the six Z rows.
    def product(a, b):
        return sum(b << (6 * i) for i in range(3) if a >> i & 1)

    T = np.zeros((m, m, 2), np.int32)
    for i, j, b in np.ndindex(T.shape):
        T[i, j, b] = product(x[2 * i], x[2 * j + b]) ^ product(x[2 * i + 1], x[2 * j + 1 - b])
    F = np.array([[product(i, j) for j in x[-f:]] for i in x[-f:]], np.int32)
    return T, F, np.array(x, np.int32)


@njit
def stats(x, z, tri):
    common = 0
    for i, j, k in tri:
        if z[i] ^ z[j] ^ z[k] == 0:
            common += 1
    A = np.zeros(4096, np.int32)
    L = np.zeros((46, 3), np.int32)
    for i in range(46):
        L[i, 0] = x[i]
        L[i, 1] = z[i] << 6
        L[i, 2] = L[i, 0] ^ L[i, 1]
    for i in range(46):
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
    for i in range(46):
        for a in range(3):
            if A[L[i, a]]:
                B -= 1
    return 492 + common, (pairs - 6 * (492 + common)) // 3, B


@njit
def meet(T, F, x, perms, fix, tri):
    out = []
    m = perms.shape[1]
    f = fix.shape[1]
    for ix in range(len(perms)):
        p = perms[ix]
        q = fix[ix]
        v = 0
        for i in range(f):
            v ^= F[i, q[i]]
        for i in range(m):
            v ^= T[i, p[i], 0]
        # Every change of orientation adds identical low and high three-bit halves.
        if (v ^ (v >> 3)) & (7 | (7 << 6) | (7 << 12)):
            continue
        piv = np.zeros(18, np.int32)
        words = np.zeros(18, np.int32)
        free = np.empty(m, np.int32)
        deg = 0
        for i in range(m):
            a = T[i, p[i], 1] ^ T[i, p[i], 0]
            w = 1 << i
            for j in range(18):
                if (a >> j) & 1:
                    if piv[j]:
                        a ^= piv[j]
                        w ^= words[j]
                    else:
                        piv[j] = a
                        words[j] = w
                        break
            if not a:
                free[deg] = w
                deg += 1
        s = 0
        for j in range(18):
            if v >> j & 1:
                v ^= piv[j]
                s ^= words[j]
        if v:
            continue
        z = np.empty(46, np.int32)
        for i in range(f):
            z[2 * m + i] = x[2 * m + q[i]]
        for key in range(1 << deg):
            u = s
            for i in range(deg):
                if key >> i & 1:
                    u ^= free[i]
            for i in range(m):
                b = (u >> i) & 1
                z[2 * i] = x[2 * p[i] + b]
                z[2 * i + 1] = x[2 * p[i] + 1 - b]
            l3, l4, b2 = stats(x, z, tri)
            out.append((l3, l4, b2, ix, u))
    return out


def permutations(f, seed, count):
    m = (46 - f) // 2
    rng = np.random.default_rng(seed)
    p = rng.permuted(np.tile(np.arange(m, dtype=np.int32), (count, 1)), axis=1)
    q = rng.permuted(np.tile(np.arange(f, dtype=np.int32), (count, 1)), axis=1)
    if seed >= 463020:
        levels = np.asarray([v.bit_count() for v in labels(f)[: 2 * m : 2]])
        groups = levels <= 2 if seed < 463030 else levels == 1
        for mask in (groups, ~groups):
            ids = np.nonzero(mask)[0].astype(np.int32)
            p[:, ids] = rng.permuted(np.tile(ids, (count, 1)), axis=1)
    return p, q


def sample(f, seed, count=55000):
    T, F, x = table(f)
    p, q = permutations(f, seed, count)
    tri = np.array(
        [(i, j, k) for i, j, k in combinations(range(46), 3) if x[i] ^ x[j] ^ x[k] == 0], np.int32
    )
    assert len(tri) == 246
    records = meet(T, F, x, p, q, tri)
    return records, p, q


def make(row, p, q, f, seed, count):
    l3, l4, b, ix, word = row
    a = p[ix].tolist()
    c = q[ix].tolist()
    x, z = columns(f, a, c, word)
    assert all(
        sum((u >> i) & (v >> j) & 1 for u, v in zip(x, z)) % 2 == 0
        for i in range(6)
        for j in range(6)
    )
    return dict(
        l3=l3,
        l4=l4,
        b2=b,
        permutation=a,
        fixed_order=c,
        fixed=f,
        design=f,
        sample=ix,
        word=word,
        x=x,
        z=z,
        stream=seed,
        draws=count,
    )
