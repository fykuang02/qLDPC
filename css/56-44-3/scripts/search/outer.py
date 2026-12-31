from match import campaign, design
from shapes import DATA


def candidates(n=1350000, keep=10):
    for j in range(len(DATA) * 9):
        h = (j // 3) % len(DATA)
        seed = 563300 + j
        out = campaign(h, seed, n)
        choices = sorted(out, key=lambda o: (o[0], -o[2], o[1], o[3], o[4]))
        print(h, seed, len(out), choices[0][:3] if choices else None, flush=True)
        seen = set()
        for o in choices:
            if o[3] in seen:
                continue
            yield design(h, seed, o, n)
            seen.add(o[3])
            if len(seen) == keep:
                break
