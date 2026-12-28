"""Finite search over both minimizing label sets, modulo relabelings.
Dependencies: Python 3.10+, NumPy and Numba. Single threaded.
"""

from itertools import combinations, permutations
import numpy as np
from numba import njit

LABELS = (1, 2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 18, 20, 22, 24, 26, 28)
N = len(LABELS)


def xor_at(group):
    out = 0
    for i in group:
        out ^= LABELS[i]
    return out


def bitmask(group):
    return sum(1 << i for i in group)


def symmetries():
    result = []
    for a in permutations([1, 2, 3]):
        for b in permutations([0, 4]):
            p = (b[0],) + a + (b[1],)
            result.append(
                [LABELS.index(sum(((v >> j) & 1) << k for j, k in enumerate(p))) for v in LABELS]
            )
    return result


def partitions():
    sym = symmetries()
    groups = [(bitmask(c), c) for c in combinations(range(N), 7) if xor_at(c) == 0]
    for a, (um, u) in enumerate(groups):
        for vm, v in groups[a + 1 :]:
            if um & vm:
                continue
            c = tuple(i for i in range(N) if not (um | vm) >> i & 1)
            if any(tuple(sorted(p[i] for i in c)) < c for p in sym):
                continue
            yield c + u + v


@njit
def measure(x, z):
    counts = np.zeros(1024, np.int16)
    singles = np.empty((17, 3), np.int32)
    for i in range(17):
        singles[i, 0] = x[i]
        singles[i, 1] = z[i] << 5
        singles[i, 2] = x[i] ^ (z[i] << 5)
    for i in range(17):
        for j in range(i):
            for a in range(3):
                for b in range(3):
                    counts[singles[i, a] ^ singles[j, b]] += 1
    covered = 0
    pairs = 0
    for n in counts:
        if n:
            covered += 1
        pairs += n * (n - 1) // 2
    for i in range(17):
        for j in range(3):
            if counts[singles[i, j]]:
                covered -= 1
    assert pairs % 3 == 0
    return pairs // 3 - 72, covered


@njit
def key(x, sites, perm, start):
    k = 0
    for j in range(7):
        t = perm[j]
        a = x[sites[start + j]]
        for b in range(3):
            if t >> b & 1:
                k ^= a << (5 * b)
    return k


@njit
def classify(x, parts, perms, triples):
    result = np.zeros((450, 900), np.int64)
    solutions = np.zeros((1300000, 19), np.int16)
    count = 0
    total = 0
    z = np.zeros(17, np.int32)
    head = np.full(1 << 15, -1, np.int32)
    prev = np.empty(len(perms), np.int32)
    for s in parts:
        head[:] = -1
        for a in range(3):
            z[s[a]] = 2 << a
        target = x[s[0]] ^ (x[s[1]] << 5) ^ (x[s[2]] << 10)
        for i, perm in enumerate(perms):
            k = key(x, s, perm, 3)
            prev[i] = head[k]
            head[k] = i
        for q in perms:
            j = head[target ^ key(x, s, q, 10)]
            while j >= 0:
                for m in range(7):
                    z[s[3 + m]] = 1 + 2 * perms[j, m]
                    z[s[10 + m]] = 16 + 2 * q[m]
                total += 1
                j = prev[j]
                bad = False
                for t in triples:
                    if z[t[0]] ^ z[t[1]] ^ z[t[2]] == 0:
                        bad = True
                        break
                if bad:
                    continue
                four, co = measure(x, z)
                assert 0 < four < 450 and 0 < co < 900
                result[four, co] += 1
                assert count < len(solutions)
                solutions[count, 0] = four
                solutions[count, 1] = co
                solutions[count, 2:] = z
                count += 1
    return total, result, solutions[:count].copy()


def classify_all():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    x = np.array(LABELS, dtype=np.int32)
    parts = np.array(list(partitions()), dtype=np.int32)
    perms = np.array(list(permutations(range(7))), dtype=np.int32)
    tri = np.array([c for c in combinations(range(N), 3) if not xor_at(c)], dtype=np.int32)
    print("partitions", len(parts), "triples", len(tri), flush=True)
    total, result, solutions = classify(x, parts, perms, tri)
    print("commuting", total, "disjoint", len(solutions))
    print("L4, count, best doubles, multiplicity")
    for i in np.flatnonzero(result.sum(axis=1)):
        j = np.flatnonzero(result[i])[-1]
        print(i, int(result[i].sum()), j, result[i, j])
    print("doubles maximum", np.flatnonzero(result.sum(axis=0))[-1])
    assert len(parts) == 174 and len(tri) == 18
    assert total == 169472 and len(solutions) == 98770
    assert not result[:228].any() and result[228].sum() == 484
    assert result[228, 713] == 4 and not result[:, 714:].any() and result[:, 713].sum() == 4
    return solutions


if __name__ == "__main__":
    classify_all()
