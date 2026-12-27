"""Check the signature collision using the two binary CSS row spaces."""
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT / path).read_bytes())


def compare(data):
    sides = []
    hulls = []
    triples = []
    for side in ("x", "z"):
        cols = data[side]
        assert len(set(cols)) == len(cols) == 24 and all(1 <= v < 32 for v in cols)
        words = [sum((((v & t).bit_count() % 2) << i) for i, v in enumerate(cols)) for t in range(32)]
        assert len(set(words)) == 32 and min(w.bit_count() for w in words[1:]) >= 9
        sides.append(words)
        size = sum(all((a & b).bit_count() % 2 == 0 for b in words) for a in words)
        hulls.append(size.bit_length() - 1)
        triples.append({q for q in combinations(range(24), 3) if cols[q[0]] ^ cols[q[1]] ^ cols[q[2]] == 0})
    assert all((a & b).bit_count() % 2 == 0 for a, b in product(*sides))
    spectrum = Counter((a | b).bit_count() for a, b in product(*sides))
    return hulls, (len(triples[0]), len(triples[1]), len(triples[0] & triples[1])), spectrum


def main():
    old = compare(read("evidence/reference-columns.json"))
    new = compare(read("data/selected.json"))
    record = read("evidence/permutation-audit.json")
    receipt = read("evidence/official-receipt.json")
    assert record["against"] == "24-14-3" and record["verdict"] == "inequivalent"
    assert record["second_blob"] == "f2a230d36c8ca20e19d6e1c4e0928015e3cb073d"
    assert receipt["deduplication"]["wl_equivalent_of"] == "24-14-3.json"
    assert receipt["deduplication"]["exact_duplicate_of"] is None
    assert old[:2] == ([0, 0], (71, 71, 0))
    assert new[:2] == ([1, 1], (68, 68, 0))
    for item, label in ((new, "first"), (old, "second")):
        info = record["invariants"][label]
        assert item[0] == [info["hull_X"], info["hull_Z"]]
    assert old[2][9] == 2 and new[2][9] == 0
    first = min(k for k in set(old[2]) | set(new[2]) if old[2][k] != new[2][k])
    print(f"WL match resolved. At weight {first}, stabilizer counts are {old[2][first]} and {new[2][first]}.")
    print("Reference vs selected: hulls (0,0) vs (1,1), logical triples 142 vs 136.")


if __name__ == "__main__":
    main()
