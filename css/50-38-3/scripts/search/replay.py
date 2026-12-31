"""Rebuild archived designs. Pass --full to repeat 40 matching streams, exchange searches and three layout comparisons."""

from pathlib import Path
import json
import argparse
import numpy as np
from layout import trial, prepare, shape
from tip import tip_run
from polish import improve
from pair import sample, permutations, stats, columns
from rotate import basis
from itertools import combinations

ROOT = Path(__file__).resolve().parents[2]


from match import campaign, design
from functools import lru_cache


@lru_cache(6)
def memory(f, seed):
    return campaign(f, seed)


def original(f, seed, ix, word):
    rows = memory(f, seed)
    (row,) = [r for r in rows if (r[3], r[4]) == (ix, word)]
    return design(f, seed, row)


def campaigns():
    total = hits = 0
    low = 100000
    high = 0
    for seed in [*range(503003, 503007), *range(503020, 503023), *range(503030, 503033)]:
        rows, p, q = sample(6 - 2 * (seed % 2), seed, 6500)
        good = [t for t in rows if t[0] == 648]
        total += len(rows)
        hits += len(good)
        if not good:
            continue
        low = min(low, min(t[1] for t in good))
        high = max(high, max(t[2] for t in good))
        if seed == 503003:
            assert rows[0] == (653, 8904, 3603, 267, 330)
    assert (total, hits, low, high) == (1409024, 10010, 8816, 3661)
    print("ordinary and grouped", total, hits, low, high, flush=True)
    from batch import batch
    import batch as batch_module

    batch_module.campaign = memory
    from exchange import run
    from six import run as six_run
    from deep import top
    from ridge import promising

    pool = batch(range(503211, 503223))
    assert len(pool) == 56 and min(o["l3"] for o in pool) == 649
    first = run(pool, 360)
    second = run(top(pool, first), 2300)
    third = six_run(second, 550)
    final = six_run(promising(second, third), 2600)
    assert [s[0]["b2"] for s in (first, second, third, final)] == [3617, 3617, 3617, 3617]
    from wide import wide

    longer = wide(second, final)
    assert longer[0]["b2"] == 3617
    from extra import extended
    import extra

    extra.campaign = memory
    extended_starts = extended(range(503230, 503248))
    assert len(extended_starts) == 104
    ex = run(extended_starts, 600)
    assert ex[0]["b2"] == 3602
    from mixed import run as combined, restart
    from expand import expand
    from extend_more import extend

    starts = pool + extended_starts
    a = combined(starts)
    b = combined(restart(starts, a, 10), 656, 2000, 250)
    c = expand(starts, b)
    e = extend(starts, c)
    assert [v[0]["b2"] for v in [a, b, c, e]] == [3630, 3638, 3641, 3641]
    all_states = e + c + b + a + ex + first
    for group, name in [
        (all_states, "selected"),
        (all_states, "edges"),
        (all_states, "compact"),
        (starts, "outer"),
    ]:
        d = json.loads((ROOT / "data" / (name + ".json")).read_bytes())
        assert any(all(d.get(k) == v for k, v in item.items()) for item in group)
    from again import again

    assert again(final + third)[0]["b2"] == 3617
    from eight import run as four_pairs, seeds

    assert four_pairs(seeds(final + third), 420)[0]["b2"] == 3617
    print("Replayed the constrained construction and all exchange stages.", flush=True)


def compare_layouts(obj, tbl):
    from blocks import prepare_starts
    from comparison import compare
    from finish import finish

    assert len(prepare_starts(obj)) == 1
    for seed, n, ordinary, soft, best in [
        (510000, 24, 2, 24, 276),
        (515000, 48, 3, 48, 276),
        (516000, 48, 6, 48, 276),
    ]:
        pool = compare(dict(obj, shape=7), tbl, seed, n)
        for tip, hard, success in [(False, False, ordinary), (True, False, soft), (True, True, n)]:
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
        "edges",
        "before",
        "precision",
        "selected",
    ]:
        d = json.loads((ROOT / "data" / (name + ".json")).read_bytes())
        f = d["design"]
        if "card" in d:
            item = original(d["shape"], d["stream"], d["sample"], d["word"])
            assert all(
                d[k] == v for k, v in item.items() if k not in ("z", "l3", "l4", "b2", "shape")
            )
            xx, zz = item["x"], item["z"].copy()
        else:
            p, q = permutations(f, d["stream"], d["draws"])
            a = p[d["sample"]].tolist()
            b = q[d["sample"]].tolist()
            assert a == d["permutation"] and b == d["fixed_order"]
            xx, zz = columns(f, a, b, d["word"], d["kind"])
        for step in d.get("switches", []) + d.get("six", []) + d.get("mixed", []):
            for i, j in zip(step[::2], step[1::2]):
                zz[i], zz[j] = zz[j], zz[i]
        x = np.asarray(xx, np.int32)
        tri = np.array(
            [(i, j, k) for i, j, k in combinations(range(50), 3) if x[i] ^ x[j] ^ x[k] == 0],
            np.int32,
        )
        assert xx == d["x"] and zz == d["z"]
        assert stats(x, np.array(zz, np.int32), tri) == (d["l3"], d["l4"], d["b2"])
        h = d["shape"]
        key = tuple(shape(h))
        if key not in cache:
            cache.clear()
            cache[key] = prepare(h)
        if d.get("tip_start"):
            obj = tip_run(
                dict(x=xx, z=zz, shape=h, placed=d["placed"]),
                d["seed"],
                d["steps"],
                cache[key],
                d["hard"],
            )
        else:
            obj = trial(dict(x=xx, z=zz), h, d["seed"], d["steps"], d["penalty"], cache[key])
        for walk in ["refine", "walk"]:
            if walk + "_seed" in d:
                obj = improve(obj, d[walk + "_seed"], d[walk + "_steps"], cache[key])
        assert obj["indices"] == d["indices"] and obj["losses"] == d["losses"]
        if name == "selected":
            if full:
                compare_layouts(dict(x=xx, z=zz, placed=d["placed"]), cache[key])
            from tune import fine

            if full:
                from shapes import DATA, PATCH_IDS
                from patches import patches

                records = patches()
                assert len(records) == 93 and all(
                    records[PATCH_IDS[k]][-1] == DATA[k][0] for k in DATA
                )
            i, inc, T, ex, ey = fine(7)
            assert [i, inc, T, ex, ey] == [1166986, 79, 5760000, 346364, 1042349]
            assert [ex, ey] == d["offset"] and basis([i, inc, 5760000]) == d["integer_basis"]
        assert (
            (np.array(obj["indices"]) @ np.array(d["integer_basis"]) + np.array(d["offset"]))
            / 10 ** d["decimals"]
        ).tolist() == d["coordinates"]
        print(name, "replayed", d["seed"], flush=True)


if __name__ == "__main__":
    main()
