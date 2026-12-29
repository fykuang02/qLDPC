"""Reconstruct the sampled pairings and two rounds of equal-difference switches."""

from itertools import combinations, permutations

import numpy as np
from numba import njit


def seed_labels():
    """Take the first admissible set in lexicographic order of omitted triples."""
    units = [1 << bit for bit in range(6)]
    triples = [v for v in range(64) if v.bit_count() == 3]
    for omitted in combinations(triples, 4):
        degree = [sum(bool(v & bit) for v in omitted) for bit in units]
        if sorted(degree) == [1, 1, 1, 3, 3, 3]:
            return sorted(units + [v for v in triples if v not in omitted])
    raise RuntimeError("No admissible seed")


def quartets(x):
    return [
        (a, b, c, d) for a, b, c, d in combinations(range(22), 4) if x[a] ^ x[b] ^ x[c] ^ x[d] == 0
    ]


@njit
def sample(x, order, shared, splits, perms, quads):
    """Count all matches, retaining the first reference and the zero-overlap matches."""
    np.random.seed(221000 + shared)
    # Pack five rows by five columns of the binary outer product. Odd column
    # parity and even row weights determine the last row and column of the sum.
    tab = np.zeros((64, 64), np.int64)
    for i in range(64):
        for k in range(64):
            for j in range(5):
                if k >> j & 1:
                    tab[i, k] ^= (i & 31) << (5 * j)
    heads = np.empty(4096, np.int32)
    links = np.empty(720, np.int32)
    words = np.empty(720, np.int64)
    sides = np.empty((2, 6, 6), np.int64)
    z = np.empty(22, np.int32)
    out = np.empty((128, 25), np.int32)
    kept = 0
    total = 0
    for trial in range(2000):
        p = order.copy()
        q = order.copy()
        for v in (p, q):
            np.random.shuffle(v[:6])
            np.random.shuffle(v[6:])
        for k in range(6 - shared):
            q[6 + k], q[shared + k] = q[shared + k], q[6 + k]
        # Fix ten pairings. For every split of the remaining twelve X sites,
        # join two lists of 6! assignments by their residual outer-product sum.
        need = 0
        for k in range(10):
            i = p[k]
            z[i] = x[q[k]]
            need ^= tab[x[i], z[i]]
        for split in splits:
            for h in range(2):
                for i in range(6):
                    for j in range(6):
                        sides[h, i, j] = tab[x[p[10 + split[h, j]]], x[q[10 + 6 * h + i]]]
            heads[:] = -1
            for m in range(720):
                c = need
                for i in range(6):
                    c ^= sides[0, i, perms[m, i]]
                key = ((c * 2654435761) >> 15) & 4095
                links[m] = heads[key]
                heads[key] = m
                words[m] = c
            for m in range(720):
                c = 0
                for i in range(6):
                    c ^= sides[1, i, perms[m, i]]
                j = heads[((c * 2654435761) >> 15) & 4095]
                while j >= 0:
                    if words[j] == c:
                        for h in range(2):
                            for i in range(6):
                                dest = split[h, perms[j if h == 0 else m, i]]
                                z[p[10 + dest]] = x[q[10 + 6 * h + i]]
                        common = 0
                        for a, b, u, v in quads:
                            if z[a] ^ z[b] ^ z[u] ^ z[v] == 0:
                                common += 1
                        if (shared == 6 and total == 0) or common == 0:
                            if kept == len(out):
                                raise RuntimeError("Increase the retained-pairing buffer")
                            out[kept, 0] = trial
                            out[kept, 1] = common
                            out[kept, 2] = shared
                            out[kept, 3:] = z
                            kept += 1
                        total += 1
                    j = links[j]
    return total, out[:kept].copy()


def regenerate(x):
    order = np.asarray(sorted(range(22), key=lambda i: x[i].bit_count()), np.int32)
    splits = np.asarray(
        [(p, sorted(set(range(12)) - set(p))) for p in combinations(range(12), 6)],
        np.int32,
    )
    perms = np.asarray(list(permutations(range(6))), np.int32)
    quads = np.asarray(quartets(x), np.int32)
    result = []
    for shared, expected in zip((6, 5, 4, 3, 2), (26740, 26324, 26311, 27014, 27162)):
        total, rows = sample(np.asarray(x, np.int32), order, shared, splits, perms, quads)
        assert total == expected, (shared, total)
        print(f"Shared units {shared}, commuting assignments {total}", flush=True)
        for trial, common, matched, *z in rows.tolist():
            result.append([trial, common, matched, z])
    return result


@njit
def neighbors(z, pairs, quads):
    """Swap disjoint pairs with one X difference and zero total Z difference."""
    result = np.empty((3200, 22), np.int32)
    n = 0
    swapped = np.empty(22, np.int32)
    for indices in pairs:
        m = 0
        while m < 11 and indices[m, 0] >= 0:
            m += 1
        for mask in range(1, 1 << m):
            cross = 0
            for j in range(m):
                if (mask >> j) & 1:
                    cross ^= z[indices[j, 0]] ^ z[indices[j, 1]]
            if cross:
                continue
            swapped[:] = z
            for j in range(m):
                if (mask >> j) & 1:
                    a, b = indices[j]
                    swapped[a], swapped[b] = z[b], z[a]
            hit = False
            for a, b, c, d in quads:
                if swapped[a] ^ swapped[b] ^ swapped[c] ^ swapped[d] == 0:
                    hit = True
                    break
            if not hit:
                if n == len(result):
                    raise RuntimeError("Increase the switch buffer")
                result[n] = swapped
                n += 1
    return result[:n].copy()


def switch_rounds(x, starts):
    """Order distinct assignments by common triple count and then by Z labels."""
    groups = []
    for g in range(1, 64):
        pairs = [(a, b) for a, b in combinations(range(22), 2) if x[a] ^ x[b] == g]
        if pairs:
            groups.append(pairs + [(-1, -1)] * (11 - len(pairs)))
    groups = np.asarray(groups, np.int32)
    quads = np.asarray(quartets(x), np.int32)
    assert len(groups) == 31 and len(quads) == 252
    triples = {t for q in quads for t in combinations(q, 3)}
    labels = set(x)

    def common_triples(z):
        return sum((z[a] ^ z[b] ^ z[c]) in labels for a, b, c in triples)

    layer = [tuple(z) for _, common, _, z in starts if common == 0]
    known = set(layer)
    assert len(known) == 10
    for depth in (1, 2):
        new = []
        for lab in layer:
            for row in neighbors(np.asarray(lab, np.int32), groups, quads):
                entry = tuple(map(int, row))
                if entry not in known:
                    known.add(entry)
                    new.append(entry)
        print(f"Switch round {depth}, new assignments {len(new)}", flush=True)
        layer = new
    return sorted((common_triples(z), z) for z in known)
