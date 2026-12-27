# Additional 26-qubit constructions · 其他 26 比特构造

These are intermediate matrix pairs from the search, one verified layout per pair. Each is a binary [[26,16,3]] CSS code with maximum check weight 12. They have local evidence only. The [main study](../README.md) compares the board entry and the alternative attaining 180.

下列四份文件分别保留搜索中四组不同校验矩阵的代表布局。它们均有本地距离见证和求解器复核，未单独参赛。B 表示重量至多二的错误覆盖的综合征数。L₃ 忽略 Pauli 整体相位。六交换版的半径字段已按所存坐标更新。不同矩阵不必然代表不等价的码。

| File | B | L₃ | Diameter | Geometric score |
|---|---:|---:|---:|---:|
| [Six swaps](six-swaps.json) | 974 | 199 | 3.774038 | 0.109200 |
| [Coverage 978](coverage-978.json) | 978 | 196 | 3.774038 | 0.109200 |
| [Coverage 982](coverage-982.json) | 982 | 194 | 3.774038 | 0.109200 |
| [Coverage 983](coverage-983.json) | 983 | 201 | 3.772723 | 0.109353 |

[Local MILP and SAT results · 本地双求解器复核](../evidence/variant-solvers.json)
