"""Exact success counts under a fixed minimum-weight recovery and ideal syndrome readout."""

from itertools import combinations, product
from math import comb
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N = 18


def span(cols):
    return [sum(((a & v).bit_count() % 2) << i for i, a in enumerate(cols)) for v in range(32)]


def study(name):
    doc = json.loads((ROOT / "data" / f"{name}.json").read_bytes())
    x, z = doc["x"], doc["z"]
    # Enumerate supports in increasing weight and lexicographic order.
    # The letter order on each support is X, Y, Z.
    letters = [
        [(b << 5, 1 << i, 0), (a | (b << 5), 1 << i, 1 << i), (a, 0, 1 << i)]
        for i, (a, b) in enumerate(zip(x, z))
    ]
    leaders = {}
    for w in range(5):
        for sites in combinations(range(N), w):
            for word in product(*(letters[i] for i in sites)):
                s = u = v = 0
                for check, a, b in word:
                    s ^= check
                    u ^= a
                    v ^= b
                leaders.setdefault(s, (u, v))
    assert len(leaders) == 1024
    # Each successful error is exactly the leader times a stabilizer.
    # Distinct syndromes give disjoint sets.
    group = list(product(span(x), span(z)))
    assert len(set(group)) == 1024
    hist = [0] * (N + 1)
    for u, v in leaders.values():
        for a, b in group:
            hist[((a ^ u) | (b ^ v)).bit_count()] += 1
    assert sum(hist) == 2**20
    assert all(h <= comb(N, w) * 3**w for w, h in enumerate(hist))
    return hist, leaders


def transformed(coeff):
    """Power coefficients of (1+y)^18 D(y/(1+y))."""
    return [sum(coeff[i] * comb(N - i, j - i) for i in range(j + 1)) for j in range(N + 1)]


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    archive = json.loads((ROOT / "data/recovery.json").read_bytes())
    order = ["recovery-max", "alternative", "compact-max", "selected", "initial", "fewest-bridges"]
    assert set(archive) == set(order)
    histograms = {}
    for name in order:
        hist, leaders = study(name)
        histograms[name] = hist
        assert hist == archive[name]["successful_by_weight"]
        assert [list(leaders[s]) for s in range(1024)] == archive[name]["leaders"]
        # Failure under independent depolarization, p=1/100.
        successful = sum(n * 297 ** (N - w) for w, n in enumerate(hist))
        total = 300**N
        print(f"{name}  B2={hist[2]}  failure={(total - successful) / total:.8%}")
    for name in order:
        if name != "selected":
            delta = [a - b for a, b in zip(histograms["selected"], histograms[name])]
            assert transformed(delta) == archive[name]["transformed_difference"]
    for higher, lower in zip(order, order[1:]):
        delta = [a - b for a, b in zip(histograms[higher], histograms[lower])]
        coeff = transformed(delta)
        assert coeff[:2] == [0, 0] and coeff[2] > 0
        # y=p/(3-4p) <= 1/26. Bound all negative higher terms after removing y^2.
        margin = coeff[2] * 26 ** (N - 2) + sum(
            min(0, coeff[i]) * 26 ** (N - i) for i in range(3, N + 1)
        )
        assert margin > 0
    print("All recovery tables and strict performance ordering through p=0.10 verified.")


if __name__ == "__main__":
    main()
