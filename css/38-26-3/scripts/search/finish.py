"""Local walks from the best two starts of each layout campaign."""

from polish import improve


def finish(pool, tbl):
    good = sorted(
        (o for o in pool if o["losses"][1] == 0 and "refine_seed" in o), key=lambda v: v["losses"]
    )
    starts = [o for o in good if "case" not in o][:2] + [o for o in good if "case" in o][:2]
    results = []
    for i in range(48):
        a = starts[i % 4]
        q = improve(a, 388000 + i, 15000, tbl)
        q["walk_seed"] = q["refine_seed"]
        q["walk_steps"] = q["refine_steps"]
        q["refine_seed"] = a["refine_seed"]
        q["refine_steps"] = a["refine_steps"]
        results.append(q)
    return results
