from match import campaign, design


def batch(seeds):
    total = 0
    rows = []
    for s in seeds:
        f = 5 if s % 2 else 13
        rec = campaign(f, s)
        total += len(rec)
        good = sorted(
            (t for t in rec if t[0] <= 498), key=lambda t: (t[0], -t[2], t[1], t[3], t[4])
        )
        rows.extend(design(f, s, r) for r in good[:30])
        print(s, len(rec), len(good), good[0][:5] if good else None, flush=True)
    best = [t for t in rows if t["l3"] == 492]
    print(
        "outer",
        total,
        len(rows),
        len(best),
        max((t["b2"] for t in best), default=0),
        min((t["l4"] for t in best), default=None),
        flush=True,
    )
    return rows
