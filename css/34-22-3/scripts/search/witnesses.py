"""Recreate six auxiliary matchings with a 4+4 block XOR join.

Split a shuffled list into eight blocks of four and one block of two.
Each permutation has a 36-bit contribution to the cross parity matrix.
Join matching sums from the first four blocks and the remaining blocks.
Use the archived selected matching for weight 156, replayed by replay.py.
"""

from pathlib import Path
import json
import numpy as np
from itertools import combinations, permutations
from numba import njit
from classes import enumerate_sets

F = Path(__file__).resolve().parents[2] / "data"


def read(n):
    return json.loads((F / (n + ".json")).read_bytes())


P = np.asarray(list(permutations(range(4))), np.int64)


@njit
def block(a, b):
    v = 0
    for j in range(6):
        if (a >> j) & 1:
            v ^= b << (6 * j)
    return v


@njit
def match(x, z, P):
    V = np.empty((8, 24), np.int64)
    for i in range(8):
        for j in range(24):
            m = 0
            for k in range(4):
                m ^= block(x[4 * i + k], z[4 * i + P[j, k]])
            V[i, j] = m
    N = 24**4
    M = (1 << 20) - 1
    head = np.full(M + 1, -1, np.int32)
    nxt = np.empty(N, np.int32)
    keys = np.empty(N, np.int64)
    out = []
    for i in range(N):
        v = V[0, i % 24] ^ V[1, (i // 24) % 24] ^ V[2, (i // 576) % 24] ^ V[3, i // 13824]
        h = (v ^ (v >> 20)) & M
        nxt[i] = head[h]
        head[h] = i
        keys[i] = v
    for rev in range(2):
        f = block(x[32], z[32 + rev]) ^ block(x[33], z[33 - rev])
        for i in range(N):
            v = V[4, i % 24] ^ V[5, (i // 24) % 24] ^ V[6, (i // 576) % 24] ^ V[7, i // 13824] ^ f
            j = head[(v ^ (v >> 20)) & M]
            while j >= 0:
                if keys[j] == v:
                    out.append((j, i, rev))
                j = nxt[j]
    return out


def find(w, winners):
    sets = {75 + c: s for a, c, t, s in winners}
    counts = {75 + c: t for a, c, t, s in winners}
    n, u, v = min((counts[u] + counts[w - u], u, w - u) for u in sets if w - u in sets)
    rng = np.random.default_rng(342300 + w)
    for i in range(40):
        x = rng.permutation(sets[u])
        z = rng.permutation(sets[v])
        T = [t for t in combinations(range(34), 3) if not (x[t[0]] ^ x[t[1]] ^ x[t[2]])]
        for a, b, c in match(x, z, P):
            zz = [
                int(z[16 * h + 4 * m + p])
                for h, t in enumerate([a, b])
                for m in range(4)
                for p in P[(t // 24**m) % 24]
            ] + [int(z[32 + c]), int(z[33 - c])]
            if all(zz[r] ^ zz[s] ^ zz[t] for r, s, t in T):
                print(w, n, u, v, i, flush=True)
                return dict(weight=w, l3=n, x=x.tolist(), z=zz)
    raise ValueError(w)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    _, winners = enumerate_sets()
    rows = [find(w, winners) for w in range(150, 156)]
    o = read("selected")
    rows.append(dict(weight=156, l3=196, x=o["x"], z=o["z"]))
    assert rows == read("tradeoffs")
    print("All seven tradeoff witnesses reconstructed.")
