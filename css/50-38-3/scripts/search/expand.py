"""Extend distinct promising starts across all pair-move types."""

from mixed import run, restart


def expand(pool, results):
    return run(restart(pool, results, 6), 656, 12000, 900)
