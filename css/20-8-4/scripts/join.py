"""Five plus five meet in the middle search for commuting checks."""

from itertools import combinations, permutations
import numpy as np
from numba import njit
from labels import sets


@njit
def search(labels, ns, seed, sub, pm, quartets, order, shared):
    np.random.seed(seed)
    ans = np.zeros((2 * ns + 100, 25), dtype=np.int64)
    cnt = 0
    # Pack the low five by five outer product into one integer.
    # The omitted six-bit parity constraints hold automatically.
    tab = np.zeros((64, 64), np.int64)
    for i in range(64):
        for k in range(64):
            for j in range(5):
                if k >> j & 1:
                    tab[i, k] ^= (i & 31) << (5 * j)
    heads = np.empty(1024, np.int32)
    links = np.empty(120, np.int32)
    words = np.empty(120, np.int64)
    sides = np.zeros((2, 5, 5), np.int64)
    z = np.empty(20, np.int32)
    for t in range(ns):
        a = np.random.randint(1, 4)
        b = np.random.randint(1, 4)
        x = labels[a]
        y = labels[b]
        p = order[a].copy()
        q = order[b].copy()
        for v in (p, q):
            np.random.shuffle(v[:6])
            np.random.shuffle(v[6:])
        for k in range(6 - shared):
            q[6 + k], q[shared + k] = q[shared + k], q[6 + k]
        # Assign the first ten positions, then match two groups of five.
        need = 0
        for k in range(10):
            i = p[k]
            z[i] = y[q[k]]
            need ^= tab[x[i], z[i]]
        for r in range(len(sub)):
            for h in range(2):
                for i in range(5):
                    for j in range(5):
                        sides[h, i, j] = tab[x[p[10 + sub[r, h, j]]], y[q[10 + 5 * h + i]]]
            heads[:] = -1
            for m in range(120):
                c = need
                for i in range(5):
                    c ^= sides[0, i, pm[m, i]]
                key = ((c * 2654435761) >> 15) & 1023
                links[m] = heads[key]
                heads[key] = m
                words[m] = c
            for m in range(120):
                c = 0
                for i in range(5):
                    c ^= sides[1, i, pm[m, i]]
                j = heads[((c * 2654435761) >> 15) & 1023]
                while j >= 0:
                    if words[j] == c:
                        for h in range(2):
                            for i in range(5):
                                z[p[10 + sub[r, h, pm[j if h == 0 else m, i]]]] = y[
                                    q[10 + 5 * h + i]
                                ]
                        overlap = 0
                        for f in quartets[a]:
                            if z[f[0]] ^ z[f[1]] ^ z[f[2]] ^ z[f[3]] == 0:
                                overlap += 1
                        ans[cnt, 0] = t
                        ans[cnt, 1] = a
                        ans[cnt, 2] = b
                        ans[cnt, 3] = overlap
                        ans[cnt, 4] = shared
                        ans[cnt, 5:] = z
                        cnt += 1
                        if cnt == len(ans):
                            raise RuntimeError("Increase the match buffer")
                    j = links[j]
    return ans[:cnt].copy()


def generate(ns, seed, shared):
    labels = np.asarray(sets()[0], np.int32)
    order = np.asarray(
        [sorted(range(20), key=lambda i: int(x[i]).bit_count()) for x in labels], np.int32
    )
    sub = np.asarray(
        [(list(p), sorted(set(range(10)) - set(p))) for p in combinations(range(10), 5)], np.int32
    )
    pm = np.asarray(list(permutations(range(5))), np.int32)
    # Only representatives 1, 2, 3 enter the search. Index zero is unused.
    families = [
        [c for c in combinations(range(20), 4) if not int(x[c[0]] ^ x[c[1]] ^ x[c[2]] ^ x[c[3]])]
        for x in labels
    ]
    assert list(map(len, families)) == [169, 165, 165, 165]
    quartets = np.asarray([families[1], *families[1:]], np.int32)
    return search(labels, ns, seed, sub, pm, quartets, order, shared)
