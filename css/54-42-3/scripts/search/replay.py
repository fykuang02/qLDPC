"""Replay the archived paths. Use --full to retrace the candidate selection."""

import argparse
from pathlib import Path
import json
from layout import trial, table, shape
from trials import preplace
from pair import columns
from patches import patches, shortlist
from shapes import DATA
from lens import dist
from outer import candidates
from legal import progress
from refine import improve
from expand import expand, select
from assign54 import configs
from survey import summary


def retrace():
    R = patches()
    todo = list(shortlist(R))
    assert len(R) == 53 and len(todo) == 0
    print("Excluded squared diameter 16 on these 53 patches.", flush=True)
    sym = []
    for seed in [*range(543003, 543007), *range(543020, 543023), *range(543030, 543033)]:
        sym.extend(summary(seed, 4))
    assert max(o["b2"] for o in sym if o["l3"] == 812) == 3816
    assert json.loads(json.dumps(list(configs()))) == DATA
    pool = list(candidates())
    assert len(pool) == 150
    short = expand(improve(pool, progress(pool)))
    assert select(short)["l4"] == 12176
    assert max(o["b2"] for o in short) == 3849
    return sym + pool + short


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--full", action="store_true")
    allrows = retrace() if args.parse_args().full else None
    F = Path(__file__).resolve().parents[2] / "data"
    cache = {}
    for P, labels, h, s in DATA:
        assert list(map(list, shape(h))) == P
        for group in labels:
            assert all(len(a) == 2 - (int(i) == s) for i, a in group.items())
            assert len(set(sum(group.values(), []))) == sum(map(len, group.values()))
            for i, u in group.items():
                for j, v in group.items():
                    if dist(P[int(i)], P[int(j)]) > 19:
                        assert all(a & b == 0 for a in u for b in v)
    for name in (
        "initial",
        "connected",
        "recovery",
        "dense",
        "outer",
        "compact",
        "edges",
        "before",
        "precision",
        "selected",
    ):
        o = json.loads((F / (name + ".json")).read_bytes())
        if allrows is not None:
            matches = [
                r
                for r in allrows
                if all(
                    r.get(k) == o.get(k)
                    for k in ("stream", "sample", "word", "x", "z", "mixed", "l3", "l4", "b2")
                )
            ]
            assert matches, name
        if "config" not in o:
            x, z = columns(o["fixed"], o["permutation"], o["fixed_order"], o["word"], o["kind"])
            for move in o.get("mixed", []):
                for a, b in zip(move[::2], move[1::2]):
                    z[a], z[b] = z[b], z[a]
            assert x == o["x"] and z == o["z"]
        h = o["shape"]
        if h not in cache:
            cache[h] = table(h)
        prev = preplace(o, o["route"][0][0]) if o["preplaced"] else None
        for row in o["route"]:
            prev = trial(o, h, cache[h], *row, previous=prev)
        assert prev["indices"] == o["indices"] and prev["losses"] == o["losses"], name
        print(name, "replayed", o["route"][-1][0], flush=True)


if __name__ == "__main__":
    main()
