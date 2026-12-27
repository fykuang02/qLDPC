"""对随附 CSV 进行独立穷举回归，忽略整体相位。"""

import csv
import json
import unittest
from collections import Counter
from itertools import combinations, product
from math import comb

if __package__:
    from . import decoder
else:
    import decoder


def direct_syndrome(support, letters, checks):
    # 直接数每一行与错误反对易的局域算符，独立于生成器的掩码计算。
    terms = tuple(zip(support, letters))
    bits = [
        sum(q in row and pauli != axis for q, pauli in terms) % 2
        for axis in "XZ"
        for row in checks[axis]
    ]
    return sum(bit << j for j, bit in enumerate(bits))


def stabilizer_group(checks):
    group = {0}
    for shift, axis in [(0, "X"), (26, "Z")]:
        for row in checks[axis]:
            g = sum(1 << (q + shift) for q in row)
            group.update([s ^ g for s in group])
    return group


class DecoderChecks:
    @classmethod
    def setUpClass(cls):
        doc = json.loads(decoder.code_path(cls.variant).read_text(encoding="utf-8"))
        cls.checks = doc["checks"]
        cls.table = decoder.read_table(cls.variant)
        cls.stabilizers = stabilizer_group(cls.checks)
        source = decoder.HERE.parent / "evidence" / "spectrum.json"
        cls.spectrum = json.loads(source.read_text(encoding="utf-8"))[cls.variant]

    def test_csv_coverage_and_rebuild(self):
        with decoder.csv_path(self.variant).open(encoding="utf-8", newline="") as src:
            rows = list(csv.DictReader(src))
        self.assertEqual([int(row["syndrome"]) for row in rows], list(range(1024)))
        self.assertEqual(
            Counter(int(row["weight"]) for row in rows), dict(enumerate(self.expected))
        )
        for s, row in enumerate(rows):
            bits = [int(row[f"{a}{j}"]) for a in "xz" for j in range(5)]
            self.assertEqual(bits, [(s >> j) & 1 for j in range(10)])
        self.assertEqual(decoder.generate(self.variant), self.table)

    def test_examples(self):
        for support, letters, expected, correction in self.examples:
            s = direct_syndrome(support, letters, self.checks)
            self.assertEqual(s, expected)
            self.assertEqual(decoder.decode(s, self.table).text, correction)
        self.assertEqual(self.table[132].text, self.correction_132)
        # Both codes leave Z0 Z1 Z2 after decoding X0 Z2 as Y0 Z1.
        self.assertEqual(direct_syndrome((0, 1, 2), "ZZZ", self.checks), 0)
        self.assertNotIn(7 << 26, self.stabilizers)
        for invalid in (-1, 1024, True, 1.5):
            with self.assertRaises(ValueError):
                decoder.decode(invalid, self.table)

    def test_every_error_through_weight_three(self):
        self.assertEqual(len(self.stabilizers), 1024)
        best, triples = {}, set()
        total, success, coverage = [], [], []
        for w in range(4):
            trials = corrected = 0
            # Reverse order plus an explicit comparison tests the first-hit tie rule.
            for slots in combinations(range(25, -1, -1), w):
                support = slots[::-1]
                for letters in product("ZYX", repeat=w):
                    s = direct_syndrome(support, letters, self.checks)
                    key = (w, support, letters)
                    if s not in best or key < best[s]:
                        best[s] = key
                    x = sum(1 << q for q, a in zip(support, letters) if a != "Z")
                    z = sum(1 << q for q, a in zip(support, letters) if a != "X")
                    c = self.table[s]
                    residual = (x ^ c.x_mask) | ((z ^ c.z_mask) << 26)
                    trials += 1
                    corrected += residual in self.stabilizers
                    if w == 3 and s == 0 and residual not in self.stabilizers:
                        triples.add(("".join(letters), *support))
            total.append(trials)
            success.append(corrected)
            coverage.append(len(best))
        self.assertEqual(total, [1, 78, 2925, 70200])
        self.assertEqual(tuple(success), self.expected)
        self.assertEqual(coverage, [1, 79, 79 + self.expected[2], 1024])
        self.assertEqual(success, self.spectrum["new_syndromes_by_weight"])
        path = decoder.DATA / self.variant / "weight3.csv"
        with path.open(encoding="utf-8", newline="") as src:
            listed = [
                (r["pauli"], int(r["q0"]), int(r["q1"]), int(r["q2"]))
                for r in csv.DictReader(src)
            ]
        self.assertEqual(sorted(triples), listed)
        for s, c in enumerate(self.table):
            w, support, letters = best[s]
            text = " ".join(f"{a}{q}" for q, a in zip(support, letters)) or "I"
            self.assertEqual((c.weight, c.text), (w, text), f"syndrome {s}")

    def test_all_successful_errors_from_csv_masks(self):
        # Enumerate X and Z row combinations separately, independent of spectrum.py.
        def span(rows):
            masks = [sum(1 << q for q in row) for row in rows]
            return [self._linear_combination(masks, i) for i in range(32)]

        xs, zs = span(self.checks["X"]), span(self.checks["Z"])
        self.assertEqual((len(set(xs)), len(set(zs))), (32, 32))
        counts = [0] * 27
        for c in self.table:
            for x in xs:
                for z in zs:
                    counts[((x ^ c.x_mask) | (z ^ c.z_mask)).bit_count()] += 1
        self.assertEqual(sum(counts), 2**20)
        self.assertEqual(counts, self.spectrum["success_by_weight"])
        fail = [comb(26, w) * 3**w - counts[w] for w in range(27)]
        self.assertEqual(fail, self.spectrum["failed_by_weight"])
        self.assertEqual(sum(fail), 4**26 - 2**20)

    @staticmethod
    def _linear_combination(rows, i):
        value = 0
        for j, row in enumerate(rows):
            if i >> j & 1:
                value ^= row
        return value


class OfficialTests(DecoderChecks, unittest.TestCase):
    variant = "official"
    correction_132 = "Y0"
    expected = (1, 78, 913, 32)
    examples = (
        ((), "", 0, "I"),
        ((0,), "Y", 132, "Y0"),
        ((0, 1), "XZ", 144, "X0 Z1"),
        ((0, 1), "YZ", 148, "Y0 Z1"),
        ((0, 2), "XZ", 148, "Y0 Z1"),
        ((0, 1), "XX", 640, "X2"),
        ((0, 3, 10), "YZY", 63, "Y0 Z3 Y10"),
    )


class AlternateTests(DecoderChecks, unittest.TestCase):
    variant = "alternate"
    correction_132 = "Y3 X4"
    expected = (1, 78, 902, 43)
    examples = (
        ((), "", 0, "I"),
        ((0,), "Y", 161, "Y0"),
        ((0, 1), "XZ", 162, "X0 Z1"),
        ((0, 1), "YZ", 163, "Y0 Z1"),
        ((0, 2), "XZ", 163, "Y0 Z1"),
        ((0, 1), "XX", 96, "X16"),
        ((0, 6, 13), "YXY", 47, "Y0 X6 Y13"),
    )


if __name__ == "__main__":
    unittest.main(verbosity=2)
