"""Rebuild archived designs. Pass --full to repeat 42 matching streams, exchange searches and three layout comparisons."""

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


@lru_cache(6)
def original(f, seed, ix, word):
    rows = campaign(f, seed)
    (row,) = [r for r in rows if (r[3], r[4]) == (ix, word)]
    return design(f, seed, row)


def campaigns():
    total = hits = 0
    low = 100000
    high = 0
    for seed in [*range(443003, 443009), *range(443020, 443024), *range(443030, 443034)]:
        rows, p, q = sample(4 if seed % 2 else 6, seed, 40000)
        good = [t for t in rows if t[0] == 450]
        total += len(rows)
        hits += len(good)
        low = min(low, min(t[1] for t in good))
        high = max(high, max(t[2] for t in good))
        if seed == 443003:
            assert rows[0] == (456, 5242, 3198, 1005, 84)
    assert (total, hits, low, high) == (1867776, 20350, 5212, 3269)
    print("ordinary and grouped", total, hits, low, high, flush=True)
    from batch import batch
    from exchange import run
    from six import run as six_run
    from deep import top
    from ridge import promising

    pool = batch(range(443101, 443129))
    assert len(pool) == 239 and max(o["b2"] for o in pool) == 3252
    first = run(pool, 180)
    second = run(top(pool, first), 3000)
    third = six_run(second, 1200)
    final = six_run(promising(second, third), 6000)
    assert [s[0]["b2"] for s in (first, second, third, final)] == [3262, 3262, 3271, 3276]
    for group, name in [(final, "selected"), (third, "compact"), (pool, "outer")]:
        d = json.loads((ROOT / "data" / (name + ".json")).read_bytes())
        assert any(all(d.get(k) == v for k, v in item.items()) for item in group)
    print("Replayed the constrained construction and all four exchange stages.", flush=True)


def compare_layouts(obj, tbl):
    from blocks import starts
    from comparison import compare
    from finish import finish

    assert len(starts(tuple(obj["x"]), tuple(obj["z"]), 9007, 48, 20000)) == 36
    for seed, n, ordinary, best in [
        (460000, 24, 1, 147),
        (463000, 64, 1, 147),
        (464000, 64, 1, 146),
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
    for name in [
        "initial",
        "connected",
        "recovery",
        "dense",
        "outer",
        "compact",
        "before",
        "precision",
        "selected",
    ]:
        d = json.loads((ROOT / "data" / (name + ".json")).read_bytes())
        f = d["design"]
        if "card" in d:
            item = original(f, d["stream"], d["sample"], d["word"])
            assert all(d[k] == v for k, v in item.items() if k not in ("z", "l3", "l4", "b2"))
            a, b = item["permutation"], item["fixed_order"]
        else:
            p, q = permutations(f, d["stream"], d["draws"])
            a = p[d["sample"]].tolist()
            b = q[d["sample"]].tolist()
        assert a == d["permutation"] and b == d["fixed_order"]
        xx, zz = columns(f, a, b, d["word"])
        for step in d.get("switches", []) + d.get("six", []):
            for i, j in zip(step[::2], step[1::2]):
                zz[i], zz[j] = zz[j], zz[i]
        x = np.asarray(xx, np.int32)
        tri = np.array(
            [(i, j, k) for i, j, k in combinations(range(44), 3) if x[i] ^ x[j] ^ x[k] == 0],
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
            from tune import run

            if full:
                params = angle_scan(
                    np.asarray(pts),
                    edges,
                    np.asarray(
                        [10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 94]
                    ),
                    5760000,
                )[-1]
                assert params.tolist() == [753006, 94, 5760000]
            i, inc, ex, ey = run()
            assert [i, inc, ex, ey] == [752988, 81, 13564, 105980]
            assert [ex, ey] == d["offset"] and basis([i, inc, 5760000]) == d["integer_basis"]
        assert (
            (np.array(obj["indices"]) @ np.array(d["integer_basis"]) + np.array(d["offset"]))
            / 10 ** d["decimals"]
        ).tolist() == d["coordinates"]
        print(name, "replayed", d["seed"], flush=True)


if __name__ == "__main__":
    main()
