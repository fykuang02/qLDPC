"""Wider constrained survey, retaining one orientation per sampled pairing."""

from match import campaign, design


def extended(seeds):
    total = 0
    rows = []
    for s in seeds:
        h = (s - 503230) // 2
        rec = campaign(h, s)
        total += len(rec)
        sortedrows = sorted(rec, key=lambda t: (t[0], -t[2], t[1], t[3], t[4]))
        keep = {}
        for r in sortedrows:
            if r[0] > 664:
                break
            keep.setdefault(r[3], r)
        rows.extend(design(h, s, r) for r in list(keep.values())[:12])
        print(s, h, len(rec), len(keep), sortedrows[0][:5] if rec else None, flush=True)
    print("expanded survey", total, len(rows), flush=True)
    return rows
