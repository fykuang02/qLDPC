"""Compare the selected [[19,9,3]] CSS code with three earlier entries.

Sources in the QEC Challenge repository, pinned to the comparison baseline:
https://github.com/unitaryfoundation/qldpc-challenge/tree/9a89fa19101f89b813f153e024405e6ad23de6e9/codes

* 19-9-3.json by @mathysrennela (2026-10-31).
* 19-9-3-b.json by @enk100 and Eliya Nachmani (2026-12-20).
* 19-9-3-c.json by @enk100 and Eliya Nachmani (2026-12-21).

Only the two lists of check columns per reference are used. Qubits are in
file order. Row zero supplies the least significant bit of each column.
"""
import json
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N = 19
REFERENCES = {
    "19-9-3": {
        "x": [2, 26, 24, 18, 17, 16, 4, 21, 9, 30, 10, 20, 8, 23, 5, 14, 7, 1, 25],
        "z": [2, 26, 24, 18, 17, 16, 4, 21, 9, 30, 10, 20, 8, 23, 5, 14, 7, 1, 25],
    },
    "19-9-3-b": {
        "x": [28, 24, 17, 11, 2, 5, 6, 4, 8, 9, 27, 22, 1, 7, 14, 16, 12, 29, 18],
        "z": [9, 20, 11, 3, 7, 14, 24, 22, 29, 19, 17, 2, 6, 10, 4, 12, 13, 8, 1],
    },
    "19-9-3-c": {
        "x": [18, 6, 5, 12, 10, 20, 17, 9, 3, 25, 2, 19, 4, 7, 8, 14, 16, 28, 1],
        "z": [19, 17, 22, 2, 28, 13, 4, 11, 24, 10, 9, 1, 3, 6, 18, 8, 20, 5, 12],
    },
}


def span(columns):
    assert len(columns) == N and all(0 <= v < 32 for v in columns)
    words = [sum(((t & v).bit_count() % 2) << i for i, v in enumerate(columns))
             for t in range(32)]
    assert len(set(words)) == 32  # Rank five on this side.
    return words


def analyze(name, data):
    x, z = data["x"], data["z"]
    a, b = span(x), span(z)
    assert all((u & v).bit_count() % 2 == 0 for u, v in product(a, b))
    # Different stabilizers may have identical support. Keep their multiplicities.
    supports = [u | v for u, v in product(a, b)]
    spectrum = Counter(s.bit_count() for s in supports)
    assert spectrum[0] == 1 and sum(spectrum.values()) == 1024

    # Process each site once. Descending weights prevent reuse of the new site.
    counts = [Counter({0: 1})] + [Counter() for _ in range(4)]
    for hx, hz in zip(x, z):
        letters = (hx, hz << 5, hx | (hz << 5))  # Z, X, Y
        for w in range(4, 0, -1):
            for syndrome, number in counts[w - 1].items():
                for letter in letters:
                    counts[w][syndrome ^ letter] += number
    for w, row in enumerate(counts):
        assert sum(row.values()) == comb(N, w) * 3**w
    logical = [row[0] - spectrum[w] for w, row in enumerate(counts)]
    assert logical[:3] == [0, 0, 0] and logical[3] > 0 and logical[4] >= 0
    print(f"{name} stabilizer spectrum = {dict(sorted(spectrum.items()))}")
    print(f"{name} L3={logical[3]}, L4={logical[4]}")
    # If all stabilizers other than identity weigh more than four, no two
    # errors of weight at most two can differ by a nontrivial stabilizer.
    if not any(spectrum[w] for w in range(1, 5)):
        successes = len(set(counts[2]) - set(counts[1]) - {0})
        print(f"{name} correctable doubles after reserving identity and singles = "
              f"{successes}/{9 * comb(N, 2)}")
    return supports, spectrum


def pair_profiles(supports):
    """Multiset of stabilizer spectra restricted to operators covering both sites."""
    profiles = Counter()
    for i, j in combinations(range(N), 2):
        pair = (1 << i) | (1 << j)
        counts = Counter(s.bit_count() for s in supports if s & pair == pair)
        profiles[tuple(sorted(counts.items()))] += 1
    return profiles


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    selected = json.loads((ROOT / "data/selected.json").read_bytes())
    new, target = analyze("Selected", selected)
    for slug, data in REFERENCES.items():
        old, ref = analyze(slug, data)
        # Local Clifford operations preserve support. Qubit permutations
        # relabel site pairs and leave the multiset of pair profiles intact.
        if target != ref:
            w = next(w for w in range(N + 1) if target[w] != ref[w])
            print(f"Weight {w} stabilizers in selected and {slug} = {target[w]} and {ref[w]}.")
        else:
            if pair_profiles(new) == pair_profiles(old):
                raise AssertionError(f"Inconclusive comparison with {slug}.")
            print(f"Site-pair profiles distinguish the selected code from {slug}.")
    print("The selected code is inequivalent to all three references under "
          "qubit permutations and local Clifford gates.")


if __name__ == "__main__":
    main()
