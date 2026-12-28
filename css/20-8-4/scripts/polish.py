"""One-swap descent over the best sampled connected bases."""

from itertools import combinations
from rank import refine


def polish(row):
    start = row[1]
    moves = []
    while True:
        best = row
        winner = None
        for i, j in combinations(range(20), 2):
            pts = row[1]["indices"].copy()
            pts[i], pts[j] = pts[j], pts[i]
            trial = refine(dict(start, indices=pts, basis=start.get("basis")), start["method"], 13)
            if trial and trial[0] < best[0]:
                best = trial
                winner = [i, j]
        if winner is None:
            break
        moves.append(winner)
        row = best
    if moves:
        row[1]["origin"] = start
        row[1]["swaps"] = moves
    return row


def study(rows):
    improved = []
    for source in rows[:15]:
        v = polish(source)
        improved.append(v)
        print(v[1]["seed"], source[0], v[0], v[1].get("swaps"), flush=True)
    improved.sort(key=lambda v: v[0])
    return improved
