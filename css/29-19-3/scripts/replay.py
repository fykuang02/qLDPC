"""Replay the selected bilayer search from the archived placement with seed 4.

Usage: python scripts/replay.py
Dependencies: NumPy and Numba. No challenge checkout or network required.
"""

import json
from pathlib import Path

import numpy as np
from numba import njit

F = Path(__file__).resolve().parents[1] / "data"


# Count forbidden site pairs and nearest-neighbor support components.
@njit
def quality(a, near, far):
    occ = np.zeros(15, np.int64)
    for i, x in enumerate(a):
        occ[i // 2] |= x
    t = 0
    c = 0
    for i in range(15):
        for j in range(i):
            if far[i, j] and occ[i] & occ[j]:
                t += 1
    for k in range(5):
        n = 0
        for i in range(15):
            if occ[i] >> k & 1:
                n |= 1 << i
        c -= 1
        while n:
            b = n & -n
            while True:
                m = b
                for i in range(15):
                    if b >> i & 1:
                        m |= near[i] & n
                if m == b:
                    break
                b = m
            n ^= b
            c += 1
    return t * 4 + c


def prep(file):
    v = json.loads((F / file).read_bytes())
    x = v["x"]
    P = np.array(v["coordinates"])
    S = v["sites"]
    a = np.array([q for j in range(15) for i, q in enumerate(x) if S[i] == j], dtype=np.int64)
    p = np.array([P[S.index(i)] for i in range(15)])
    D = np.linalg.norm(p[:, None] - p[None, :], axis=2)
    near = np.sum((D < v["spacing"] * (1 + 1e-9)) * (1 << np.arange(15)), axis=1)
    far = D > v["radius"] + 1e-9
    return a, near, far, p


@njit
def counter(a, near, far, seed, steps):
    np.random.seed(seed)
    cfg = np.zeros((3, 60), np.int64)
    lim = np.full(3, 200, np.int64)
    # The score tracks excess components on the five X supports.
    # For scores up to two, no check can span a forbidden pair of sites.
    best = quality(a, near, far)
    cur = best
    g = a.copy()
    for ii in range(steps):
        if ii % 300 == 0:
            a = g.copy()
            cur = best
        j = np.random.randint(0, 29)
        k = np.random.randint(0, 29)
        a[j], a[k] = a[k], a[j]
        t = quality(a, near, far)
        if t <= 2 and j != k and ii % 3 == 1:
            # Subsets of 14 colocated swaps whose binary outer products sum to the missing terms.
            d = np.zeros(14, np.int64)
            for pos in range(14):
                u = a[2 * pos] ^ a[2 * pos + 1]
                for b in range(5):
                    if u >> b & 1:
                        d[pos] ^= u << (5 * b)
            target = 0
            for b in range(5):
                target ^= (16 if b < 4 else 31) << (5 * b)
            terms = np.zeros(1 << 14, np.int64)
            terms[0] = target
            for pos in range(14):
                for h in range(1 << pos):
                    terms[h + (1 << pos)] = terms[h] ^ d[pos]
            for mask in range(1 << 14):
                if terms[mask]:
                    continue
                b = a.copy()
                for pos in range(14):
                    if mask >> pos & 1:
                        b[2 * pos], b[2 * pos + 1] = b[2 * pos + 1], b[2 * pos]
                ix = np.full(32, -1, np.int64)
                for pos in range(29):
                    ix[a[pos]] = pos
                common = 0
                for pos in range(29):
                    for h in range(pos):
                        m = ix[a[pos] ^ a[h]]
                        if m > pos and b[pos] ^ b[h] == b[m]:
                            common += 1
                if common >= lim[t]:
                    continue
                seen = np.zeros(1024, np.uint8)
                seen[0] = 1
                for pos in range(29):
                    for h in range(pos + 1):
                        for u in (a[pos], b[pos] << 5, a[pos] ^ (b[pos] << 5)):
                            seen[u] = 1
                            if h != pos:
                                for v in (a[h], b[h] << 5, a[h] ^ (b[h] << 5)):
                                    seen[u ^ v] = 1
                if seen.sum() != 1024:
                    continue
                lim[t] = common
                cfg[t, :29] = a
                cfg[t, 29:58] = b
                cfg[t, 58] = mask
                cfg[t, 59] = ii
                if t <= best:
                    g = a.copy()
                    best = t
        if t <= cur or np.random.random() < np.exp((cur - t) / (0.08 + 1.6 * (1 - ii % 300 / 300) ** 2)):
            cur = t
        else:
            a[j], a[k] = a[k], a[j]
    return lim, cfg


def main():
    a, near, far, p = prep("wirebest24.json")
    counts, records = counter(a.copy(), near, far, 4, 400000)
    assert counts[2] == 6
    result = records[2]
    order = result[:29].argsort()
    expected = json.loads((F / "selected.json").read_bytes())
    assert result[order].tolist() == expected["x"]
    assert result[order + 29].tolist() == expected["z"]
    assert p[order // 2].tolist() == expected["coordinates"]
    assert result[59] == expected["iteration"] == 216079
    print("Reproduced both label sets and all coordinates at proposal 216079.")


if __name__ == "__main__":
    main()
