"""Rank the rotation-equivariant maps by two-error syndrome coverage."""

import json
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path

from orbits import labels, old, orbit, reduction, reps, triples

HERE = Path(__file__).resolve().parent

# Loading up to two Pauli errors exhausts all syndromes on either axis.
# A pair of nonzero labels in A x A comes from an XZ pair or a Y.
# A label outside A on just one side may require an XY or ZY pair.
# A syndrome that still has no representative at weight <=2 needs a YY pair.
universe = set(range(32))
holes = universe - {0} - set(labels)
base = 63 + 25 * 25 + 2 * sum(x ^ u in labels for x in labels for u in holes)
assert base == 928
flags = [[(u in holes and (u ^ a) in holes) for u in range(32)] for a in range(32)]
pairs = list(combinations(labels, 2))


def coverage(p):
    inv = [0] * 32
    for a in labels:
        inv[p[a]] = a
    extra = set()
    for x, y in pairs:
        a, b = x ^ y, p[x] ^ p[y]
        if a in holes and b in holes or flags[inv[b]][a] or flags[p[a]][b]:
            extra.add((a, b))
    return base + len(extra)


def direct(p):
    # XOR of two single-error syndromes includes the identity (same letter)
    # and every single (two distinct letters on one site). This gives exactly
    # the full set of syndromes achievable with weight at most two.
    singles = [syn for x in labels for syn in (x, p[x] << 5, x | (p[x] << 5))]
    return len({a ^ b for i, a in enumerate(singles) for b in singles[i:]})


def sweep():
    hist = Counter()
    sparse = {}
    base_pairs = [(x, y) for x, y in pairs if not (x & y)]
    best = 0
    winners = []
    for order in permutations(reps):
        parts = [[(reduction(a, b), b) for b in orbit[r]] for a, r in zip(reps, order)]
        for (u, a), (v, b), (w, c), (y, d), (z, e) in product(*parts):
            if u ^ v ^ w ^ y ^ z:
                continue
            p = [0] * 32
            images = a, b, c, d, e
            for r, t in zip(reps, images):
                for x, s in zip(orbit[r], orbit[t]):
                    p[x] = s
            if any(p[x] ^ p[y] == p[z] for x, y, z in triples):
                continue
            score = coverage(p)
            assert score == direct(p)
            hist[score] += 1
            common = len(pairs) - sum(not (p[x] & p[y]) for x, y in base_pairs)
            if score not in sparse or common < sparse[score]["pairs"]:
                sparse[score] = {
                    "images": images,
                    "labels": [p[x] for x in labels],
                    "pairs": common,
                }
            if score > best:
                winners = []
                best = score
            if score == best:
                winners.append(
                    {
                        "images": images,
                        "labels": [p[x] for x in labels],
                        "changes": sum(p[x] != old[x] for x in labels),
                    }
                )
    winners.sort(key=lambda x: x["changes"])
    assert sum(hist.values()) == 7440 and coverage(old) == 944
    result = {
        "histogram": dict(sorted(hist.items())),
        "best_coverage": best,
        "best_maps": winners,
        "fewest_pairs": dict(sorted(sparse.items())),
    }
    (HERE.parent / "evidence/rank.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(sorted(hist.items()), best, len(winners), winners[:2])


if __name__ == "__main__":
    sweep()
