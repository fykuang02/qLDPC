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
    triples = []
    for side in ("x", "z"):
        cols = data[side]
        assert len(set(cols)) == len(cols) == 22 and all(1 <= v < 32 for v in cols)
        words = [sum((((v & t).bit_count() % 2) << i) for i, v in enumerate(cols)) for t in range(32)]
        assert len(set(words)) == 32 and min(w.bit_count() for w in words[1:]) >= 7
        sides.append(words)
        triples.append({q for q in combinations(range(22), 3) if cols[q[0]] ^ cols[q[1]] ^ cols[q[2]] == 0})
    assert all((a & b).bit_count() % 2 == 0 for a, b in product(*sides))
    spectrum = Counter((a | b).bit_count() for a, b in product(*sides))
    return len(set(sides[0]) & set(sides[1])).bit_length() - 1, (len(triples[0]), len(triples[1]), len(triples[0] & triples[1])), spectrum


def main():
    old = compare(read("evidence/reference-columns.json"))
    new = compare(read("data/selected.json"))
    record = read("evidence/permutation-audit.json")

    receipt = read("evidence/official-receipt.json")
    assert receipt["deduplication"]["wl_equivalent_of"] == "22-12-3.json"
    assert receipt["deduplication"]["exact_duplicate_of"] is None
    assert record["against"] == "22-12-3" and record["verdict"] == "inequivalent"
    assert record["second_blob"] == "823fdaffe3413da610bb9ff0a906c88f805de707"
    assert old[:2] == (0, (52, 52, 4))
    assert new[:2] == (1, (50, 50, 0))
    for item, label in ((new, "first"), (old, "second")):
        info = record["invariants"][label]
        assert item[0] == info["intersection"]
    assert old[2][10] == 26 and new[2][10] == 24
    first = min(k for k in set(old[2]) | set(new[2]) if old[2][k] != new[2][k])
    print(f"WL match resolved. At weight {first}, stabilizer counts are {old[2][first]} and {new[2][first]}.")
    print("Reference vs selected: intersection dimensions 0 vs 1, logical triples 108 vs 100.")


if __name__ == "__main__":
    main()
