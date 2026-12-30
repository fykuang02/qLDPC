"""Rebuild archived designs. Pass --full to repeat all fourteen matching streams and both layout comparisons."""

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


def campaigns():
    total = hits = 0
    low = 100000
    high = 0
    for seed in [*range(423003, 423009), *range(423030, 423038)]:
        f = 4 if seed in (423004, 423006, 423008) else 2
        rows, p, q = sample(f, seed, 40000)
        good = [t for t in rows if t[0] == 388]
        total += len(rows)
        hits += len(good)
        low = min(low, min(t[1] for t in good))
        high = max(high, max(t[2] for t in good))
        if seed == 423037:
            assert (388, 4357, 3113, 37705, 106438) in good
        if seed == 423003:
            assert rows[0] == (390, 4336, 3108, 25, 471)
    assert (total, hits, low, high) == (1964032, 120662, 4283, 3153)
    print(total, hits, low, high)


def compare_layouts(obj, tbl):
    from blocks import starts
    from comparison import compare
    from finish import finish

    for seed, limit, budget, n, ordinary, best in [
        (422000, 12, 900, 32, 0, 176),
        (426000, 768, 9500, 48, 1, 167),
    ]:
        assert len(starts(tuple(obj["x"]), tuple(obj["z"]), 3, limit, budget)) == limit
        pool = compare(dict(obj, shape=3, limit=limit, budget=budget), tbl, seed, n)
        for tip, hard, success in [(False, False, ordinary), (True, False, n), (True, True, n)]:
            good = [
                o
                for o in pool
                if o.get("tip_start", False) == tip
                and o.get("hard", False) == hard
                and not o["losses"][1]
            ]
            assert sum("refine_seed" not in o for o in good) == success
        assert min(o["losses"][0] for o in finish(pool, tbl) if not o["losses"][1]) == best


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
        f = d["fixed"]
        p, q = permutations(f, d["stream"], d["draws"])
        a = p[d["sample"]].tolist()
        b = q[d["sample"]].tolist()
        assert a == d["permutation"] and b == d["fixed_order"]
        xx, zz = columns(f, a, b, d["word"])
        x = np.asarray(xx, np.int32)
        tri = np.array(
            [(i, j, k) for i, j, k in combinations(range(42), 3) if x[i] ^ x[j] ^ x[k] == 0],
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
        elif d.get("relaxed"):
            from dense import relaxed, relaxed_table

            obj = relaxed(dict(x=xx, z=zz), d["seed"], relaxed_table(cache[h]), d["steps"])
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
            params = angle_scan(np.asarray(pts), edges, np.arange(10, 126), 960000)[-1]
            assert params.tolist() == [376503, 55, 960000]
            assert basis(params) == d["integer_basis"]
        assert (
            np.array(obj["indices"]) @ np.array(d["integer_basis"]) / 10 ** d["decimals"]
        ).tolist() == d["coordinates"]
        print(name, "replayed", d["seed"], flush=True)


if __name__ == "__main__":
    main()
