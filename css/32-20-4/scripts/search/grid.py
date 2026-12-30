import numpy as np, math


def test(P):
    D = ((P[:, None, :] - P[None, :, :]) ** 2).sum(axis=-1)
    return np.sqrt(D[D > 0].min())


def search(pts, scale):
    v = np.arange(int(1.03 * scale) + 1)
    h = np.abs(np.sqrt(3.0) * v - np.rint(np.sqrt(3.0) * v))
    V = v[h <= 0.0042 * scale / 1e6]
    best = {}
    for a in V:
        if a < scale * 0.70:
            continue
        i = np.searchsorted(V, math.sqrt(max(0, scale**2 - a * a)))
        for b in V[i : i + 18]:
            if b > a:
                break
            c, d = round(0.5 * (a - np.sqrt(3.0) * b)), round(0.5 * (b + np.sqrt(3.0) * a))
            m = [a * a + b * b, c * c + d * d, (a - c) ** 2 + (b - d) ** 2]
            if min(m) < scale**2 or max(m) > min(m) * (1 + 1.99e-9):
                continue
            basis = np.array([[a, b], [c, d]])
            X = pts @ basis / scale
            score = max(m)
            vals = [test(np.round(X, k)) for k in [3, 4, 5, 6]]
            for key, ok in enumerate(
                [True, vals[2] >= 1 - 1e-9, min(vals[1:]) >= 1 - 1e-9, min(vals) >= 1 - 1e-9]
            ):
                if ok and (key not in best or score < best[key][0]):
                    best[key] = [score, basis.tolist(), vals, m]
    return best
