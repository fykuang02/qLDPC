"""Extend distinct promising starts across all pair-move types."""

from mixed import run, restart


def extend(pool, results):
    return run(restart(pool, results, 4), 656, 28000, 2400)
