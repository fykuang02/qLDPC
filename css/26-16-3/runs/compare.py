"""Check the positive bounds on block failure using exact rational arithmetic."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
stats = json.loads((ROOT / "evidence/spectrum.json").read_text(encoding="utf-8"))
comparison = json.loads((ROOT / "checks/comparison.json").read_text(encoding="utf-8"))
a, b = stats["official"], stats["alternate"]
diff = [x-y for x, y in zip(a["success_by_weight"], b["success_by_weight"])]
coeffs = [sum(diff[w]*comb(26-w, j-w) for w in range(j+1)) for j in range(27)]
assert coeffs == comparison["transformed_coefficients"]
assert min(coeffs) == 0 and min(coeffs[2:24]) > 0
q = F(1, 3)
m = b["new_syndromes_by_weight"][:4]
assert m == [1, 78, 902, 43]
stab = b["stabilizer_spectrum"]
assert min(j for j in range(1, 27) if stab[j]) == 11
bound = 11*(1-q) - sum(count*stab[j]*q**(j-h-2) for h,count in enumerate(m) for j in range(11,27))
assert bound == F(98793479500,31381059609) > 0
print("Positive transformed coefficients for fixed recoveries, j = 2 to 23.")
print("Arbitrary tie-breaking, normalized lower bound at q=1/3", bound)
