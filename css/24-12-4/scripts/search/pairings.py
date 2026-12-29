"""Reconstruct the column pairings used in the [[24,12,4]] layout search.

orders() starts with the first completion and the 62 low-overlap completions
in starts.json. The fields are the zero-based trial within a batch, the number
of unit-to-unit matches (shared), the common quartet count (I) and the ordered
Z column labels (Z). orders(full=True) also repeats all seven sampling batches.
Both modes run three switch rounds with common quartet limits 3, 3 and 0.
Only NumPy and Numba are required. All loops run serially.
"""

from collections import Counter
from itertools import combinations, permutations
import json
from pathlib import Path

import numpy as np
from numba import njit


STARTS = Path(__file__).with_name("starts.json")


def seed_labels() -> list[int]:
    """Use the six units and all triples except the complementary pair 7, 56."""
    return [v for v in range(64) if v.bit_count() in (1, 3) and v not in (7, 56)]


def factors(x):
    groups = []
    for diff in range(1, 64):
        group = [(i, j) for i, j in combinations(range(24), 2) if x[i] ^ x[j] == diff]
        if group:
            groups.append(group + [(-1, -1)] * (12 - len(group)))
    quads = [
        (a, b, c, d) for a, b, c, d in combinations(range(24), 4) if x[a] ^ x[b] ^ x[c] ^ x[d] == 0
    ]
    triples = sorted({t for q in quads for t in combinations(q, 3)})
    assert len(groups) == 31 and len(quads) == 366 and len(triples) == 1464
    return np.asarray(groups, np.int32), np.asarray(quads, np.int32), triples


@njit
def sample(x, order, shared, splits, perms, quads):
    """Meet in the middle after fixing twelve assignments for each trial."""
    np.random.seed(241200 + shared)
    # Pack the leading 5 x 5 block of x_i z_i^T in one integer. Odd column
    # parity and even row weights determine the remaining entries of the sum.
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
    z = np.empty(24, np.int32)
    result = np.empty((128, 26), np.int32)
    kept = 0
    total = 0
    for trial in range(1200):
        p = order.copy()
        q = order.copy()
        for side in (p, q):
            np.random.shuffle(side[:6])
            np.random.shuffle(side[6:])
        for k in range(6 - shared):
            q[6 + k], q[shared + k] = q[shared + k], q[6 + k]
        need = 0
        for k in range(12):
            i = p[k]
            z[i] = x[q[k]]
            need ^= tab[x[i], z[i]]
        # For each 6+6 split of the remaining X positions, match two ordered
        # lists of 6! assignments. Keep the linked-list traversal order.
        for split in splits:
            for h in range(2):
                for i in range(6):
                    for j in range(6):
                        sides[h, i, j] = tab[x[p[12 + split[h, j]]], x[q[12 + 6 * h + i]]]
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
                                z[p[12 + dest]] = x[q[12 + 6 * h + i]]
                        common = 0
                        for a, b, u, v in quads:
                            if z[a] ^ z[b] ^ z[u] ^ z[v] == 0:
                                common += 1
                        if (shared == 6 and total == 0) or common <= 3:
                            if kept == len(result):
                                raise RuntimeError("Increase the retained-pairing buffer")
                            result[kept, 0] = trial
                            result[kept, 1] = common
                            result[kept, 2:] = z
                            kept += 1
                        total += 1
                    j = links[j]
    return total, result[:kept].copy()


def regenerate(x, quads):
    order = np.asarray(sorted(range(24), key=lambda i: x[i].bit_count()), np.int32)
    splits = np.asarray(
        [(p, sorted(set(range(12)) - set(p))) for p in combinations(range(12), 6)],
        np.int32,
    )
    perms = np.asarray(list(permutations(range(6))), np.int32)
    expected = (17504, 16649, 15992, 17245, 17100, 16932, 16057)
    starts = []
    for shared, count in zip(range(6, -1, -1), expected):
        total, rows = sample(np.asarray(x, np.int32), order, shared, splits, perms, quads)
        assert total == count, (shared, total)
        print(f"Shared units {shared}, commuting completions {total}", flush=True)
        for trial, common, *z in rows.tolist():
            starts.append(dict(trial=trial, shared=shared, I=common, Z=z))
    return starts


def check_pair(x, z, quads, common):
    assert sorted(z) == x
    assert sum(z[a] ^ z[b] ^ z[c] ^ z[d] == 0 for a, b, c, d in quads) == common
    for i in range(6):
        for j in range(6):
            assert sum((a >> i) & (b >> j) & 1 for a, b in zip(x, z)) % 2 == 0


@njit
def sweep(current, groups, quads, limit):
    """Visit subsets of equal-X-difference pairs in Gray code order."""
    out = np.empty((1000 + len(current) * 64, 25), np.int32)
    n = 0
    v = np.empty(24, np.int32)
    for z in current:
        for group in groups:
            m = 0
            while m < 12 and group[m, 0] >= 0:
                m += 1
            previous = 0
            inc = 0
            v[:] = z
            for t in range(1, 1 << m):
                gray = t ^ (t >> 1)
                flip = gray ^ previous
                i = 0
                while flip > 1:
                    flip >>= 1
                    i += 1
                previous = gray
                a, b = group[i]
                # The pairs are disjoint. Commutation holds after the swaps
                # exactly when the selected Z differences sum to zero.
                inc ^= z[a] ^ z[b]
                v[a], v[b] = v[b], v[a]
                if inc:
                    continue
                common = 0
                for a, b, c, d in quads:
                    if v[a] ^ v[b] ^ v[c] ^ v[d] == 0:
                        common += 1
                        if common > limit:
                            break
                if common <= limit:
                    if n == len(out):
                        raise RuntimeError("Increase the switch buffer")
                    out[n, 0] = common
                    out[n, 1:] = v
                    n += 1
    return out[:n].copy()


def switch_rounds(starts, groups, quads):
    by_z = {tuple(row["Z"]): row["I"] for row in starts if row["I"] <= 3}
    assert Counter(by_z.values()) == {1: 4, 2: 6, 3: 52}
    layer = list(by_z)
    expected = (
        (3, 1983, {1: 107, 2: 297, 3: 1641}),
        (3, 31325, {0: 17, 1: 1334, 2: 5842, 3: 26177}),
        (0, 511, {0: 528, 1: 1334, 2: 5842, 3: 26177}),
    )
    for depth, (limit, count, histogram) in enumerate(expected, 1):
        new = []
        for begin in range(0, len(layer), 250):
            batch = np.asarray(layer[begin : begin + 250], np.int32)
            for row in sweep(batch, groups, quads, limit):
                z = tuple(map(int, row[1:]))
                if z not in by_z:
                    by_z[z] = int(row[0])
                    new.append(z)
        assert len(new) == count and Counter(by_z.values()) == histogram
        print(f"Switch round {depth}, I <= {limit}, new orders {len(new)}", flush=True)
        layer = new
    return [list(z) for z, common in by_z.items() if common == 0]


def orders(full=False):
    """Return the first Z order, four I=1 starts, and sorted (0, L5, Z) triples."""
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    x = seed_labels()
    groups, quads, triples = factors(x)
    starts = json.loads(STARTS.read_bytes())
    if full:
        generated = regenerate(x, quads)
        assert generated == starts, "Sampling differs from starts.json"
        starts = generated
    assert len(starts) == 63 and starts[0]["I"] > 3 and starts[0]["shared"] == 6
    for row in starts:
        z = row["Z"]
        assert 0 <= row["trial"] < 1200
        assert row["shared"] == sum(a.bit_count() == b.bit_count() == 1 for a, b in zip(x, z))
        check_pair(x, z, quads, row["I"])
    first = starts[0]["Z"]
    one = [row["Z"] for row in starts if row["I"] == 1]
    labels = set(x)
    ranked = []
    for z in switch_rounds(starts, groups, quads):
        check_pair(x, z, quads, 0)
        # With I=0 the two completions of every common triple differ.
        l5 = sum((z[a] ^ z[b] ^ z[c]) in labels for a, b, c in triples)
        ranked.append((0, l5, z))
    assert Counter(l5 for _, l5, _ in ranked) == {1056: 491, 1064: 37}
    print("Disjoint orders 528, L5=1056 for 491 and L5=1064 for 37", flush=True)
    return first, one, sorted(ranked)
