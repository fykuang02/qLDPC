from layout import trial
from tip import tip_run
from polish import improve


def compare(obj, tbl, seed, n):
    out = []
    for j in range(1 if seed >= 404000 else 3):
        if not j:
            runs = [trial(obj, 0, seed + i, 18000, 0, tbl) for i in range(n)]
        else:
            runs = [tip_run(obj, seed + i, 18000, tbl, j == 2) for i in range(n)]
        good = sorted((o for o in runs if not o["losses"][1]), key=lambda t: t["losses"])
        out += runs
        if not good:
            print(seed, j, 0, flush=True)
            continue
        starts = good[:8]
        results = [
            improve(starts[i % len(starts)], seed + 100 * (j + 1) + i, 23000, tbl)
            for i in range(n // 2)
        ]
        out += results
        top = sorted((o for o in results if not o["losses"][1]), key=lambda t: t["losses"])
        print(
            seed,
            j,
            len(good),
            len(top),
            [(v["losses"], v["seed"], v.get("refine_seed")) for v in good[:1] + top[:2]],
            flush=True,
        )
    return out




def contenders(data):
    candidates = [o for obj in data for o in obj["choices"]]
    return sorted(candidates, key=lambda t: (-t["b2"], t["l4"]))[:5] + [
        data[0]["first"],
        data[2]["best"],
        data[3]["best"],
    ]
