"""Reconstruct the CSS matrices and compare the released data with exact counts.

Run with Python 3.10+ and no third-party libraries. --write updates derived
files only. All supports and logical indices start at zero.
"""

import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
from decimal import Decimal, localcontext
from itertools import combinations
from math import comb

from spectrum import ROOT, N, spectra

sys.path.insert(0, str(ROOT / "decoder"))
import decoder

DIGESTS = {
    "official": "6da9613aa7c860c1d47e68d51d4e42b0ef6d61204b167674ab7ebf2364a4b52b",
    "alternate": "320c030722ad67568b42b71324fc13449943558b2de5e2d91a43faee3db360b6",
}


def mask(indices):
    return sum(1 << i for i in indices)


def support(x):
    return [i for i in range(N) if x >> i & 1]


def dot(x, z):
    return (x & z).bit_count() % 2


def extend(basis, x):
    """Add one GF(2) vector if linearly independent."""
    while x:
        p = x.bit_length() - 1
        if p not in basis:
            basis[p] = x
            return True
        x ^= basis[p]
    return False


def choose_logicals(stabs, triples):
    basis = {}
    for g in stabs:
        assert extend(basis, g)
    chosen = [v for v in triples if extend(basis, v)]
    assert len(chosen) == 16
    return chosen


def pair_up(xs, zs):
    """Dualize the Z representatives by GF(2) elimination on their X overlaps."""
    zs = zs.copy()
    for i, x in enumerate(xs):
        j = next(j for j in range(i, len(zs)) if dot(x, zs[j]))
        zs[i], zs[j] = zs[j], zs[i]
        for k in range(len(zs)):
            if k != i and dot(x, zs[k]):
                zs[k] ^= zs[i]
    assert all(
        dot(x, z) == (i == j) for i, x in enumerate(xs) for j, z in enumerate(zs)
    )
    return zs


def csv_text(rows):
    buf = io.StringIO(newline="")
    csv.writer(buf, lineterminator="\n").writerows(rows)
    return buf.getvalue()


def geometry(doc, decimals):
    """An integer grid permits exact integer comparisons, including spacing."""
    unit = 10**decimals
    points = []
    for xy in doc["locality"]["coordinates"]:
        values = [Decimal(str(t)) * unit for t in xy]
        assert len(values) == 2 and all(int(t) == t for t in values)
        points.append(tuple(map(int, values)))
    assert len(points) == N and doc["locality"]["layers"] == 1

    def lengths(indices):
        for i, j in combinations(indices, 2):
            yield sum((a - b) ** 2 for a, b in zip(points[i], points[j])), i, j

    lo = min(lengths(range(N)))
    rows = {
        side + str(i): max(lengths(s))
        for side, matrix in doc["checks"].items()
        for i, s in enumerate(matrix)
    }
    hi = max(rows.values())
    assert lo[0] >= unit**2 and hi[0] <= (4 * unit) ** 2
    with localcontext() as ctx:
        ctx.prec = 24
        return {
            "units_per_length": unit,
            "nearest": lo,
            "largest": hi,
            "checks": rows,
            "spacing": str(Decimal(lo[0]).sqrt() / unit),
            "diameter": str(Decimal(hi[0]).sqrt() / unit),
            "score": str(Decimal(4 * 16 * 9 * unit**4) / (N * hi[0] ** 2)),
        }


def compare(rows):
    """Prove the failure-rate ordering with integer coefficients on 0 < p < 3/4.

    Write u = p/3 and v = 1 - 4p/3, so 1-p = u+v. The coefficient of
    u^j v^(N-j) in the official success gain is the binomial transform below.
    Verify the change of basis by recovering every original coefficient.
    """
    delta = [
        a - b
        for a, b in zip(
            rows["official"]["success_by_weight"],
            rows["alternate"]["success_by_weight"],
        )
    ]
    coeff = [
        sum(delta[w] * comb(N - w, j - w) for w in range(j + 1)) for j in range(N + 1)
    ]
    inverse = [
        sum((-1) ** (w - j) * coeff[j] * comb(N - j, w - j) for j in range(w + 1))
        for w in range(N + 1)
    ]
    assert inverse == delta
    assert coeff[2] == 11 and coeff[23] == 284128
    assert all(c > 0 if 2 <= j <= 23 else c == 0 for j, c in enumerate(coeff))
    return {
        "quantity": "P_fail(alternate) - P_fail(official)",
        "delta_success_by_weight": delta,
        "basis": "(p/3)^j * (1 - 4p/3)^(26-j)",
        "transformed_coefficients": coeff,
        "strictly_positive_interval": "0 < p < 3/4",
        "equal_at": ["0", "3/4"],
    }


def version_data(tag, row, files):
    payload = (ROOT / "data" / f"{tag}.json").read_bytes()
    digest = hashlib.sha256(payload).hexdigest()
    assert digest == DIGESTS[tag], f"Source bytes changed for {tag}"
    doc = json.loads(payload, parse_float=Decimal)
    assert (doc["n"], doc["k"], doc["distance"]["d"], doc["code_type"]) == (
        N,
        16,
        3,
        "CSS",
    )
    base = f"data/{tag}/"
    places = 12 if tag == "official" else 9
    geom = geometry(doc, places)
    if "interaction_radius" in doc["locality"]:
        supplied = doc["locality"]["interaction_radius"]
        # The released radius is the measured diameter rounded to 16 decimal places.
        geom["reported_radius"] = str(supplied)
        geom["reported_minus_actual"] = str(supplied - Decimal(geom["diameter"]))
        assert supplied == Decimal(geom["diameter"]).quantize(Decimal("1e-16"))
    stabs, labels, counts = {}, {}, {}
    for axis in "XZ":
        raw = doc["checks"][axis]
        assert len(raw) == 5
        assert all(sorted(set(s)) == s and all(0 <= i < N for i in s) for s in raw)
        counts[axis] = [len(s) for s in raw]
        assert max(counts[axis]) == 12
        stabs[axis] = [mask(s) for s in raw]
        cols = [mask(j for j, s in enumerate(raw) if q in s) for q in range(N)]
        labels[axis] = cols
        assert len(set(cols)) == N and 0 not in cols
        pattern = rf"{axis} labels (\[[0-9, ]+\])"
        assert (
            json.loads(re.search(pattern, doc["provenance"]["construction"])[1]) == cols
        )
        files[base + f"H{axis}.csv"] = csv_text(
            [[(v >> j) & 1 for v in cols] for j in range(5)]
        )
    assert all(not dot(a, b) for a in stabs["X"] for b in stabs["Z"])
    files[base + "sites.csv"] = csv_text(
        [["q", "HX_label", "HZ_label", "x", "y"]]
        + [
            [q, labels["X"][q], labels["Z"][q], f"{x:.{places}f}", f"{y:.{places}f}"]
            for q, (x, y) in enumerate(doc["locality"]["coordinates"])
        ]
    )
    triples, chosen = {}, {}
    for side, opposite in [("X", "Z"), ("Z", "X")]:
        triples[side] = [
            mask(t)
            for t in combinations(range(N), 3)
            if not any(dot(mask(t), g) for g in stabs[opposite])
        ]
        assert len(triples[side]) == 90
        assert mask(doc["distance"][side]["witness"]) in triples[side]
        chosen[side] = choose_logicals(stabs[side], triples[side])
    # With no zero or repeated columns each nonempty component needs at least
    # three sites. A mixed logical of total weight three must be YYY.
    z_triples = set(triples["Z"])
    triples["Y"] = [x for x in triples["X"] if x in z_triples]
    pattern_counts = {s * 3: len(triples[s]) for s in "XYZ" if triples[s]}
    assert pattern_counts == row["patterns"]
    assert len(triples["Y"]) == (23 if tag == "official" else 0)
    files[base + "weight3.csv"] = csv_text(
        [["pauli", "q0", "q1", "q2"]]
        + [[s * 3, *support(e)] for s in "XYZ" for e in triples[s]]
    )
    lx = chosen["X"]
    lz = pair_up(lx, chosen["Z"])
    assert all(not dot(u, g) for u in lx for g in stabs["Z"])
    assert all(not dot(v, g) for v in lz for g in stabs["X"])

    def show(bits):
        return " ".join(map(str, support(bits)))

    files[base + "logical_pairs.csv"] = csv_text(
        [["logical", "X_support", "Z_support", "X_mask", "Z_mask"]]
        + [[i, show(x), show(z), x, z] for i, (x, z) in enumerate(zip(lx, lz))]
    )
    leaders = decoder.generate(tag)
    files[f"decoder/lookup_{tag}.csv"] = csv_text(
        [decoder.HEADER] + [decoder.row_values(s, c) for s, c in enumerate(leaders)]
    )
    return geom, {
        "source_sha256": digest,
        "n": N,
        "k": N - sum(len(g) for g in stabs.values()),
        "ranks": {s: len(stabs[s]) for s in "XZ"},
        "row_weights": counts,
        "commutation": "HX HZ^T = 0 mod 2",
        "logical_pairs": len(lx),
        "pairing": "LX LZ^T = I_16 mod 2",
        "weight3": pattern_counts,
        "weight3_total": sum(pattern_counts.values()),
        "syndromes_through_weight_two": sum(row["new_syndromes_by_weight"][:3]),
    }


def build():
    files = {}
    results = spectra()
    geo, info = {}, {}
    for tag, row in results.items():
        geo[tag], info[tag] = version_data(tag, row, files)
    for rel, value in [
        ("evidence/spectrum.json", results),
        ("checks/summary.json", info),
        ("checks/geometry.json", geo),
        ("checks/comparison.json", compare(results)),
    ]:
        files[rel] = json.dumps(value, indent=2) + "\n"
    return files


def main():
    if not __debug__:
        raise RuntimeError(
            "Run without -O to keep the mathematical assertions enabled."
        )
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write", action="store_true", help="Regenerate derived CSV and JSON data."
    )
    opts = parser.parse_args()
    for rel, text in build().items():
        path = ROOT / rel
        if opts.write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode("utf-8"))
        assert path.read_bytes() == text.encode("utf-8"), (
            f"Unexpected contents of {rel}"
        )
    print(
        "Both layouts, matrices, 16 logical pairs per code and all weight spectra match."
    )
    print("Official and alternate have 203 and 180 weight-three logical Paulis.")
    print(
        "Weight-two successes are 913 and 902. Official has lower failure for 0 < p < 3/4."
    )
    subprocess.run(
        [sys.executable, "-B", str(ROOT / "decoder/test_decoder.py")],
        check=True,
        cwd=ROOT,
    )


if __name__ == "__main__":
    main()
