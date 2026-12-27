"""Refine a saved planar layout and compare every coordinate to the candidate."""
import argparse
from search import Geometry, HERE, labels_to_checks, np, read
from shake import shake


def center(points):
    """Translate using integer nanounits to preserve the original decimal grid."""
    q = np.rint(points * 10**9).astype(np.int64)
    q -= (q.max(axis=0) + q.min(axis=0)) // 2
    return q / 10**9


def compare(expected, actual, label):
    if expected.shape != actual.shape:
        raise ValueError(f"{label} has a different number of coordinates")
    diff = np.abs(actual - expected)
    print(f"{label}: {np.count_nonzero(diff == 0)}/{diff.size} identical values, "
          f"maximum absolute difference {diff.max():.12g}")
    if np.any(diff):
        i, j = np.unravel_index(np.argmax(diff), diff.shape)
        raise ValueError(f"Mismatch at qubit {i}, component {j}: "
                         f"{actual[i,j]:.12f} vs {expected[i,j]:.12f}")


def run(full):
    doc = read(HERE.parent / "data" / "candidate.json")
    g = Geometry(doc["n"], doc["checks"])
    checkpoint = np.loadtxt(HERE / "top1010230.csv", delimiter=",")
    if full:
        labels = read(HERE / "sited27.json")
        seed_layout = np.loadtxt(HERE / "sited27.csv", delimiter=",")
        prior = Geometry(doc["n"], labels_to_checks(labels["x"], labels["z"]))
        early = prior.search(seed_layout, "first", seed=121, steps=1596,
                             target=3.82, stop=3.705)
        adjusted = shake(prior, center(early), seed=503, budget=85, target=3.695)
        # Freeze the candidate's check supports from here on.
        coarse = g.search(adjusted, "fixed", seed=1010230, steps=1,
                          target=3.704, stop=3.705)
        compare(checkpoint, center(coarse), "Nine-decimal checkpoint")
    opt = g.polish(checkpoint)
    points = np.round(opt * (1.000002 / g.measure(opt)[0]), 12)
    compare(np.asarray(doc["locality"]["coordinates"]), points, "Candidate")
    spacing, diameter = g.measure(points)
    print(f"Minimum spacing {spacing:.12f}, maximum check diameter {diameter:.12f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="also repeat the seeded geometry search")
    run(parser.parse_args().full)
