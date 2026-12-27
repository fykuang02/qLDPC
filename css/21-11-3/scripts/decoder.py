"""Exact success counts under a fixed minimum-weight recovery and ideal syndrome readout."""
from itertools import combinations, product
from math import comb
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N = 21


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
    """Power coefficients of (1+y)^21 D(y/(1+y))."""
    return [sum(coeff[i]*comb(N-i, j-i) for i in range(j+1)) for j in range(N+1)]



def value_at(coeff, u, v):
    """Sign-preserving evaluation at error probability p=u/v for p<3/4."""
    return sum(c*(3*v - 4*u)**(N-i)*u**i for i, c in enumerate(coeff))


def main():
    record = json.loads((ROOT / "data/recovery.json").read_bytes())
    results = {}
    for name in ("initial", "selected", "alternative"):
        hist, leaders = study(name)
        assert record[name]["successful_by_weight"] == hist
        assert record[name]["leaders"] == [list(leaders[s]) for s in range(1024)]
        results[name] = hist
    for name in ("initial", "alternative"):
        delta = [a-b for a, b in zip(results["selected"], results[name])]
        coeff = transformed(delta)
        assert record[name]["transformed_difference"] == coeff
        # The sign changes bound the number of positive roots by Descartes' rule.
        nonzero = [a for a in coeff if a]
        changes = sum(a*b < 0 for a,b in zip(nonzero, nonzero[1:]))
        brackets = record[name]["roots"]
        assert len(brackets) == changes == (2 if name == "initial" else 1)
        assert coeff[:2] == [0, 0] and coeff[2] == (29 if name == "initial" else 10)
        last, sign = 0, 1
        for lo, hi, den in brackets:
            assert den == 10**10 and last < lo and lo+1 == hi and 4*hi < 3*den
            assert sign*value_at(coeff, lo, den) > 0 > sign*value_at(coeff, hi, den)
            print(f"Selected vs {name} success crossover in ({lo}/{den}, {hi}/{den})")
            last, sign = hi, -sign
    print("All three minimum-weight tables and exact success counts match.")


if __name__ == "__main__":
    main()
