from sym import campaign, design


def batch(seeds):
    total = 0
    rows = []
    for s in seeds:
        f = 4 if s % 2 else 6
        rec = campaign(f, s)
        total += len(rec)
        good = sorted((t for t in rec if t[0] == 450), key=lambda t: (-t[2], t[1], t[3], t[4]))
        rows.extend(design(f, s, r) for r in good)
        print(s, len(rec), len(good), good[0][:5] if good else None, flush=True)
    print(
        "outer",
        total,
        len(rows),
        max(t["b2"] for t in rows),
        min(t["l4"] for t in rows),
        flush=True,
    )
    return rows
