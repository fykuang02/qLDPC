"""Retry five starting configurations at a larger triple-move budget."""

from six import run
from ridge import promising


def wide(rows, ranked):
    return run(promising(rows, ranked)[:5], 8200)
