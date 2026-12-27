"""针对两版 [[26,16,3]] CSS 码生成或查询联合最小重量 Pauli 修正表。"""

import argparse
import csv
import json
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
VARIANTS = ("official", "alternate")
N = 26
COUNT = 1 << 10
HEADER = (
    "syndrome",
    "x0",
    "x1",
    "x2",
    "x3",
    "x4",
    "z0",
    "z1",
    "z2",
    "z3",
    "z4",
    "weight",
    "correction",
    "x_mask",
    "z_mask",
)
EXPECTED = {
    "official": {0: 1, 1: 78, 2: 913, 3: 32},
    "alternate": {0: 1, 1: 78, 2: 902, 3: 43},
}


def code_path(variant):
    if variant not in VARIANTS:
        raise ValueError("未知版本")
    return DATA / f"{variant}.json"


def csv_path(variant):
    if variant not in VARIANTS:
        raise ValueError("未知版本")
    return HERE / f"lookup_{variant}.csv"


class Correction(NamedTuple):
    """两个掩码均以第 q 位表示物理比特 q。"""

    x_mask: int
    z_mask: int

    @property
    def weight(self):
        return (self.x_mask | self.z_mask).bit_count()

    @property
    def text(self):
        terms = []
        for q in range(N):
            x, z = (self.x_mask >> q) & 1, (self.z_mask >> q) & 1
            if x or z:
                terms.append("IXZY"[x + 2 * z] + str(q))
        return " ".join(terms) or "I"


def read_checks(variant="official"):
    doc = json.loads(code_path(variant).read_text(encoding="utf-8"))
    if doc["n"] != N or any(len(doc["checks"][axis]) != 5 for axis in "XZ"):
        raise ValueError("需要 26 个物理比特及各 5 个 X 和 Z 校验")
    masks = []
    for axis in "XZ":
        for row in doc["checks"][axis]:
            if len(set(row)) != len(row) or any(q not in range(N) for q in row):
                raise ValueError("校验行中存在重复或越界的下标")
            masks.append(sum(1 << q for q in row))
    return tuple(masks)


def syndrome(correction, checks):
    # X 校验测量 Z 分量，Z 校验测量 X 分量。Y 同时贡献两个分量。
    return sum(
        (((correction.z_mask if j < 5 else correction.x_mask) & row).bit_count() & 1)
        << j
        for j, row in enumerate(checks)
    )


def generate(variant="official"):
    """按重量、支撑元组、Pauli 字母串的顺序选取每个综合征的首个代表。"""
    checks = read_checks(variant)
    leaders = {0: Correction(0, 0)}
    sites = []
    for q in range(N):
        bit = 1 << q
        xyz = (Correction(bit, 0), Correction(bit, bit), Correction(0, bit))
        sites.append([(syndrome(c, checks), c) for c in xyz])
    for weight in (1, 2, 3):
        for support in combinations(sites, weight):
            for error in product(*support):
                s = x = z = 0
                for sub_s, term in error:
                    s ^= sub_s
                    x |= term.x_mask
                    z |= term.z_mask
                leaders.setdefault(s, Correction(x, z))
    if set(leaders) != set(range(COUNT)):
        raise ValueError("重量不超过 3 的修正没有覆盖全部综合征")
    table = tuple(leaders[s] for s in range(COUNT))
    validate(table, checks, variant)
    return table


def validate(table, checks, variant):
    if len(table) != COUNT or Counter(c.weight for c in table) != EXPECTED[variant]:
        raise ValueError("修正条数或重量分布与此版本的预期不符")
    for s, c in enumerate(table):
        if any(not 0 <= mask < (1 << N) for mask in c) or syndrome(c, checks) != s:
            raise ValueError(f"综合征 {s} 对应的掩码无效或修正不匹配")


def row_values(s, c):
    return (s, *((s >> j) & 1 for j in range(10)), c.weight, c.text, *c)


def write_table(table, variant="official"):
    validate(table, read_checks(variant), variant)
    with csv_path(variant).open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(HEADER)
        writer.writerows(row_values(s, c) for s, c in enumerate(table))


def read_table(variant="official"):
    table = []
    with csv_path(variant).open(encoding="utf-8", newline="") as src:
        rows = csv.reader(src)
        if next(rows, []) != list(HEADER):
            raise ValueError("CSV 表头不匹配")
        for s, row in enumerate(rows):
            if len(row) != len(HEADER):
                raise ValueError(f"CSV 第 {s + 2} 行列数错误")
            c = Correction(int(row[-2]), int(row[-1]))
            if row != list(map(str, row_values(s, c))):
                raise ValueError(f"CSV 第 {s + 2} 行顺序或内容错误")
            table.append(c)
    validate(table, read_checks(variant), variant)
    return tuple(table)


def decode(s, table):
    if type(s) is not int or not 0 <= s < COUNT:
        raise ValueError("综合征应为 0 至 1023 的整数")
    return table[s]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--variant", choices=VARIANTS, default="official", help="默认 official"
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--build", action="store_true", help="重新生成所选版本的 CSV")
    group.add_argument("--bits", help="从左至右依次为 x0 至 x4、z0 至 z4")
    group.add_argument("syndrome", nargs="?", type=int, help="十进制综合征")
    args = parser.parse_args()
    variant = args.variant
    if args.build:
        table = generate(variant)
        write_table(table, variant)
        if read_table(variant) != table:
            raise ValueError("写入后回读不一致")
        print(f"已生成 {csv_path(variant).name}，共 {len(table)} 个综合征")
        return
    s = args.syndrome
    if args.bits is not None:
        if len(args.bits) != 10 or set(args.bits) - set("01"):
            parser.error("--bits 需要 10 个连续的 0 或 1")
        s = int(args.bits[::-1], 2)
    if not 0 <= s < COUNT:
        parser.error("综合征应为 0 至 1023 的整数")
    c = decode(s, read_table(variant))
    print(
        f"{variant} 综合征 {s}，修正 {c.text}，重量 {c.weight}，x_mask={c.x_mask}，z_mask={c.z_mask}"
    )


if __name__ == "__main__":
    main()
