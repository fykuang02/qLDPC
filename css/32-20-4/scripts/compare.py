"""Compare the existing unrestricted CSS entry supplied as the first argument."""

import sys, json
from pathlib import Path
from search.algebra import profile, from_doc


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    peer = Path(sys.argv[1])
    here = Path(__file__).resolve().parents[1] / "evidence/submission.json"
    for p, want in [(peer, (280, 3324, 2760, 3840, 177888)), (here, (0, 3534, 2480, 4960, 183024))]:
        d = json.loads(p.read_bytes())
        assert (d["n"], d["k"], d["code_type"]) == (32, 20, "CSS")
        i, b, A, L = profile(*from_doc(d))
        assert (i, b, *L[4:7]) == want
        print(p.name, "I, B2, L4, L5, L6", want)


if __name__ == "__main__":
    main()
