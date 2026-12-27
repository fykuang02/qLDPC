"""Optional NumPy search of rigid motions for a six-decimal rounding margin."""
import numpy as np
from replay import load, rigid

def main():
    points = load("connected.csv")
    p = np.array(points)
    i, j = np.triu_indices(len(p), 1)
    dd = np.linalg.norm(p[i] - p[j], axis=1)
    close = dd < dd.min() + 0.0001
    a, b = i[close], j[close]
    p = p * (1.00000030 / dd.min())
    gen = np.random.default_rng(281861)
    best = -1
    for _ in range(360):
        u = gen.random((4096, 3))
        angles = u[:, 0] * np.pi / 2
        cs, sn = np.cos(angles), np.sin(angles)
        rot = np.stack((cs, sn, -sn, cs), axis=1).reshape(-1, 2, 2)
        raw = p @ rot
        shifts = u[:, None, 1:] - 0.5
        snapped = np.rint(raw * 1_000_000 + shifts)
        delta = snapped[:, a] - snapped[:, b]
        scores = (delta[:, :, 0]**2 + delta[:, :, 1]**2).min(1)
        k = int(np.argmax(scores))
        if scores[k] > best:
            best = int(scores[k])
            selected = raw[k] + shifts[k, 0] / 1e6
            angle, shift = angles[k], shifts[k, 0]
    assert best == 1000000282760
    print("Angle in radians", float(angle), "shift in millionths", shift.tolist())
    assert np.max(np.abs(np.round(selected, 12) - rigid(points))) <= 1.1e-12
    print("Best squared spacing on the integer grid", best)

if __name__ == "__main__":
    main()
