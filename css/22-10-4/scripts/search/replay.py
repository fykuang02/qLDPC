"""Recreate the five archived layouts with NumPy and Numba, one at a time.

By default, start with the eleven retained pairings in starts.json. Each row
stores the zero-based trial, common quartet count, unit match count and Z labels.
With --full, also repeat the 10,000 partial assignments and check this input.
Both modes repeat two switch rounds and the five recorded annealing runs.
They skip the other layout seeds and use the archived six-decimal lattice basis.
Run ../check.py separately for the physical layout and certificate checks.
"""

import argparse
import json
from pathlib import Path

from pairings import quartets, regenerate, seed_labels, switch_rounds
from placement import optimize, place, reselect


HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / "data"


def check_start(x, row):
    trial, common, shared, z = row
    assert 0 <= trial < 2000 and sorted(z) == x
    assert len(set(quartets(x)) & set(quartets(z))) == common
    assert sum(a.bit_count() == b.bit_count() == 1 for a, b in zip(x, z)) == shared
    for i in range(6):
        for j in range(6):
            assert sum(((a >> i) & (b >> j) & 1) for a, b in zip(x, z)) % 2 == 0


def reproduce(name, x, z, seed, steps, bias, heat):
    raw_cost, obj = place(x, z, seed, steps, bias, heat)
    result = reselect(obj, by_bridge=name == "bridges")
    assert result is not None, (name, "no connected basis")
    if name == "selected":
        result = optimize(result)
        assert result[1]["swaps"] == [[6, 18]]
    score, design = result
    design["layers"] = 1
    design["coordinates"] = [
        [(144143 * i - 784910 * j) / 10**6, (989557 * i + 619610 * j) / 10**6]
        for i, j in design["indices"]
    ]
    archived = json.loads((DATA / f"{name}.json").read_bytes())
    assert design.keys() == archived.keys(), (name, design.keys(), archived.keys())
    for field, value in design.items():
        assert value == archived[field], (name, field, value, archived[field])
    incidence, bridges, fragile, neg_edges, diameter_sq = score
    qx, qz = (set(quartets(design[key])) for key in ("x", "z"))
    l5 = sum(len(set(u) & set(v)) == 3 for u in qx for v in qz)
    print(
        f"{name} matches archive, seed={seed} annealing_cost={raw_cost} "
        f"L4={504 + len(qx & qz)} L5={l5} incidences={incidence} "
        f"bridges={bridges} checks_with_bridges={fragile} "
        f"edges={-neg_edges} diameter_squared={diameter_sq}",
        flush=True,
    )


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="also regenerate the eleven pairings")
    args = parser.parse_args()
    x = seed_labels()
    starts = json.loads((HERE / "starts.json").read_bytes())
    assert len(starts) == 11
    if args.full:
        generated = regenerate(x)
        assert generated == starts, "Sample differs from starts.json"
        starts = generated
    for row in starts:
        check_start(x, row)
    ranked = switch_rounds(x, starts)
    assert len(ranked) == 483 and ranked[0][0] == 642
    assert sum(count == 642 for count, _ in ranked) == 102
    # Index the full sorted list before restricting to its best score.
    reproduce("initial", x, starts[0][3], 222005, 14000, 2, 48)
    reproduce("paired", x, starts[1][3], 222102, 14000, 2, 48)
    reproduce("balanced", x, ranked[61][1], 224610, 18000, 12, 68)
    reproduce("bridges", x, ranked[57][1], 224570, 18000, 12, 68)
    reproduce("selected", x, ranked[1][1], 227010, 23000, 110, 100)


if __name__ == "__main__":
    main()
