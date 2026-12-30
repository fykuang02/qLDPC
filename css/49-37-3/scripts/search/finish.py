"""Refine the most connected layouts by repeated walks."""

from polish import improve


def finish(pool, tbl):
    good = sorted(
        (o for o in pool if not o["losses"][1] and "refine_seed" in o), key=lambda v: v["losses"]
    )
    starts = good[:8]
    out = []
    for i in range(64):
        a = starts[i % len(starts)]
        q = improve(a, 499000 + i, 31000, tbl)
        q["walk_seed"] = q["refine_seed"]
        q["walk_steps"] = q["refine_steps"]
        q["refine_seed"] = a["refine_seed"]
        q["refine_steps"] = a["refine_steps"]
        out.append(q)
    return out
