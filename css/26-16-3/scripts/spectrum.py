"""Compare undetected errors and minimum-weight corrections, ignoring global phase.

This is a local error-spectrum experiment. Use the QEC Challenge kit for validation.
Only Python's standard library is needed for the experiment.
"""

import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
N = 26
FILES = ("data/official.json", "data/alternate.json")


def analyze(file):
    doc = json.loads((ROOT / file).read_text(encoding="utf-8"))
    assert doc["n"] == N
    # Encode a Pauli by its X bits followed by its Z bits.
    generators = [
        sum(1 << (q + shift) for q in row)
        for side, shift in (("X", 0), ("Z", N))
        for row in doc["checks"][side]
    ]
    stabs = {0}
    for g in generators:
        stabs |= {s ^ g for s in stabs}
    assert len(stabs) == 1024
    weights = Counter(((s | (s >> N)) & ((1 << N) - 1)).bit_count() for s in stabs)
    min_stab = min(w for w in weights if w)
    assert min_stab > 6
    # Independent method: the finite character sum over S projects onto S-perp.
    # A local identity in S contributes (1+3z), a nonidentity contributes (1-z).
    logical = []
    for w in range(N + 1):
        total = sum(
            count
            * sum(
                (-1) ** j * comb(v, j) * comb(N - v, w - j) * 3 ** (w - j)
                for j in range(w + 1)
            )
            for v, count in weights.items()
        )
        assert total % len(stabs) == 0
        logical.append(total // len(stabs) - weights[w])
    assert sum(logical) == 2 ** (2 * N - 10) - 2**10
    # Direct count, without using cyclic symmetry or assuming pure triples.
    paulis = []
    for q in range(N):
        x, z = 1 << q, 1 << (q + N)
        letters = []
        for letter, bits in zip("XYZ", (x, x | z, z)):
            dual = ((bits & ((1 << N) - 1)) << N) | (bits >> N)
            syndrome = sum(
                ((dual & g).bit_count() % 2) << i for i, g in enumerate(generators)
            )
            letters.append((letter, syndrome, bits))
        paulis.append(letters)
    union = {0}
    leaders = {0: 0}
    totals, new, undetected = [1], [1], [0]
    patterns = Counter()
    for w in (1, 2, 3):
        seen = set()
        zero = 0
        for slots in combinations(paulis, w):
            for err in product(*slots):
                syndrome = bits = 0
                for _, syn, term in err:
                    syndrome ^= syn
                    bits |= term
                seen.add(syndrome)
                leaders.setdefault(syndrome, bits)
                if not syndrome and bits not in stabs:
                    patterns["".join(t[0] for t in err)] += 1
                    zero += 1
        totals.append(comb(N, w) * 3**w)
        new.append(len(seen - union))
        union |= seen
        undetected.append(zero)
    assert logical[:4] == undetected
    assert new[:2] == [1, 3 * N]
    assert len(leaders) == len(stabs)
    # Each successful correction has E = R(s) times a stabilizer.
    # Tie break by increasing support indices, then X < Y < Z.
    successes = Counter()
    mask = (1 << N) - 1
    for leader in leaders.values():
        for s in stabs:
            e = s ^ leader
            successes[((e | (e >> N)) & mask).bit_count()] += 1
    assert sum(successes.values()) == 2**20
    assert [successes[w] for w in range(4)] == new
    failed = [comb(N, w) * 3**w - successes[w] for w in range(N + 1)]

    def block_failure(p):
        return sum(n * (p / 3) ** w * (1 - p) ** (N - w) for w, n in enumerate(failed))

    samples = {
        str(p): float(block_failure(Fraction(p)))
        for p in ("0.001", "0.005", "0.01", "0.02", "0.05")
    }
    return {
        "source": file,
        "minimum_stabilizer_weight": min_stab,
        "stabilizer_spectrum": [weights[w] for w in range(N + 1)],
        "nontrivial_undetected_spectrum": logical,
        "direct_counts": undetected,
        "patterns": dict(sorted(patterns.items())),
        "total_by_weight": [comb(N, w) * 3**w for w in range(N + 1)],
        "success_by_weight": [successes[w] for w in range(N + 1)],
        "new_syndromes_by_weight": new,
        "failed_weight_two": totals[2] - new[2],
        "failed_by_weight": failed,
        "block_failure": samples,
        "depolarizing_p2_exact": str(Fraction(failed[2], 9)),
        "depolarizing_p2_coefficient": (totals[2] - new[2]) / 9,
    }


def spectra():
    return {Path(f).stem: analyze(f) for f in FILES}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError(
            "Run without -O to keep the mathematical assertions enabled."
        )
    print(json.dumps(spectra(), indent=2))
