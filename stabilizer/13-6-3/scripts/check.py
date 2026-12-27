"""Replay all four 13-qubit constructions with the standard library.

The released JSON documents and transform records are inputs. This script
checks the original witnesses and independently enumerates weights one to three.
"""

import argparse
import csv
import hashlib
import io
import json
from itertools import combinations, product
from math import dist, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N = 13
SYMBOLS = "IXZY"
DIGEST = {
    "seed": "d639a4769b3a0916cb6ae78c6590eb5c1b95dec773ec2979a971e15add184b03",
    "candidate": "80ddb23928cf1f7acb798f6d9b852d43a733742c5bed0580ee318749029f535c",
}


def read(path):
    return json.loads((ROOT / path).read_bytes())


def seed():
    # Local Pauli value = x + 2*z. Addition modulo phase is bitwise XOR.
    rows = [[0] * N for _ in range(7)]
    for q in range(8):
        rows[0][q], rows[1][q] = 1, 2
        alpha_q = (q << 1) ^ (0b1011 if q & 4 else 0)
        for j in range(3):
            rows[2 + j][q] = (q >> j & 1) + 2 * (alpha_q >> j & 1)
    for j in range(4):
        for i, p in enumerate("XZZXI"):
            rows[3 + j][8 + (i + j) % 5] = SYMBOLS.index(p)
    return rows


def coordinates():
    h = sqrt(3) / 2
    ring = [(1, 0), (0.5, h), (-0.5, h), (-1, 0), (-0.5, -h), (0.5, -h)]
    outer = [(x + ring[i - 1][0], y + ring[i - 1][1]) for i, (x, y) in enumerate(ring)]
    return [[a * 1.000001 for a in pair] for pair in [(0, 0), *ring, *outer]]


def move(rows, step):
    i, j, r, t = step
    assert i != j and i in range(N) and j in range(N)
    assert r in range(3) and t in range(3)
    for row in rows:
        for q, times in ((i, r), (j, t)):
            for _ in range(times):
                row[q] = (0, 2, 3, 1)[row[q]]
        row[j] ^= row[i] & 1
        row[i] ^= row[j] & 2


def combine(rows, mask):
    word = [0] * N
    for h, row in enumerate(rows):
        if mask >> h & 1:
            word = [a ^ b for a, b in zip(word, row)]
    return tuple(word)


def weight(row):
    return N - row.count(0)


def replay(w):
    plan = read(f"data/transform{w}.json")
    rows = seed()
    for step in plan["moves"]:
        move(rows, step)
    # Minimum-weight independent generator selection, with mask as tie break.
    products = [combine(rows, mask) for mask in range(128)]
    basis, span = [], {0}
    for mask in sorted(range(1, 128), key=lambda m: (weight(products[m]), m)):
        if mask not in span:
            span |= {v ^ mask for v in span}
            basis.append(mask)
    assert basis == plan["basis"]
    reduced = [products[m] for m in basis]
    assert sorted(map(weight, reduced), reverse=True) == plan["profile"]
    assert max(map(weight, reduced)) == w
    check_witness(reduced, plan["screen"]["witness"])
    return reduced


def from_supports(s):
    return tuple(int(q in s["X"]) + 2 * int(q in s["Z"]) for q in range(N))


def commute(x, z):
    return sum(a and b and a != b for a, b in zip(x, z)) % 2 == 0


def check_witness(rows, recorded):
    word = from_supports(recorded)
    group = {combine(rows, mask) for mask in range(128)}
    assert len(group) == 128 and N - len(rows) == 6
    assert all(commute(a, b) for a, b in combinations(rows, 2))
    assert weight(word) == 3 and word not in group
    assert all(commute(word, g) for g in rows)


def enumerate_logicals(rows):
    """Count physical Paulis modulo phase, then quotient by stabilizers."""
    group = {combine(rows, mask) for mask in range(128)}
    assert len(group) == 128 and all(commute(a, b) for a, b in combinations(rows, 2))
    stabilizer_min = min(weight(g) for g in group if any(g))
    counts, classes = [], set()
    for w, expected in enumerate((39, 702, 7722), start=1):
        tested = logical = 0
        for sites in combinations(range(N), w):
            for labels in product((1, 2, 3), repeat=w):
                tested += 1
                word = [0] * N
                for i, p in zip(sites, labels):
                    word[i] = p
                if tuple(word) in group or not all(commute(word, g) for g in rows):
                    continue
                logical += 1
                classes.add(min(tuple(a ^ b for a, b in zip(word, g)) for g in group))
        assert tested == expected
        counts.append(logical)
    assert counts[:2] == [0, 0] and counts[2] > 0
    return stabilizer_min, counts[2], len(classes)


def check_document(name, rows, coords):
    raw = (ROOT / "data" / f"{name}.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == DIGEST[name]
    doc = json.loads(raw)
    assert (doc["n"], doc["k"], doc["code_type"]) == (N, 6, "stabilizer")
    assert list(map(tuple, rows)) == [from_supports(g) for g in doc["checks"]["S"]]
    assert doc["distance"]["P"]["confidence"] == "upper_bound"
    check_witness(rows, doc["distance"]["P"]["witness"])
    assert doc["locality"]["layers"] == 1
    assert doc["locality"]["coordinates"] == coords
    spacing = min(dist(a, b) for a, b in combinations(coords, 2))
    diameter = max(
        dist(coords[i], coords[j])
        for row in rows
        for i, j in combinations(range(N), 2)
        if row[i] and row[j]
    )
    assert spacing >= 1 and diameter <= 4
    evidence = read(f"evidence/verified-{name}.json")
    assert evidence["ok"] and all(r["ok"] for r in evidence["checks"])
    stats = evidence["computed"]
    assert stats["rank_S"] == 7
    assert stats["max_check_weight"] == max(map(weight, rows))
    assert stats["locality"]["interaction_radius"] == round(diameter, 4)
    print(f"{name}  spacing={spacing:.9f}  diameter={diameter:.9f}")


def check_csv(name, rows, write):
    mem = io.StringIO()
    csv.writer(mem, lineterminator="\n").writerows(rows)
    expected = mem.getvalue().encode("utf-8")
    path = ROOT / "data" / name
    if write:
        path.write_bytes(expected)
    assert path.read_bytes() == expected, f"Different rows in {name}"


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write", action="store_true", help="Regenerate only the two CSV files."
    )
    args = parser.parse_args()
    cases = {"seed": seed(), "w9": replay(9), "w8": replay(8), "candidate": replay(7)}
    # Minimum stabilizer weight, physical logical triples, represented cosets.
    expected = {"seed": (4, 122, 100), "w9": (4, 102, 94),
                "w8": (5, 78, 77), "candidate": (6, 78, 77)}
    points = coordinates()
    for name in ("seed", "candidate"):
        check_document(name, cases[name], points)
    original = read("data/candidate.json")
    doc = read("evidence/submission.json")
    assert doc["checks"] == original["checks"] and doc["locality"] == original["locality"]
    assert doc["distance"]["P"]["witness"] == original["distance"]["P"]["witness"]
    assert doc["distance"]["P"]["witness_provenance"]["survived_samples"] == 1_000_000
    cert = read("evidence/submission-cert.json")
    cross = read("evidence/crosscheck.json")
    assert cert["d_exact"] and cert["sides"]["P"]["value"] == 3
    assert cross["brute_force"]["paulis"] == 741 and not cross["brute_force"]["lighter_logicals"]
    assert cross["milp"]["verdict"] == cross["verdict"] == "confirmed"
    receipt = read("evidence/dry-run-summary.json")
    assert receipt["stage"] == "dry-run" and receipt["dry_run"]
    assert receipt["entry"]["w"] == 7 and receipt["entry"]["slug"] == "13-6-3"
    checks = [["variant", "row", "pauli_q0_to_q12", "weight", "x_mask", "z_mask"]]
    for label, generators in cases.items():
        stats = enumerate_logicals(generators)
        assert stats == expected[label]
        print(f"{label}  d=3  min stabilizer={stats[0]}  L3={stats[1]}  classes={stats[2]}")
        for h, row in enumerate(generators):
            pauli = "".join(SYMBOLS[p] for p in row)
            x, z = (sum(1 << q for q, p in enumerate(row) if p & b) for b in (1, 2))
            checks.append([label, h, pauli, weight(row), x, z])
        print(label, "row weights", list(map(weight, generators)))
    check_csv("generators.csv", checks, args.write)
    check_csv(
        "sites.csv",
        [["q", "x", "y"]] + [[q, *xy] for q, xy in enumerate(points)],
        args.write,
    )
    print("Replay passed. Exhaustive local counts give d = 3 for all four codes.")


if __name__ == "__main__":
    main()
