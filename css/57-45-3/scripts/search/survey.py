import pair


def summary(seed, f):
    rows, p, q = pair.sample(f, seed, 1800)
    low = min((r[0] for r in rows), default=1000)
    good = [r for r in rows if r[0] == low]
    best = sorted(good, key=lambda t: (-t[2], t[1], t[3], t[4]))
    short = sorted(good, key=lambda t: (t[1], -t[2], t[3], t[4]))
    print(seed, f, len(rows), low, len(good), rows[:1], best[:1], short[:1], flush=True)
    return [pair.make(r, p, q, f, seed, 1800) for r in rows[:1] + best[:140] + short[:50]]
