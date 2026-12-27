# Joint minimum-weight decoding for the two [[26,16,3]] codes

[中文说明](#联合最小重量解码)

Use [lookup_official.csv](lookup_official.csv) with [official.json](../data/official.json) and [lookup_alternate.csv](lookup_alternate.csv) with [alternate.json](../data/alternate.json). **The tables are not interchangeable.** Both assume perfect syndrome measurements and ignore global phase.

Run from this directory with Python 3.10 or later. The scripts need only the standard library. The first two commands give `Y0`. The third gives `Y3 X4`.

```sh
python decoder.py --variant official 132
python decoder.py --variant official --bits 0010000100
python decoder.py --variant alternate 132
```

The default variant is `official`. The columns `x0` through `x4` label **X checks** and `z0` through `z4` label **Z checks**, in JSON row order. Record a +1 outcome as 0 and a −1 outcome as 1. The leftmost bit of `--bits` has weight 1. The integer syndrome is the sum of all ten bits multiplied by their respective powers of two, starting with bit 0. For example, `0010000100` sets bits 2 and 7, giving 132.

For repeated lookups, load the table once. This example prints `144 X0 Z1 2 1 2`.

```python
from decoder import decode, read_table

table = read_table("official")
bits = [0, 0, 0, 0, 1, 0, 0, 1, 0, 0]
s = sum(bit << j for j, bit in enumerate(bits))
c = decode(s, table)
print(s, c.text, c.weight, c.x_mask, c.z_mask)
```

Physical qubits run from 0 through 25. In the two integer masks, bit q gives the X or Z component on qubit q. Two set bits on the same qubit mean Y. XOR the masks into the Pauli frame to update it. The text `I` denotes the identity.

Each table minimizes the number of affected qubits, counting Y once. Ties are resolved first by the sorted tuple of qubit indices, then by the Pauli string with X < Y < Z. This rule ignores noise bias and the total probability of each logical class. For example, `Y0 Z1` and `X0 Z2` have the same syndrome within each code, 148 for the official code and 163 for the alternate. Both tables choose `Y0 Z1`. If the true error was `X0 Z2`, the residual `Z0 Z1 Z2` has zero syndrome but acts nontrivially on the logical qubits.

| Weight | Pauli errors | Official successes | Alternate successes |
| --- | --- | --- | --- |
| 0 | 1 | 1 | 1 |
| 1 | 78 | 78 | 78 |
| 2 | 2,925 | 913 | 902 |
| 3 | 70,200 | 32 | 43 |

The first two commands below overwrite the selected tables. The third runs eight regression tests. The last checks all derived files and runs the same tests. Add `--write` to the last command to rebuild the derived files from the two source JSON documents.

```sh
python decoder.py --variant official --build
python decoder.py --variant alternate --build
python -B test_decoder.py
python -B ../scripts/check.py
```

The tests enumerate 73,204 Pauli errors of weights 0 through 3 per code, then separately count all 1,048,576 successful errors per code by multiplying each correction by every stabilizer. The [failure spectra](../evidence/spectrum.json) cover weights 0 through 26. The [integer comparison](../checks/comparison.json) applies to independent depolarizing noise with nonidentity probability p per qubit and X, Y, Z each occurring with probability p/3.

## 联合最小重量解码

在本目录使用 Python 3.10 或更高版本，无需第三方库。上方命令和示例适用于两份表。默认选用 `official`。**校验矩阵必须与查表版本对应**。综合征 132 在官方版对应 `Y0`，在备选版对应 `Y3 X4`。

按 JSON 行序先输入 5 个 X 校验结果，再输入 5 个 Z 校验结果。测量值 +1 记作 0，−1 记作 1。`--bits` 从左到右依次输入第 0 到第 9 位，最低位在左。例如 `0010000100` 置位第 2 和第 7 位，十进制值为 132。物理比特从 0 编到 25。`x_mask` 和 `z_mask` 的第 q 位表示比特 q 的 X 和 Z 分量，两者均为 1 时表示 Y。更新 Pauli 帧时分别异或两个掩码。`I` 表示无需修正。

两表都假设测量无误并忽略整体相位。修正优先选受影响比特数最少者，Y 只计一次。并列时先比较升序支撑下标元组，再按 X < Y < Z 比较字母串。此规则没有考虑噪声偏置或各逻辑等价类的总概率。

同一综合征可对应不同错误。例如 `Y0 Z1` 和 `X0 Z2` 在官方版都给出 148，在备选版都给出 163。两表均选择 `Y0 Z1`。若实际错误为 `X0 Z2`，修正后的残余 `Z0 Z1 Z2` 虽然综合征为零，仍造成逻辑错误。

上表列出各重量的错误总数和成功数。每版各有 1,024 个综合征，其中官方版有 992 个、备选版有 981 个可由重量不超过 2 的错误产生。回归测试先逐项枚举每版 73,204 个重量不超过 3 的错误，核对选择顺序和成功数，再将全部修正与全部稳定子组合，复核每版从重量 0 到 26 的失败谱。两版失败率的区间比较采用独立退极化噪声，每个物理比特的 X、Y、Z 错误概率各为 p/3。
