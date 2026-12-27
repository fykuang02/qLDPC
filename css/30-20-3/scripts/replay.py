"""Replay two fixed-site optimization runs with NumPy and Numba."""

import json
from pathlib import Path

import numpy as np
from numba import njit

F = Path(__file__).resolve().parents[1] / "data"
X = list(range(1, 31))


@njit
def quality(a, near, far):
    """Charge 10 per forbidden edge and one per excess support component."""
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
    return t * 10 + c


def prep(file):
    """Pack X labels by site and build the near and forbidden edge masks."""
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
def evaluate(a, t, iteration, cfg, lim):
    # The 15 binary outer products, kept as a triangular basis, track the
    # contribution of each switch to the product HX HZ^T.
    basis = np.zeros(25, np.int64)
    labels = np.zeros(25, np.int64)
    free = np.zeros(15, np.int64)
    nfree = 0
    for i in range(15):
        u = a[2 * i] ^ a[2 * i + 1]
        v = 0
        for j in range(5):
            if u >> j & 1:
                v |= u << (5 * j)
        w = 1 << i
        for j in range(25):
            if v >> j & 1:
                if basis[j] == 0:
                    basis[j] = v
                    labels[j] = w
                    break
                v ^= basis[j]
                w ^= labels[j]
        if v == 0:
            free[nfree] = w
            nfree += 1
    target = (1 << 25) - 1
    mask = 0
    for j in range(25):
        if target >> j & 1:
            target ^= basis[j]
            mask ^= labels[j]
    if target:
        return
    ix = np.full(32, -1, np.int64)
    for i in range(30):
        ix[a[i]] = i
    # Gray code changes exactly one free switch vector per step.
    for k in range(1 << nfree):
        if k:
            h = 0
            while not (k >> h & 1):
                h += 1
            mask ^= free[h]
        b = a.copy()
        for i in range(15):
            if mask >> i & 1:
                b[2 * i], b[2 * i + 1] = a[2 * i + 1], a[2 * i]
        # The only potentially missing syndrome is (31,31).
        if not any_complement(a, b, ix):
            continue
        common = 0
        for i in range(30):
            for h in range(i):
                m = ix[a[i] ^ a[h]]
                if m > i and b[i] ^ b[h] == b[m]:
                    common += 1
            if common > 0:
                break
        if common != 0:
            continue
        # For each syndrome count unordered pairs of double errors.
        # Six such pairs per logical triple, three per weight-four logical.
        total = 0
        counts = np.zeros(1024, np.int64)
        for i in range(30):
            for h in range(i):
                for xp in (a[i], b[i] << 5, a[i] ^ (b[i] << 5)):
                    for zq in (a[h], b[h] << 5, a[h] ^ (b[h] << 5)):
                        syn = xp ^ zq
                        total += counts[syn]
                        counts[syn] += 1
        four = (total - 6 * 280) // 3
        if four >= lim[t]:
            continue
        lim[t] = four
        cfg[t, :30], cfg[t, 30:60], cfg[t, 60], cfg[t, 61] = a, b, mask, iteration


@njit
def any_complement(a, b, ix):
    for i in range(30):
        if b[i] ^ b[ix[31 ^ a[i]]] == 31:
            return True
    return False


@njit
def counter(a, near, far, seed, steps):
    """Anneal the assignment, testing switches on promising placements."""
    np.random.seed(seed)
    cfg = np.zeros((3, 62), np.int64)
    lim = np.full(3, 10000, np.int64)
    best = quality(a, near, far)
    cur = best
    g = a.copy()
    for ii in range(steps):
        if ii % 320 == 0:
            a = g.copy()
            cur = best
        j = np.random.randint(0, 30)
        k = np.random.randint(0, 30)
        a[j], a[k] = a[k], a[j]
        t = quality(a, near, far)
        if t <= 2 and j != k:
            if t < best:
                best = t
                g = a.copy()
            if (ii % 3) == 1:
                last = lim[t]
                evaluate(a, t, ii, cfg, lim)
                if lim[t] < last and t == best:
                    g = a.copy()
        if t <= cur or np.random.random() < np.exp((cur - t) / (0.07 + 2.2 * (1 - ii % 320 / 320) ** 2)):
            cur = t
        else:
            a[j], a[k] = a[k], a[j]
    return lim, cfg


def reproduce(name, seed, route, expected_four, index):
    expected = json.loads((F / (name + ".json")).read_bytes())
    assert expected["seed"] == seed and expected["iteration"] == index
    a, near, far, p = prep(expected["source"])
    scores, results = counter(a.copy(), near, far, seed, 300000)
    assert scores[route] == expected_four
    row = results[route]
    assert row[61] == index
    order = row[:30].argsort()
    assert row[order].tolist() == expected["x"]
    assert row[order + 30].tolist() == expected["z"]
    assert p[order // 2].tolist() == expected["coordinates"]
    print(f"{name} seed {seed}, proposal {index}, L4={scores[route]}: labels and positions match.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please keep assertions enabled.")
    reproduce("selected", 0, 2, 2615, 52789)
    reproduce("connected", 1, 0, 2599, 11236)
