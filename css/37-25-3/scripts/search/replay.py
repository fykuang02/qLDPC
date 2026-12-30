"""Rebuild archived designs. Pass --full to repeat all four matching streams."""

from pathlib import Path
import json
import argparse
import numpy as np
from layout import trial, prepare, shape
from graph import dist
from corners import trial_corners
from polish import improve
from pair import sample, table, number, stats, columns
from rotate import basis, angle_scan
from itertools import combinations

ROOT = Path(__file__).resolve().parents[2]


def campaigns():
    summary = []
    frontier = []
    for stream in range(372503, 372507):
        results, _ = sample(seed=stream)
        good = [t for t in results if t[0] == 274]
        best = min(good, key=lambda t: (-t[2], t[1], t[3], t[4]))
        short = min(t[1] for t in good)
        summary.append((len(results), len(good)))
        print(stream, len(results), len(good), best, short, flush=True)
        frontier.append((best, short))
        del results, good
    assert summary == [(214590, 62433), (207381, 63924), (213087, 58431), (234471, 67458)]
    assert min(t[1] for t in frontier) == 2536
    assert max(t[0][2] for t in frontier) == 2704
    assert frontier[2][0] == (274, 2545, 2704, 1546, 23656)


def compare_layouts(obj, tbl):
    regular = []
    for j in range(91):
        penalty = [0, 0, 0, 0, 7, 30, 45, 0, 0, 0, 5, 1, 0][j % 13]
        regular.append(trial(obj, 0, 376000 + j, 22000, penalty, tbl))
    corners = [trial_corners(obj, 381000 + i, 18000, tbl) for i in range(72)]
    for runs, n, limit, refinements, seed, steps, expected in [
        (regular, 5, 6, 60, 379000, 16000, 218),
        (corners, 66, 10, 40, 382000, 24000, 215),
    ]:
        good = sorted((o for o in runs if not o["losses"][1]), key=lambda t: t["losses"])
        assert len(good) == n
        starts = good[:limit]
        refined = [
            improve(starts[i % len(starts)], seed + i, steps, tbl) for i in range(refinements)
        ]
        assert min(o["losses"][0] for o in refined if not o["losses"][1]) == expected
        print("Diameter target met", n, "of", len(runs), "best refined loss", expected, flush=True)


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
        [(i, j, k) for i, j, k in combinations(range(37), 3) if x[i] ^ x[j] ^ x[k] == 0], np.int32
    )
    for name in ["initial", "connected", "recovery", "dense", "before", "precision", "selected"]:
        d = json.loads((ROOT / "data" / (name + ".json")).read_bytes())
        rng = np.random.default_rng(d.get("stream", 372503))
        for _ in range(d["sample"] + 1):
            p = rng.permutation(12)
        assert p.tolist() == d["permutation"]
        s = number(d["word"])
        assert s == d["shifts"]
        parity = 7
        for i, v in enumerate(s):
            parity ^= int(T[i, p[i], v])
        assert parity == 0
        xx, zz = columns(p.tolist(), s)
        assert xx == d["x"] and zz == d["z"]
        assert stats(x, np.array(zz, np.int32), tri) == (d["l3"], d["l4"], d["b2"])
        h = d["shape"]
        if h not in cache:
            cache[h] = prepare(h)
        if d.get("corner_start"):
            obj = trial_corners(dict(x=xx, z=zz), d["seed"], d["steps"], cache[h])
        else:
            obj = trial(dict(x=xx, z=zz), h, d["seed"], d["steps"], d["penalty"], cache[h])
        if "refine_seed" in d:
            obj = improve(obj, d["refine_seed"], d["refine_steps"], cache[h])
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
            params = angle_scan(np.asarray(pts), edges, np.arange(5, 51, 5), 480000)[-1]
            assert params.tolist() == [188252, 45, 480000]
            assert basis(params) == d["integer_basis"]
        assert (
            np.array(obj["indices"]) @ np.array(d["integer_basis"]) / 10 ** d["decimals"]
        ).tolist() == d["coordinates"]
        print(name, "replayed", d["seed"], flush=True)


if __name__ == "__main__":
    main()
