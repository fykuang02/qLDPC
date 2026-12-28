"""Finite search over both minimizing label sets, modulo relabelings.
Dependencies: Python 3.10+, NumPy and Numba. Single threaded.
"""

from itertools import combinations, permutations
import numpy as np
from numba import njit

LABELS = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 16, 17, 18, 20, 25, 26, 28)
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
    for a in permutations([0, 1, 2]):
        for b in permutations([3, 4]):
            p = a + b
            result.append(
                [LABELS.index(sum(((v >> j) & 1) << k for j, k in enumerate(p))) for v in LABELS]
            )
    return result


def partitions():
    perm = symmetries()
    groups = [[] for _ in range(32)]
    for u in combinations(range(N), 4):
        groups[xor_at(u)].append((bitmask(u), u))
    full = (1 << N) - 1
    for c in combinations(range(N), 3):
        if any(tuple(sorted(p[i] for i in c)) < c for p in perm):
            continue
        cm = bitmask(c)
        wanted = groups[xor_at(c)]
        for um, u in wanted:
            if cm & um:
                continue
            for vm, v in wanted:
                if um >= vm or vm & (cm | um):
                    continue
                wm = full ^ (cm | um | vm)
                w = tuple(i for i in range(N) if wm >> i & 1)
                yield c + u + v + w


@njit
def measure(x, z):
    counts = np.zeros(1024, np.int16)
    singles = np.empty((18, 3), np.int32)
    for i in range(18):
        singles[i, 0] = x[i]
        singles[i, 1] = z[i] << 5
        singles[i, 2] = x[i] ^ (z[i] << 5)
    for i in range(18):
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
    for i in range(18):
        for j in range(3):
            if counts[singles[i, j]]:
                covered -= 1
    assert pairs % 3 == 0
    return pairs // 3 - 112, covered


@njit
def classify(x, parts, p4, w4, pop, triples):
    result = np.zeros((420, 780), np.int64)
    solutions = np.zeros((2000000, 20), np.int16)
    count = 0
    total = 0
    z = np.zeros(18, np.int32)
    lookup = np.empty((32, 35), np.int32)
    lengths = np.zeros(32, np.int32)
    for s in parts:
        lengths[:] = 0
        for m in w4:
            y = 0
            for j in range(7):
                if m >> j & 1:
                    y ^= x[s[11 + j]]
            lookup[y, lengths[y]] = m
            lengths[y] += 1
        z[s[0]] = 25
        z[s[1]] = 26
        z[s[2]] = 28
        for pu in p4:
            for pv in p4:
                h0 = x[s[0]] ^ x[s[3 + pu[0]]] ^ x[s[7 + pv[0]]]
                h1 = x[s[1]] ^ x[s[3 + pu[1]]] ^ x[s[7 + pv[1]]]
                h2 = x[s[2]] ^ x[s[3 + pu[2]]] ^ x[s[7 + pv[2]]]
                if lengths[h0] * lengths[h1] * lengths[h2] == 0:
                    continue
                for j in range(4):
                    bit = (1 << j) if j < 3 else 0
                    z[s[3 + pu[j]]] = 8 | bit
                    z[s[7 + pv[j]]] = 16 | bit
                for a in range(lengths[h0]):
                    ma = lookup[h0, a]
                    for b in range(lengths[h1]):
                        mb = lookup[h1, b]
                        if pop[ma & mb] != 2:
                            continue
                        for c in range(lengths[h2]):
                            mc = lookup[h2, c]
                            if pop[ma & mc] != 2 or pop[mb & mc] != 2 or pop[ma & mb & mc] != 1:
                                continue
                            for j in range(7):
                                z[s[11 + j]] = (
                                    ((ma >> j) & 1) + 2 * ((mb >> j) & 1) + 4 * ((mc >> j) & 1)
                                )
                            total += 1
                            bad = False
                            for t in triples:
                                if z[t[0]] ^ z[t[1]] ^ z[t[2]] == 0:
                                    bad = True
                                    break
                            if bad:
                                continue
                            four, co = measure(x, z)
                            assert 268 <= four < 420 and 0 < co < 780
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
    p4 = np.array(list(permutations(range(4))), dtype=np.int32)
    w4 = np.array([bitmask(c) for c in combinations(range(7), 4)], dtype=np.int32)
    pop = np.array([i.bit_count() for i in range(128)], dtype=np.int32)
    triples = np.array([c for c in combinations(range(18), 3) if not xor_at(c)], dtype=np.int32)
    print("Partitions", len(parts), "triples", len(triples), flush=True)
    total, result, solutions = classify(x, parts, p4, w4, pop, triples)
    print("Commuting", total, "disjoint", len(solutions))
    print("L4, count, best doubles, multiplicity")
    for i in np.flatnonzero(result.sum(axis=1)):
        j = np.flatnonzero(result[i])[-1]
        print(i, int(result[i].sum()), j, result[i, j])
    print("doubles maximum", np.flatnonzero(result.sum(axis=0))[-1])
    assert len(parts) == 27491 and total == 2351360 and len(solutions) == 1261500
    assert not result[:278].any() and result[278].sum() == 19
    assert result[278, 684] == 3 and not result[278, 685:].any()
    assert result[280, 688] == 4 and not result[:, 689:].any()
    assert result[:, 688].sum() == 4
    return solutions


if __name__ == "__main__":
    classify_all()
