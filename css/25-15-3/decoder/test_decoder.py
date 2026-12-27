"""对随附 CSV 进行独立穷举回归，忽略整体相位。"""

import csv
import json
import unittest
from collections import Counter
from itertools import combinations, product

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
    for shift, axis in [(0, "X"), (25, "Z")]:
        for row in checks[axis]:
            g = sum(1 << (q + shift) for q in row)
            group.update([s ^ g for s in group])
    return group


class DecoderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.checks = json.loads(decoder.CODE.read_text(encoding="utf-8"))["checks"]
        cls.table = decoder.read_table()
        cls.stabilizers = stabilizer_group(cls.checks)

    def test_csv_coverage_and_rebuild(self):
        with decoder.CSV.open(encoding="utf-8", newline="") as src:
            rows = list(csv.DictReader(src))
        self.assertEqual([int(row["syndrome"]) for row in rows], list(range(1024)))
        self.assertEqual(Counter(int(row["weight"]) for row in rows), {0: 1, 1: 75, 2: 888, 3: 60})
        for s, row in enumerate(rows):
            bits = [int(row[f"{a}{j}"]) for a in "xz" for j in range(5)]
            self.assertEqual(bits, [(s >> j) & 1 for j in range(10)])
        self.assertEqual(decoder.generate(), self.table)

    def test_examples(self):
        for support, letters, expected, correction in [
            ((), "", 0, "I"),
            ((0,), "Y", 193, "Y0"),
            ((0, 1), "XZ", 194, "X0 Z1"),
            ((0, 1), "YZ", 195, "Y0 Z1"),
            ((0, 2), "XZ", 195, "Y0 Z1"),
            ((0, 1), "XX", 320, "X9"),
            ((0, 7, 20), "XYY", 62, "X0 Y7 Y20"),
        ]:
            s = direct_syndrome(support, letters, self.checks)
            self.assertEqual(s, expected)
            self.assertEqual(decoder.decode(s, self.table).text, correction)
        # X0 Z2 经 Y0 Z1 修正后余下 Z0 Z1 Z2，综合征为零但并非稳定子。
        self.assertEqual(direct_syndrome((0, 1, 2), "ZZZ", self.checks), 0)
        self.assertNotIn(7 << 25, self.stabilizers)
        for invalid in (-1, 1024, True, 1.5):
            with self.assertRaises(ValueError):
                decoder.decode(invalid, self.table)

    def test_every_error_through_weight_three(self):
        self.assertEqual(len(self.stabilizers), 1024)
        best = {}
        total, success, coverage = [], [], []
        for w in range(4):
            trials = corrected = 0
            # 反向枚举并显式比较元组，避免依赖生成器的首个命中规则。
            for slots in combinations(range(24, -1, -1), w):
                support = slots[::-1]
                for letters in product("ZYX", repeat=w):
                    s = direct_syndrome(support, letters, self.checks)
                    key = (w, support, letters)
                    if s not in best or key < best[s]:
                        best[s] = key
                    x = sum(1 << q for q, a in zip(support, letters) if a != "Z")
                    z = sum(1 << q for q, a in zip(support, letters) if a != "X")
                    c = self.table[s]
                    residual = (x ^ c.x_mask) | ((z ^ c.z_mask) << 25)
                    trials += 1
                    corrected += residual in self.stabilizers
            total.append(trials)
            success.append(corrected)
            coverage.append(len(best))
        self.assertEqual(total, [1, 75, 2700, 62100])
        self.assertEqual(success, [1, 75, 888, 60])
        self.assertEqual(coverage, [1, 76, 964, 1024])
        for s, c in enumerate(self.table):
            w, support, letters = best[s]
            text = " ".join(f"{a}{q}" for q, a in zip(support, letters)) or "I"
            self.assertEqual((c.weight, c.text), (w, text), f"综合征 {s}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
