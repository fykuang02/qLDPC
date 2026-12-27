"""Exact success counts under a fixed minimum-weight recovery and ideal syndrome readout."""
from itertools import combinations, product
from math import comb
from fractions import Fraction
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N = 20


def span(cols):
    return [sum(((a & v).bit_count() % 2) << i for i, a in enumerate(cols)) for v in range(32)]


def study(name):
    doc = json.loads((ROOT / "data" / f"{name}.json").read_bytes())
    x, z = doc["x"], doc["z"]
    # Enumerate supports in increasing weight and lexicographic order.
    # The letter order on each support is X, Y, Z.
    letters = [[(b << 5, 1 << i, 0), (a | (b << 5), 1 << i, 1 << i), (a, 0, 1 << i)]
               for i, (a, b) in enumerate(zip(x, z))]
    leaders = {}
    for w in range(4):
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
    hist = [0] * (N+1)
    for u, v in leaders.values():
        for a, b in group:
            hist[((a ^ u) | (b ^ v)).bit_count()] += 1
    assert sum(hist) == 2**20
    assert all(h <= comb(N, w)*3**w for w, h in enumerate(hist))
    return hist, leaders


def transformed(coeff):
    """Power coefficients of (1+y)^20 D(y/(1+y))."""
    return [sum(coeff[i]*comb(N-i, j-i) for i in range(j+1)) for j in range(N+1)]


def main():
    record = json.loads((ROOT / "data/recovery.json").read_bytes())
    results = {}
    for name in ("initial", "selected", "alternative"):
        hist, leaders = study(name)
        assert record[name]["successful_by_weight"] == hist
        assert record[name]["leaders"] == [list(leaders[s]) for s in range(1024)]
        results[name] = hist
        p = Fraction(1, 100)
        success = sum(a*(p/3)**w*(1-p)**(N-w) for w, a in enumerate(hist))
        failure = {"initial": 100925, "selected": 97968, "alternative": 98337}
        assert round((1-success)*10**7) == failure[name]
    for name in ("initial", "alternative"):
        delta = [a-b for a, b in zip(results["selected"], results[name])]
        coeff = transformed(delta)
        assert record[name]["transformed_difference"] == coeff
        assert coeff[:2] == [0, 0] and coeff[2] == (32 if name == "initial" else 4)
        assert all(c > 0 for c in coeff[2:18]) and coeff[18:] == [0, 0, 0]
    print("All recovery tables and success counts match. Selected wins for 0 < p < 3/4.")


if __name__ == "__main__":
    main()
