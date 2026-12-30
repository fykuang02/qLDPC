"""Exact success counts under a fixed minimum-weight recovery and ideal syndrome readout."""

from itertools import combinations, product
from math import comb
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N = 45


def span(cols):
    return [sum(((a & v).bit_count() % 2) << i for i, a in enumerate(cols)) for v in range(64)]


def study(name):
    doc = json.loads((ROOT / "data" / f"{name}.json").read_bytes())
    x, z = doc["x"], doc["z"]
    # Enumerate supports in increasing weight and lexicographic order.
    # The letter order on each support is X, Y, Z.
    letters = [
        [(b << 6, 1 << i, 0), (a | (b << 6), 1 << i, 1 << i), (a, 0, 1 << i)]
        for i, (a, b) in enumerate(zip(x, z))
    ]
    leaders = {}
    for w in range(6):
        if len(leaders) == 4096:
            break
        for sites in combinations(range(N), w):
            for word in product(*(letters[i] for i in sites)):
                s = u = v = 0
                for check, a, b in word:
                    s ^= check
                    u ^= a
                    v ^= b
                leaders.setdefault(s, (u, v))
    assert len(leaders) == 4096
    # Each successful error is exactly the leader times a stabilizer.
    # Distinct syndromes give disjoint sets.
    group = list(product(span(x), span(z)))
    assert len(set(group)) == 4096
    hist = [0] * (N + 1)
    for u, v in leaders.values():
        for a, b in group:
            hist[((a ^ u) | (b ^ v)).bit_count()] += 1
    assert sum(hist) == 2**24
    assert all(h <= comb(N, w) * 3**w for w, h in enumerate(hist))
    return hist, leaders


NAMES = [
    "initial",
    "connected",
    "recovery",
    "dense",
    "outer",
    "compact",
    "edges",
    "before",
    "precision",
    "selected",
]


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    tables = json.loads((ROOT / "data/decoder-tables.json").read_bytes())
    assert set(tables) == set(NAMES)
    for name in NAMES:
        hist, leaders = study(name)
        assert hist == tables[name]["successful_by_weight"]
        assert [list(leaders[i]) for i in range(4096)] == tables[name]["leaders"]
        assert hist[:3] == [
            1,
            135,
            json.loads((ROOT / "data" / (name + ".json")).read_bytes())["b2"],
        ]
        success = sum(h * 297 ** (N - w) for w, h in enumerate(hist))
        total = 300**N
        print(f"{name}  B2={hist[2]}  failure={(total - success) / total:.8%}")
    print("All ten recovery tables and success enumerators match.")


if __name__ == "__main__":
    main()
