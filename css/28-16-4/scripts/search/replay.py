"""Regenerate the six archived designs. Optional sweep covers all 7,139 assignments."""

from pathlib import Path
from collections import Counter
from argparse import ArgumentParser
from itertools import combinations
import json
import numpy as np
from enumerate_css import run
from orbit import X, family
from placement import place
from stars import groups
from pack import scores, info, pack
from ideal import target
from bridges import improve
from grid import search

ROOT = Path(__file__).resolve().parents[2]


def check(name, obj, basis):
    expected = json.loads((ROOT / "data" / (name + ".json")).read_bytes())
    got = {key: obj[key] for key in ("x", "z", "seed", "layers", "indices")}
    got["basis_millionths"] = basis
    got["coordinates"] = (np.array(obj["indices"]) @ np.array(basis) / 10**6).tolist()
    assert got == expected, (name, [k for k in got if expected.get(k) != got[k]])
    print(name, "reproduced", flush=True)


def yy(z):
    return len({a ^ b for a, b in combinations([(x << 5) | v for x, v in zip(X, z)], 2)})


def exhaustive(data, loss):
    winners = []
    count = 0
    for index, (a, b) in enumerate(data):
        _, gs = groups(a, b)
        assert len(gs) < 100
        batch = [pack(a, b, g, 286000 + 100 * index + i, loss) for i, g in enumerate(gs)]
        count += len(batch)
        if batch:
            winners.append(min(batch, key=lambda t: t["cost"]))
    winners.sort(key=lambda t: t["cost"])
    assert (len(winners), count) == (302, 7139)
    polished = [improve(v, 12) for v in winners[:6]]
    key, best = min(polished, key=lambda v: v[0])
    assert key == (152, 0, 0, -235) and best["seed"] == 294716
    print("Best of", count, "assignments", best["seed"], key)
    return best


def main(all_layouts):
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    first, orders = family()
    hist = Counter(yy(v) for v in orders)
    assert hist == {351: 6552, 354: 216}
    data = run()
    assert len(data) == 302
    loss = scores(info())

    def packed(index, star):
        a, b = data[index]
        _, gs = groups(a, b)
        return pack(a, b, gs[star], 286000 + 100 * index + star, loss)

    key, winner = improve(packed(87, 16), 12)
    assert key == (152, 0, 0, -235)
    if all_layouts:
        assert winner == exhaustive(data, loss)
    solutions = search(np.array(winner["indices"]), 10**6)
    stable = solutions[2][1]
    check("initial", target(X, first, 288001), stable)
    check("minimum", target(X, orders[0], 288002), stable)
    top = [v for v in orders if yy(v) == 354]
    assert top[9] == orders[536]
    connected = place([32 + t for t in X], [32 + t for t in top[9]], 284009, 2, 9, 11500, 68)
    check("connected", connected, stable)
    check("packed", packed(0, 4), stable)
    check("precision", winner, solutions[0][1])
    check("selected", winner, stable)


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--all-layouts", action="store_true", help="Repeat the final placement sweep.")
    main(p.parse_args().all_layouts)
