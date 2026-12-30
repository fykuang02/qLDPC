"""Rebuild archived designs. Pass --full to repeat all four matching streams."""

from pathlib import Path
import json
import argparse
import numpy as np
from layout import trial, prepare, shape
from graph import dist
from tip import tip_run
from polish import improve
from pair import sample, table, number, stats, columns
from rotate import basis, angle_scan
from itertools import combinations

ROOT = Path(__file__).resolve().parents[2]


def campaigns():
    summary = []
    frontier = []
    for stream in range(392703, 392707):
        results, _ = sample(seed=stream)
        good = [t for t in results if t[0] == 322]
        best = min(good, key=lambda t: (-t[2], t[1], t[3], t[4]))
        short = min(t[1] for t in good)
        summary.append((len(results), len(good)))
        print(stream, len(results), len(good), best, short, flush=True)
        frontier.append((best, short))
        del results, good
    assert summary == [(231903, 56902), (269212, 73518), (236363, 71225), (276019, 71177)]
    assert min(t[1] for t in frontier) == 3156
    assert max(t[0][2] for t in frontier) == 2874
    assert frontier[1][0] == (322, 3198, 2874, 855, 117872)


def compare_layouts(obj, tbl):
    from blocks import stems
    from comparison import compare
    from finish import finish

    v = stems(tuple(obj["x"]), tuple(obj["z"]))
    assert len(v) == 354 and sum(len(e[-1]) for e in v) == 2409
    pool = compare(obj, tbl, 396000, 64)
    for tip, hard, success, loss in [
        (False, False, 1, 202),
        (True, False, 59, 199),
        (True, True, 64, 201),
    ]:
        good = [
            o
            for o in pool
            if o.get("tip_start", False) == tip
            and o.get("hard", False) == hard
            and not o["losses"][1]
        ]
        assert sum("refine_seed" not in o for o in good) == success
        assert min(o["losses"][0] for o in good) == loss
    assert min(o["losses"][0] for o in finish(pool, tbl) if not o["losses"][1]) == 194


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    full = parser.parse_args().full
    if full:
        campaigns()
    cache = {}
    T, x = table()
    tri = np.array(
        [(i, j, k) for i, j, k in combinations(range(39), 3) if x[i] ^ x[j] ^ x[k] == 0], np.int32
    )
    for name in ["initial", "connected", "recovery", "dense", "before", "precision", "selected"]:
        d = json.loads((ROOT / "data" / (name + ".json")).read_bytes())
        rng = np.random.default_rng(d.get("stream", 392703))
        for _ in range(d["sample"] + 1):
            p = rng.permutation(13)
        assert p.tolist() == d["permutation"]
        s = number(d["word"])
        assert s == d["shifts"]
        parity = 0
        for i, v in enumerate(s):
            parity ^= int(T[i, p[i], v])
        assert parity == 0
        xx, zz = columns(p.tolist(), s)
        assert xx == d["x"] and zz == d["z"]
        assert stats(x, np.array(zz, np.int32), tri) == (d["l3"], d["l4"], d["b2"])
        h = d["shape"]
        if h not in cache:
            cache[h] = prepare(h)
        if d.get("tip_start"):
            obj = tip_run(dict(x=xx, z=zz), d["seed"], d["steps"], cache[h], d["hard"])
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
            params = angle_scan(np.asarray(pts), edges, np.arange(40, 71), 960000)[-1]
            assert params.tolist() == [376503, 55, 960000]
            assert basis(params) == d["integer_basis"]
        assert (
            np.array(obj["indices"]) @ np.array(d["integer_basis"]) / 10 ** d["decimals"]
        ).tolist() == d["coordinates"]
        print(name, "replayed", d["seed"], flush=True)


if __name__ == "__main__":
    main()
