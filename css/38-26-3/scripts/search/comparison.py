from layout import trial
from corners import trial_corners, choices, eligible
from polish import improve


def explore(obj, tbl, base):
    x, z = tuple(obj["x"]), tuple(obj["z"])
    n = len(choices(x, z))
    print("blocks, cases", len(eligible(x, z)), n, flush=True)
    m = min(n, 56)
    regular = [trial(obj, 0, base + i, 18000, 0, tbl) for i in range(m)]
    corners = [trial_corners(obj, base + i, 18000, tbl, i * n // m) for i in range(m)]
    out = []
    for j, runs in enumerate([regular, corners]):
        good = sorted((o for o in runs if not o["losses"][1]), key=lambda t: t["losses"])
        if not good:
            print("none", j, flush=True)
            out.extend(runs)
            continue
        starts = good[:8]
        refined = [
            improve(starts[i % len(starts)], base + 100 * (j + 1) + i, 23000, tbl)
            for i in range(32)
        ]
        top = sorted((o for o in refined if not o["losses"][1]), key=lambda t: t["losses"])
        print(
            j,
            len(good),
            len(top),
            [
                (v["losses"], v["seed"], v.get("case"), v.get("refine_seed"))
                for v in good[:2] + top[:2]
            ],
            flush=True,
        )
        out.extend(runs + refined)
    return out
