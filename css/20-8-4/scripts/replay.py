"""Replay the archived candidates, optionally repeating the entire placement study."""

import argparse
import json
from pathlib import Path
from labels import sets, quad, quads, spectrum
from sample import pool
from cyclic import cyclic
from place import study
from flex import adapt
from rank import rank, refine
from polish import study as polish
from continuous import refine as fit

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / "data" / (name + ".json")).read_bytes())


def fixed(x, z, i, seed):
    h, indices = study(x, z, seed, 13, 50000)
    return dict(x=x, z=z, indices=indices, meta=[i, seed, *h])


def compare(name, obj):
    saved = load(name)
    assert all(obj[k] == saved[k] for k in ("x", "z", "indices", "seed"))
    print("Reproduced", name, saved["seed"])


def main(full):
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    labs, n = sets()
    assert n == 330 and len(labs) == 4
    assert [quad(x) for x in labs] == [169, 165, 165, 165]
    assert [min(spectrum(x)) for x in labs] == [6, 8, 8, 8]
    for phase in range(6):
        x, z = cyclic(phase)
        assert len(quads(x) & quads(z)) == 29
    data = pool()
    assert data.shape == (5, 25)
    pairs = [(labs[row[1]], row[5:].tolist()) for row in data]
    assert data[:, 0].tolist() == [10593, 579, 9878, 8038, 3145]
    x, z = cyclic(0)
    _, points = study(x, z, 204000, 13, 50000)
    compare("cyclic", dict(x=x, z=z, indices=points, seed=204000))
    for name, i in [("fixed", 1), ("selected", 2), ("redundant", 1)]:
        x, z = pairs[i]
        seed = load(name)["seed"]
        if name == "fixed":
            origin = "anneal13"
            v = fixed(x, z, i, seed)
        else:
            origin = "flex13"
            v = adapt(x, z, seed, 13, 40000)
            v["index"] = i
        _, obj = refine(v, origin, 13)
        compare(name, obj)
    x, z = pairs[3]
    v = adapt(x, z, 202325)
    saved = load("compact")
    assert v["indices"] == saved["starting_indices"]
    assert v["x"] == saved["x"] and v["z"] == saved["z"]
    r, pt = fit(v)
    assert abs(r - 3.50434570754) < 1.0e-5
    print("Compact fit before spacing margin", r)
    if not full:
        return
    for a in range(6):
        x, z = cyclic(a)
        for j in range(16):
            study(x, z, 204000 + 100 * a + j, 13, 50000)
    groups = []
    for mode, base, count, lim, steps in [
        ("anneal13", 201000, 100, 13, 50000),
        ("flex", 202000, 36, 12, 25000),
        ("flex13", 203000, 72, 13, 40000),
    ]:
        group = []
        for i, (x, z) in enumerate(pairs):
            for j in range(count):
                seed = base + 100 * i + j
                if mode == "anneal13":
                    obj = fixed(x, z, i, seed)
                else:
                    obj = adapt(x, z, seed, lim, steps)
                    obj["index"] = i
                group.append(obj)
        print(mode, len(group), flush=True)
        groups.append((mode, group))
    rows = rank(groups)
    assert len(rows) == 189
    assert not any(refine(obj, mode, 12) for mode, group in groups for obj in group)
    improved = polish(rows)
    assert improved[0][0] == (29, 12, -119, 13)
    compare("selected", improved[0][1])
    layouts = [obj for _, obj in rows] + groups[1][1]
    best = min((fit(obj)[0], obj["seed"]) for obj in layouts)
    assert best[1] == 202325 and abs(best[0] - r) < 1.0e-5
    print("Full placement search verified.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    main(parser.parse_args().full)
