import numpy as np


def basis(params):
    i, inc, T = map(int, params)
    t = np.pi * i / (2 * T)
    m = (1 + inc * 1.0e-7) * 1.0e10
    return [
        [round(m * np.cos(t)), round(m * np.sin(t))],
        [round(m * np.cos(t + np.pi / 3)), round(m * np.sin(t + np.pi / 3))],
    ]
