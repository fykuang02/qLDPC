# Bounds on checks, logical triples and lattice diameter for [[33,21,3]]

[Study](README.md) · [中文](proof.zh-CN.md) · [Verification code](scripts/check.py)

Consider binary CSS codes with $n\le33$, $k\ge21$ and $d\ge3$. Allow degenerate codes and redundant checks. Let $w$ and $W$ denote the maximum and total weights of the given checks. Let $L_j$ count weight-$j$ Pauli operators commuting with every check but outside the stabilizer group. We ignore global phases and distinguish physical representatives of the same logical action.

**Result.** We must have $w\ge12$. With $w\le12$, the parameters must be $[[33,21,3]]$, and $W\ge144$ and $L_3\ge196$. The selected construction attains all three bounds. With its twelve checks fixed and exactly 17 sites of the unit triangular lattice holding at most two qubits each, the smallest possible maximum check diameter is $\sqrt{13}$. The submitted decimal coordinates incorporate a small expansion.

## 1. Column counts in the presence of degeneracy

Let $C_X,C_Z$ be the two row spaces, of ranks $r,s$, so $k=n-r-s$. Choose bases from the given checks to form $H_X,H_Z$. If $H_X v=0$ and $v$ has weight one or two, distance at least three requires $v\in C_Z$. Choose $k+r$ coordinate unit vectors whose images form a basis of $\mathbb F_2^n/C_Z$. The corresponding X columns are nonzero and pairwise distinct, since a violation would put a sum of one or two selected unit vectors in $C_Z$. Applying the same argument on the other side gives

$$
k+r\le2^r-1,\qquad k+s\le2^s-1.
$$

Both ranks are at least five, and $r+s\le12$ puts each at most seven. If $H_X$ has $m$ zero columns, $C_Z$ contains all $m$ unit vectors on these positions. Make them basis rows and clear these coordinates from the remaining Z rows. Deleting the independently fixed qubits preserves $k$ and the distance lower bound, leaving ranks $r,s-m$. Hence $s-m\ge5$. In particular neither matrix can have four zero columns.

Suppose $w\le12$. If $r=5$, at least 26 distinct nonzero five-bit columns are present. All 31 possible columns together weigh 80. Removing the five heaviest saves only $5+4\cdot4=21$, so those 26 columns weigh at least 59. Five checks allow at most 60 incidences. At least five positions remain and at least four must be zero, a contradiction. By symmetry $r=s=6$. This forces $n=33$ and $k=21$.

## 2. Excluding short stabilizers and fixing the column weights

Suppose a minimum nonzero word of $C_X$ has support $J$ of size $h\le2$. The Z columns on $J$ sum to zero by orthogonality. Their rank is $h-1$, because any proper nonempty dependent subset would give a shorter X stabilizer by the distance condition. The subspace of $C_Z$ supported outside $J$ has dimension $6-(h-1)$. Thus the images of the unit vectors outside $J$ modulo $C_Z$ span a space of dimension

$$
33-h-\big(6-(h-1)\big)=26.
$$

Restricting X rows to the complement of $J$ drops the rank to five. The kernel contains the minimum word, and any other nonzero word there would have smaller support. Select five of the original rows as a basis after restriction. The quotient argument gives 26 distinct nonzero five-bit columns outside $J$. There are at least 31 positions outside $J$ and a budget of 60 incidences. Again at least four columns vanish, including in the full X check matrix. This is impossible, and the argument applies on the other side too.

All 33 columns on each side must therefore be distinct and nonzero. The sum of column weights on either side is at least

$$
6+2\cdot15+3\cdot12=72.
$$

Six rows of weight at most twelve force equality. Both sides contain all six singleton labels, all fifteen pairs and twelve triples of row indices. Each of the twelve basis rows has weight twelve and $W\ge144$. The sum of any $m>0$ basis rows on a side has at least $m+m(6-m)\ge6$ ones on just the singleton and pair columns. Every nonidentity stabilizer has weight at least six.

## 3. At least 196 weight-three logicals

Regard a column as the set of its nonzero row indices. There are four possibilities for the weights of three distinct columns with zero sum.

| Weights | Count | Reason |
|---|---:|---|
| 1, 1, 2 | 15 | One per pair label |
| 1, 2, 3 | 36 | Three splits per triple label |
| 2, 2, 2 | 20 | Triangles on six row indices |
| 2, 3, 3 | At least 27 | Two triple labels sharing exactly two indices |

For the last row, let $m_e$ count the triple labels containing pair $e$. The sum of the fifteen $m_e$ is 36. The count $\sum_e\binom{m_e}{2}$ is smallest for the most even distribution, hence at least $9\binom22+6\binom32=27$. Each side has at least 98 zero-sum triples.

Call the two families $T_X,T_Z$. Each triple gives a pure Z or X logical, proving distance exactly three. For a mixed Pauli of weight three, both components must occupy the entire support, giving three Y operators. Thus

$$
L_3=|T_X|+|T_Z|+|T_X\cap T_Z|\ge196 .
$$

The [selected design](data/selected.json) has disjoint families of size 98 each, verified by direct enumeration.

## 4. Syndrome collisions and double errors

Let $a_b$ count double errors with syndrome $b$. Two distinct double errors with the same syndrome multiply to a logical of weight three or four. At weight four the two supports are disjoint, with three unordered splits. At weight three they overlap once. There are three choices of overlap site and two assignments of distinct letters at that site. Consequently

$$
\sum_b\binom{a_b}{2}=6L_3+3L_4.
$$

Each distinct double-error syndrome unused by single errors contributes one correctable double under minimum-weight recovery. A second success at the same syndrome would give a stabilizer of weight at most four, already excluded. We check this calculation against an independent weight enumerator and recovery tables. The best observed values $L_4=1563$ and $B_2=2367$ are sample results. Global bounds matching them remain open here.

## 5. A sharp diameter bound for the selected checks on 17 lattice sites

Let $D_i$ comprise the other qubits sharing no check with qubit $i$. Comparing both bit labels gives $\max_{i\ne j}|D_i\cap D_j|=2$. With 33 qubits on 17 sites of capacity two, sixteen sites hold pairs and one holds a single qubit.

Suppose the maximum squared check diameter were less than 13. Squared distances on the unit triangular lattice are integral, so two sites in a common check are at squared distance at most 12. If two doubly occupied sites lay beyond this range from a pair $i,j$, all four of their qubits would belong to $D_i\cap D_j$. Thus each doubly occupied site can have at most one other doubly occupied site beyond the bound.

Translate the lexicographically least doubly occupied site to the origin. At least fourteen of the other fifteen such sites lie in

$$
P=\{(a,b)\in\mathbb Z^2:(a,b)>(0,0),\ a^2+ab+b^2\le12\}.
$$

There are 21 points. Since $a^2+ab+b^2\ge3a^2/4$ and the expression is symmetric, $|a|,|b|\le4$ suffices. The [verification script](scripts/check.py) tests every one of the $\binom{21}{14}=116280$ fourteen-element subsets. In each subset some point is at squared distance greater than twelve from at least two others, a contradiction.

The selected indices attain maximum squared diameter thirteen. This result is specific to the chosen checks and the ideal unit triangular lattice. It does not address other row bases, general continuous placements or more sites.
