"""Compare the selected CSS code with the unrestricted 20-10-3-b entry.

Reference by @enk100 and Eliya Nachmani, GALA construction, 2026-12-20.
https://github.com/unitaryfoundation/qldpc-challenge/blob/9a89fa19101f89b813f153e024405e6ad23de6e9/codes/20-10-3-b.json

The two lists encode only the reference check matrices in qubit order.
Bit j is the entry in row j, starting with the least significant bit.
"""
import json
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N = 20
REFERENCE = {
    "x": [18, 6, 5, 12, 10, 24, 20, 17, 9, 3, 25, 2, 19, 4, 7, 8, 14, 16, 28, 1],
    "z": [7, 1, 14, 2, 28, 4, 25, 8, 19, 16, 18, 17, 5, 3, 10, 6, 20, 12, 9, 24],
}


def analyze(label, data):
    x, z = data["x"], data["z"]
    spans = []
    triples = []
    for cols in (x, z):
        assert len(set(cols)) == len(cols) == N and all(0 < v < 32 for v in cols)
        words = [sum(((v & t).bit_count() % 2) << i for i, v in enumerate(cols))
                 for t in range(32)]
        assert len(set(words)) == 32 and min(w.bit_count() for w in words[1:]) == 8
        spans.append(words)
        triples.append({(i, j, k) for i, j, k in combinations(range(N), 3)
                        if cols[i] ^ cols[j] ^ cols[k] == 0})
    assert all((a & b).bit_count() % 2 == 0 for a, b in product(*spans))
    supports = [a | b for a, b in product(*spans)]
    spectrum = Counter(s.bit_count() for s in supports)
    assert spectrum[0] == 1 and sum(spectrum.values()) == 1024

    # Both components of a mixed logical triple must act on all three sites.
    l3 = len(triples[0]) + len(triples[1]) + len(triples[0] & triples[1])
    assert l3 > 0
    sites = [(a, b << 5, a | (b << 5)) for a, b in zip(x, z)]
    reserved = {0} | {v for site in sites for v in site}
    doubles = Counter(a ^ b for p, q in combinations(sites, 2) for a in p for b in q)
    assert len(reserved) == 1 + 3 * N and sum(doubles.values()) == 9 * comb(N, 2)
    # Distinct errors through weight two cannot differ by a stabilizer.
    # After identity and singles, each newly reached syndrome gives one success.
    successes = len(set(doubles) - reserved)
    # A logical triple accounts for six unordered pairs of equal-syndrome
    # doubles, a logical quadruple for three. Neither can be a stabilizer.
    collisions = sum(comb(count, 2) for count in doubles.values())
    l4, remainder = divmod(collisions - 6 * l3, 3)
    assert not remainder and l4 >= 0
    print(f"{label} stabilizer spectrum = {dict(sorted(spectrum.items()))}")
    print(f"{label} L3={l3}, L4={l4}, correctable doubles={successes}/{sum(doubles.values())}")
    return supports, spectrum, successes


def pair_profiles(supports):
    """Multiset of stabilizer weight spectra conditioned on covering a site pair."""
    profiles = Counter()
    for i, j in combinations(range(N), 2):
        pair = (1 << i) | (1 << j)
        counts = Counter(s.bit_count() for s in supports if s & pair == pair)
        profiles[tuple(sorted(counts.items()))] += 1
    return profiles


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    old, a, old_count = analyze("20-10-3-b", REFERENCE)
    new, b, new_count = analyze("Selected", json.loads((ROOT / "data/selected.json").read_bytes()))
    # Local Cliffords preserve the occupied sites of every Pauli operator.
    # Relabeling qubits merely permutes the site and pair indices.
    if a != b:
        w = min(i for i in a.keys() | b.keys() if a[i] != b[i])
        print(f"Stabilizer count at weight {w}: {a[w]} vs {b[w]}.")
    else:
        m = min(i for i in a if i > 0)
        profiles = []
        for supports in (old, new):
            light = [s for s in supports if s.bit_count() == m]
            profiles.append(Counter((u & v).bit_count() for u, v in combinations(light, 2)))
        if profiles[0] != profiles[1]:
            print(f"Weight-{m} support intersection counts: {profiles[0]} vs {profiles[1]}.")
        elif pair_profiles(old) != pair_profiles(new):
            print("The two codes have different site-pair stabilizer spectra.")
        elif old_count != new_count:
            # Syndromes are relabeled bijectively and error weights are preserved.
            print("The numbers of syndromes newly reached by doubles differ.")
        else:
            raise AssertionError("Comparison inconclusive. The tested invariants agree.")
    print("The codes are inequivalent under qubit permutations and local Clifford gates.")


if __name__ == "__main__":
    main()
