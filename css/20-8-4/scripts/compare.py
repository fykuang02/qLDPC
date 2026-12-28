"""Compare the physical weight-four counts with the earlier CSS entry.

Pass a local copy of codes/20-8-4.json from QEC Challenge commit
b8efcab5e9337b3dfc8c91b7152a05219c3dfbc4. The file stays outside this archive.
"""

import argparse
import hashlib
import json
from pathlib import Path
from check import kernel_sets, read, supports


def span(rows):
    out = {0}
    for row in rows:
        value = sum(1 << i for i in row)
        out |= {v ^ value for v in out}
    assert len(out) == 64
    return out


def compare(rows):
    qs = []
    group = []
    for side in "XZ":
        g = span(rows[side])
        cols = [sum(1 << j for j, row in enumerate(rows[side]) if i in row) for i in range(20)]
        assert not any(kernel_sets(cols, w) for w in (1, 2, 3))
        qs.append(kernel_sets(cols, 4))
        group.append(g)
    assert all((u & v).bit_count() % 2 == 0 for u in group[0] for v in group[1])
    weight = max(len(row) for side in rows.values() for row in side)
    mixed = len(qs[0] & qs[1])
    stabilizers = sum((u | v).bit_count() == 4 for u in group[0] for v in group[1])
    logical = sum(map(len, qs)) + mixed - stabilizers
    return weight, logical, mixed, stabilizers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("earlier", type=Path)
    path = parser.parse_args().earlier
    earlier = json.loads(path.read_bytes())
    raw = json.dumps(earlier["checks"], sort_keys=True, separators=(",", ":")).encode()
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == "aa5e9451a6e6f497a02c4bbc8079984b5c90b80aff22d3baf740c69d5aa270c6"
    assert earlier["code_type"] == "CSS" and (
        earlier["n"],
        earlier["k"],
        earlier["distance"]["d"],
    ) == (20, 8, 4)
    selected = read("data/selected.json")
    new = {s: supports(selected[s.lower()]) for s in "XZ"}
    for name, rows in [("Earlier", earlier["checks"]), ("Selected", new)]:
        w, L, m, s = compare(rows)
        assert (w, L, m, s) == ((10, 495, 165, 0) if name == "Earlier" else (8, 330, 0, 0))
        print(
            f"{name}: maximum weight={w} L4={L} mixed commuting={m} stabilizers of weight four={s}"
        )


if __name__ == "__main__":
    main()
