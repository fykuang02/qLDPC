"""Exact Pauli-performance counts for supplied 27-site label arrays.

No candidate qualification is attempted. Physical ordering is significant.
"""

import argparse
import csv
import hashlib
import io
import json
from collections import Counter
from decimal import Decimal
from fractions import Fraction
from itertools import combinations, pairwise, product
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
N = 27
MASK = (1 << N) - 1


DIGESTS = {
    "candidate": "7d8280c591135be8a0da0bef4f4cbd76fc666c265ebccac0af219594c4889408",
    "tight": "e1c1ac0d61d079177d56afc1f5dfc64c4675d99df64a10d403be249e6c622aa7",
    "initial": "20279692cbba57107b04ce4aed461b5ad3a555b4f37c114fcf70c9ae5afbf3f6",
}


def geometry(doc):
    unit = 10**12
    pts = [[v * unit for v in xy] for xy in doc["locality"]["coordinates"]]
    assert all(int(v) == v for xy in pts for v in xy)
    pts = [tuple(map(int, xy)) for xy in pts]

    def pairs(row):
        for i, j in combinations(row, 2):
            yield sum((u - v) ** 2 for u, v in zip(pts[i], pts[j])), i, j

    spacing = min(pairs(range(N)))
    diameter = max(max(pairs(row)) for side in doc["checks"].values() for row in side)
    return {
        "unit": unit,
        "nearest_squared": spacing,
        "largest_squared": diameter,
        "min_spacing": str(Decimal(spacing[0]).sqrt() / unit),
        "max_diameter": str(Decimal(diameter[0]).sqrt() / unit),
    }


def serialize(rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def correction_table(leaders, checks):
    rows = [
        [
            "syndrome",
            *(f"{s}{j}" for s in "xz" for j in range(5)),
            "weight",
            "correction",
            "x_mask",
            "z_mask",
        ]
    ]
    for syn in range(1024):
        e = leaders[syn]
        x, z = e & MASK, e >> N
        letters = ["IXZY"[(x >> q & 1) + 2 * (z >> q & 1)] for q in range(N)]
        # Direct anticommutation parity checks the low-bit-first convention.
        bits = [
            sum(letters[q] not in ("I", axis) for q in row) % 2
            for axis in "XZ"
            for row in checks[axis]
        ]
        assert syn == sum(b << j for j, b in enumerate(bits))
        text = " ".join(f"{a}{q}" for q, a in enumerate(letters) if a != "I") or "I"
        rows.append([syn, *bits, (x | z).bit_count(), text, x, z])
    return serialize(rows)


def analyze(path, files):
    payload = path.read_bytes()
    assert hashlib.sha256(payload).hexdigest() == DIGESTS[path.stem]
    doc = json.loads(payload, parse_float=Decimal)
    x, z = (
        [
            sum((q in row) << j for j, row in enumerate(doc["checks"][side]))
            for q in range(N)
        ]
        for side in "XZ"
    )
    if len(x) != N or len(z) != N:
        raise ValueError("Expected two length-27 arrays")
    generators = [
        sum(1 << (q + shift) for q, v in enumerate(labels) if v >> j & 1)
        for labels, shift in ((x, 0), (z, N))
        for j in range(5)
    ]
    stabilizers = {0}
    for g in generators:
        stabilizers |= {s ^ g for s in stabilizers}
    sites = []
    for q, (hx, hz) in enumerate(zip(x, z)):
        a, b = 1 << q, 1 << (q + N)
        sites.append((("X", hz << 5, a), ("Y", (hz << 5) | hx, a | b), ("Z", hx, b)))
    leaders = {0: 0}
    coverage = [1]
    patterns = Counter()
    for w in (1, 2, 3):
        for spots in combinations(sites, w):
            for error in product(*spots):
                syndrome = word = 0
                for _, syn, bits in error:
                    syndrome ^= syn
                    word |= bits
                leaders.setdefault(syndrome, word)
                if w == 3 and syndrome == 0 and word not in stabilizers:
                    patterns["".join(t[0] for t in error)] += 1
        coverage.append(len(leaders))
    if len(leaders) != 1024:
        raise ValueError("Incomplete correction table")
    files[f"decoder/lookup_{path.stem}.csv"] = correction_table(leaders, doc["checks"])
    successes = [0] * (N + 1)
    for r in leaders.values():
        for s in stabilizers:
            e = r ^ s
            successes[((e | (e >> N)) & MASK).bit_count()] += 1
    total = [comb(N, w) * 3**w for w in range(N + 1)]
    failed = [a - b for a, b in zip(total, successes)]
    assert sum(successes) == len(stabilizers) * len(leaders)
    assert sum(failed) + sum(successes) == 4**N

    def probability(t):
        p = Fraction(t)
        return sum(a * (p / 3) ** w * (1 - p) ** (N - w) for w, a in enumerate(failed))

    samples = {
        t: probability(t)
        for t in ("0.001", "0.005", "0.01", "0.02", "0.05", "0.10", "0.20", "0.50")
    }
    return {
        "source_sha256": DIGESTS[path.stem],
        "geometry": geometry(doc),
        "x": x,
        "z": z,
        "L3": sum(patterns.values()),
        "patterns": dict(sorted(patterns.items())),
        "B": coverage[2],
        "cumulative_coverage": coverage,
        "corrected_pairs": successes[2],
        "failed_pairs": failed[2],
        "total_pairs": total[2],
        "p2": str(Fraction(failed[2], 9)),
        "success_by_weight": successes,
        "failed_by_weight": failed,
        "block_failure": {k: float(v) for k, v in samples.items()},
        "exact_block_failure": {k: str(v) for k, v in samples.items()},
    }


def difference(a, b):
    # Failure(b) - failure(a) = sum c_j (p/3)^j (1 - 4p/3)^(27-j).
    diff = [u - v for u, v in zip(a["success_by_weight"], b["success_by_weight"])]
    c = [sum(diff[w] * comb(N - w, j - w) for w in range(j + 1)) for j in range(N + 1)]
    assert diff == [
        sum((-1) ** (w - j) * c[j] * comb(N - j, w - j) for j in range(w + 1))
        for w in range(N + 1)
    ]
    return c


def compare(a, b, c):
    """Classify a fixed-sign difference, or isolate a single positive root."""
    nonzero = [(j, t) for j, t in enumerate(c) if t]
    changes = sum(x * y < 0 for (_, x), (_, y) in pairwise(nonzero))
    vals = {
        t: float(Fraction(b["exact_block_failure"][t]) - Fraction(v))
        for t, v in a["exact_block_failure"].items()
    }
    report = {"failure_second_minus_first": vals, "changes": changes}
    if not nonzero:
        report["equal_spectra"] = True
        return report
    report["first_order"] = nonzero[0][0]
    report["first_coefficient"] = nonzero[0][1]
    if changes == 1:
        # The homogeneous basis is (p/3)^j(1-4p/3)^(27-j).
        # Substituting t=p/(3-4p) on 0<p<3/4 gives a positive-variable
        # polynomial with one sign change, hence exactly one positive root.
        n = 10**17

        def value(k):
            return sum(t * k**w * (3 * n - 4 * k) ** (N - w) for w, t in nonzero)

        i, j = 0, 3 * n // 4
        while i + 1 < j:
            m = (i + j) // 2
            if value(m) * nonzero[0][1] > 0:
                i = m
            else:
                j = m
        assert value(i) * value(j) < 0
        report["crossover_enclosure"] = [f"0.{i:017d}", f"0.{j:017d}"]
    return report


def build():
    files = {}
    rows = {k: analyze(BASE / "data" / f"{k}.json", files) for k in DIGESTS}
    diffs = {
        a + "_vs_" + b: difference(rows[a], rows[b]) for a, b in combinations(rows, 2)
    }
    analysis = {
        a + "_vs_" + b: compare(rows[a], rows[b], diffs[a + "_vs_" + b])
        for a, b in combinations(rows, 2)
    }
    assert [(r["B"], r["L3"], r["corrected_pairs"]) for r in rows.values()] == [
        (1010, 230, 928),
        (1010, 235, 928),
        (993, 225, 911),
    ]
    assert all(min(diffs[k + "_vs_initial"]) == 0 for k in ("candidate", "tight"))
    assert analysis["candidate_vs_tight"]["crossover_enclosure"] == [
        "0.46393042156925023",
        "0.46393042156925024",
    ]
    files["evidence/performance.json"] = (
        json.dumps({"rows": rows, "comparisons": diffs, "analysis": analysis}, indent=2)
        + "\n"
    )
    files["evidence/failure_by_weight.csv"] = serialize(
        [["variant", "weight", "total", "success", "failure"]]
        + [
            [
                tag,
                w,
                comb(N, w) * 3**w,
                row["success_by_weight"][w],
                row["failed_by_weight"][w],
            ]
            for tag, row in rows.items()
            for w in range(N + 1)
        ]
    )
    for key, r in rows.items():
        print(
            key,
            "L3",
            r["L3"],
            "B",
            r["B"],
            "corrected pairs",
            r["corrected_pairs"],
            "failure at p=0.01",
            r["block_failure"]["0.01"],
        )
    return files


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to keep the regression checks enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write", action="store_true", help="Regenerate the derived files."
    )
    args = parser.parse_args()
    for rel, text in build().items():
        dst = BASE / rel
        raw = text.encode("utf-8")
        if args.write:
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(raw)
        assert dst.read_bytes() == raw, f"Different contents in {rel}"
    print("All three correction tables and the exact performance counts match.")


if __name__ == "__main__":
    main()
