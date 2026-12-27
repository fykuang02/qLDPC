"""Check the CSS archive, then run the individual studies with the same Python."""
import json
import subprocess
import sys
from itertools import combinations
from math import dist
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STUDIES = (
    ("stabilizer/13-6-3", "scripts/check.py"),
    ("css/25-15-3", "scripts/check.py"),
    ("css/26-16-3", "scripts/check.py"),
    ("css/26-16-3", "runs/compare.py"),
    ("css/27-17-3", "scripts/check.py"),
    ("css/28-18-3", "scripts/reproduce.py"),
)


def span(rows):
    sums = {0}
    for row in rows:
        sums |= {x ^ row for x in sums}
    return sums


def verify_css(path):
    doc = json.loads(path.read_bytes())
    n, k = doc["n"], doc["k"]
    rows = [doc["checks"][s] for s in "XZ"]
    assert all(len(part) == 5 for part in rows)
    assert n - k == 10
    for part in rows:
        for row in part:
            assert len(row) == len(set(row)) and all(0 <= i < n for i in row)
    x, z = [[sum(1 << i for i in row) for row in part] for part in rows]
    assert all((a & b).bit_count() % 2 == 0 for a in x for b in z)
    for side in (x, z):
        group = span(side)
        assert len(group) == 32 and min(a.bit_count() for a in group if a) > 4
    # With no low-weight stabilizer, any zero-syndrome triple is logical.
    # Distinct nonzero binary columns exclude weight one and two. Any
    # nonzero X or Z component of a commuting triple must fill its support.
    triples = []
    columns = []
    for side in (x, z):
        col = [sum(((row >> i) & 1) << j for j, row in enumerate(side))
               for i in range(n)]
        assert len(set(col)) == n and 0 not in col
        t = {(a, b, c) for a, b, c in combinations(range(n), 3)
             if col[a] ^ col[b] ^ col[c] == 0}
        assert t
        triples.append(t)
        columns.append(col)
    left, right = triples
    logical = len(left) + len(right) + len(left & right)
    errors = [(a, b << 5, a | (b << 5)) for a, b in zip(*columns)]
    syndromes = {0} | {e for site in errors for e in site}
    assert len(syndromes) == 1 + 3 * n
    syndromes.update(a ^ b for s, t in combinations(errors, 2) for a in s for b in t)
    sites = doc["locality"]["coordinates"]
    assert len(sites) == n and all(len(p) == 2 for p in sites)
    assert min(dist(a, b) for a, b in combinations(sites, 2)) >= 1 - 1e-10
    diameter = max(dist(sites[i], sites[j]) for row in rows[0] + rows[1]
                   for i, j in combinations(row, 2))
    assert diameter <= 4
    recorded = doc["locality"].get("interaction_radius", diameter)
    assert abs(recorded - diameter) < 1e-7
    w = max(map(len, rows[0] + rows[1]))
    assert w == n - 14
    print(f"{path.relative_to(ROOT).as_posix():44s} w={w} L3={logical} "
          f"B={len(syndromes):4d} r={diameter:.9f} g={36*k/n/diameter**4:.9f}",
          flush=True)
    return (n, tuple(x), tuple(z))


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    paths = sorted(p for folder in ("data", "variants")
                   for p in (ROOT / "css").glob(f"*/{folder}/*.json")
                   if "checks" in json.loads(p.read_bytes()))
    pairs = {verify_css(p) for p in paths}
    assert (len(paths), len(pairs)) == (14, 13)
    for folder, command in STUDIES:
        print(f"\n{folder} / {command}", flush=True)
        subprocess.run([sys.executable, "-B", command], cwd=ROOT / folder, check=True)
    print("All collection checks passed.")


if __name__ == "__main__":
    main()
