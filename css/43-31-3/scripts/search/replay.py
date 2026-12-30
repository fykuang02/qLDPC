"""Rebuild archived designs. Pass --full to repeat all 54 matching streams and three layout comparisons."""

from pathlib import Path
import json
import argparse
import numpy as np
from layout import trial, prepare, shape
from graph import dist
from tip import tip_run
from polish import improve
from pair import sample, permutations, stats, columns
from rotate import basis, angle_scan
from itertools import combinations

ROOT = Path(__file__).resolve().parents[2]


from sym import campaign, design
from functools import lru_cache


@lru_cache(1)
def rebuilt_selected():
    rows = campaign(2, 433112)
    (row,) = [r for r in rows if (r[3], r[4]) == (200537, 397576)]
    return design(2, 433112, row)


def campaigns():
    total = hits = 0
    low = 100000
    high = 0
    for seed in [*range(433003, 433009), *range(433020, 433023), *range(433030, 433033)]:
        rows, p, q = sample(seed % 3, seed, 40000)
        good = [t for t in rows if t[0] == 406]
        total += len(rows)
        hits += len(good)
        low = min(low, min(t[1] for t in good))
        high = max(high, max(t[2] for t in good))
        if seed == 433003:
            assert rows[0] == (414, 4768, 3204, 412, 142)
    assert (total, hits, low, high) == (2060288, 77720, 4705, 3296)
    print("ordinary and grouped", total, hits, low, high, flush=True)
    total = hits = high = 0
    for seed in range(433101, 433143):
        rec = campaign(seed % 3, seed)
        total += len(rec)
        good = [r for r in rec if r[0] == 406]
        hits += len(good)
        high = max(high, max(t[2] for t in good))
        if seed % 10 == 0:
            print("outer assignments through", seed, flush=True)
    assert (total, hits, high) == (76020, 1204, 3266)
    print("outer assignments", total, hits, high, flush=True)


def compare_layouts(obj, tbl):
    from blocks import starts
    from comparison import compare
    from finish import finish

    assert len(starts(tuple(obj["x"]), tuple(obj["z"]), 9007, 48, 20000)) == 4
    for seed, n, ordinary, best in [
        (440000, 24, 0, 171),
        (443000, 64, 1, 171),
        (444000, 64, 3, 170),
    ]:
        pool = compare(dict(obj, shape=9007, limit=48, budget=20000), tbl, seed, n)
        for tip, hard, success in [(False, False, ordinary), (True, False, n), (True, True, n)]:
            good = [
                o
                for o in pool
                if o.get("tip_start", False) == tip
                and o.get("hard", False) == hard
                and not o["losses"][1]
            ]
            assert sum("refine_seed" not in o for o in good) == success
        pool += finish(pool, tbl)
        assert min(o["losses"][0] for o in pool if not o["losses"][1]) == best


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    full = parser.parse_args().full
    if full:
        campaigns()
    cache = {}
    for name in ["initial", "connected", "recovery", "dense", "before", "precision", "selected"]:
        d = json.loads((ROOT / "data" / (name + ".json")).read_bytes())
        f = d["design"]
        if "card" in d:
            item = rebuilt_selected()
            assert all(d[k] == v for k, v in item.items())
            a, b = item["permutation"], item["fixed_order"]
        else:
            p, q = permutations(f, d["stream"], d["draws"])
            a = p[d["sample"]].tolist()
            b = q[d["sample"]].tolist()
        assert a == d["permutation"] and b == d["fixed_order"]
        xx, zz = columns(f, a, b, d["word"])
        x = np.asarray(xx, np.int32)
        tri = np.array(
            [(i, j, k) for i, j, k in combinations(range(43), 3) if x[i] ^ x[j] ^ x[k] == 0],
            np.int32,
        )
        assert xx == d["x"] and zz == d["z"]
        assert stats(x, np.array(zz, np.int32), tri) == (d["l3"], d["l4"], d["b2"])
        h = d["shape"]
        if h not in cache:
            cache[h] = prepare(h)
        if d.get("tip_start"):
            obj = tip_run(
                dict(x=xx, z=zz, shape=h, limit=d.get("limit", 12), budget=d.get("budget", 900)),
                d["seed"],
                d["steps"],
                cache[h],
                d["hard"],
            )
        else:
            obj = trial(dict(x=xx, z=zz), h, d["seed"], d["steps"], d["penalty"], cache[h])
        for key in ["refine", "walk"]:
            if key + "_seed" in d:
                obj = improve(obj, d[key + "_seed"], d[key + "_steps"], cache[h])
        assert obj["indices"] == d["indices"] and obj["losses"] == d["losses"]
        if name == "selected":
            if full:
                compare_layouts(dict(x=xx, z=zz), cache[h])
            pts = shape(h)
            edges = np.asarray(
                [
                    (i, j)
                    for i, a in enumerate(pts)
                    for j, b in enumerate(pts)
                    if i > j and dist(a, b) == 1
                ]
            )
            params = angle_scan(np.asarray(pts), edges, np.arange(10, 220), 960000)[-1]
            assert params.tolist() == [376503, 94, 960000]
            assert basis(params) == d["integer_basis"]
        assert (
            np.array(obj["indices"]) @ np.array(d["integer_basis"]) / 10 ** d["decimals"]
        ).tolist() == d["coordinates"]
        print(name, "replayed", d["seed"], flush=True)


if __name__ == "__main__":
    main()
