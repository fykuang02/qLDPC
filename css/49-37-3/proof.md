# Bounds on check weight, logical errors and diameter for 49 qubits

[中文](proof.zh-CN.md) · [Results](README.md) · [Column enumeration](scripts/search/classes.py) · [Lattice check](scripts/search/lens.py)

## Rank and degeneracy

Consider binary CSS codes with $n\le49, k\ge37, d\ge3$. After deleting redundant rows, write $C_X,C_Z$ for the X and Z check spaces of ranks $r,s$. Coordinate unit vectors span $\mathbb F_2^n/C_Z$ of dimension $n-s=k+r$. Select a basis from their images. Their X columns must be nonzero and distinct. Otherwise one or two selected coordinates yield a Z error of zero syndrome outside $C_Z$. Hence

$$37+r\le k+r\le2^r-1.$$

Symmetry gives $r,s\ge6$. Since $r+s=n-k\le12$, this forces $r=s=6$, $n=49$, $k=37$.

A nonzero linear functional vanishes on at most 31 distinct nonzero six-bit labels. Every nontrivial pure stabilizer thus acts on at least $43-31=12$ of the basis columns. The support of a mixed stabilizer is the union of its pure supports. This excludes stabilizers of weight one or two. A zero or repeated column would therefore give a logical error of weight one or two, contradicting distance. Both matrices have 49 distinct nonzero columns, which raises the stabilizer weight bound to **18**.

## Column sets and the triple bound

The 49 lightest distinct nonzero six-bit labels comprise all 6 of weight one, all 15 of weight two, all 20 of weight three and 8 of weight four. Their total weight is $6+30+60+32=128$, so some row has weight at least **22**. In what follows the maximum row weight is 22.

Write $S$ for the column set on one side, $U$ for the fourteen omitted nonzero labels and $V=\{63\oplus u:u\in U\}$. Each bit occurs 32 times among all labels, hence at least ten times in $U$ and at most four times in $V$. Those six inequalities also suffice for the row cap. The total weight of $V$ is at most 24 and 63 cannot occur in it.

The [enumeration](scripts/search/classes.py) loops over presence of zero, subsets of unit vectors and combinations of distinct weight-three, four and five labels within budget. It fills the remaining slots with all compatible subsets of weight-two labels, indexing them by their six bit counts. The program stores counts in base 32 with enough space to add all contributions and unused capacity without carries. It finds **708,845** admissible sets. Let $T,Q$ count unordered triples and quadruples with zero XOR. In the full set each point lies on 31 triples and 620 quadruples. Each pair lies on one triple and 30 quadruples. Three distinct labels extend to a unique quadruple exactly when their XOR is nonzero. Inclusion-exclusion gives

$$T(S)=651-31\cdot14+\binom{14}{2}-T(U)=308-T(U),$$

$$Q(S)=9765-620\cdot14+30\binom{14}{2}-\binom{14}{3}+T(U)+Q(U)=3451+T(U)+Q(U).$$

If $c_v$ pairs in $U$ have XOR $v$, then $T(U)=\sum_{v\in U}c_v/3$ and $Q(U)=\sum_v\binom{c_v}{2}/3$. Each triple has three pairs, and each quadruple splits into pairs three ways.

| Objective | $T(S)$ | $Q(S)$ | Labelled sets |
|---|---:|---:|---:|
| Fewest triples | 299 | 3,478 | 405 |
| Fewest triples | 299 | 3,482 | 105 |
| Fewest quadruples | 306 | 3,467 | 2,160 |

The [selected design](data/selected.json) uses $V=\{0,1,2,4,8,10,16,17,18,27,32,36,37,44\}$ on both sides. Each side contains all six unit columns. All 36 cross inner products are even. Let $A_X,A_Z$ be the two families of zero-sum index triples giving ZZZ and XXX errors respectively. A mixed logical of weight three must be YYY on a common triple. Up to phase,

$$L_3=|A_X|+|A_Z|+|A_X\cap A_Z|\ge598.$$

The families here have 299 triples each and empty intersection. The bound is attained and distance is exactly three.

## A weight-four bound at 598 weight-three errors

Let $L_j$ count nontrivial logical Pauli errors of weight $j$. The 510 minimizers form five orbits under permutations of the six rows. Each representative has all row weights 22. The counts of nonidentity pure stabilizers at weights 22, 24, 26, 28 and 30 are $(6,30,21,5,1)$ for $Q=3478$ and $(7,26,27,1,2)$ for $Q=3482$. The [checker](scripts/check.py) recomputes both histograms across all orbits.

Choose a stabilizer uniformly and write $w$ for its weight. Both pure supports have even size and their intersection has even size by commutation, so $w$ is even. Let $\lambda,\mu$ sum the commutation signs against all 147 singles and 10,584 doubles respectively, taking commuting as positive. Then $\lambda=147-4w$. Distinct single errors on the same qubit multiply to the third letter, so $\lambda^2=147+2\lambda+2\mu$. Character orthogonality makes an averaged product of two signs zero unless the errors have the same syndrome. All nonidentity zero-syndrome errors up to weight four are logical.

$$\mathbb E\lambda=\mathbb E\mu=0,\quad\mathbb E\lambda^2=147,\quad\mathbb E\lambda\mu=3L_3,\quad\mathbb E\mu^2=10584+12L_3+6L_4.$$

Each triple splits into a single and a double in three ways. For two ordered doubles there are three choices of shared site, two assignments of the other sites and two orders of the letters at the shared site. A quadruple splits into ordered doubles six ways. Thus $\mathbb E\lambda^3=3882$ and $\mathbb E\lambda^4=107589+24L_4$. Define

$$x=\frac{\lambda+13}{8}=20-\frac w2,\qquad R(x)=\frac{x(x-1)(x-2)(x-3)}{24}.$$

$$\sum R(x)=\frac{\mathbb E[(\lambda+13)(\lambda+5)(\lambda-3)(\lambda-11)]}{24}=4276+L_4.$$

Here $R$ is a nonnegative integer on every integer and the sum runs over all 4,096 stabilizers. The identity contributes 4,845 and each pure side adds 3,671 or 3,672. This already gives $L_4\ge7911$.

### Mixed terms add at least 17

Arrange the stabilizers in a $64\times64$ table indexed by the X and Z coefficient vectors. Fix a row where the pure X weight is 30. Let $A$ contain zero and the 19 Z labels outside that support. For column $b$ write $w_b$ for the Z weight restricted to those positions. It is even by commutation. Along this row,

$$x_b=5-w_b/2=\tfrac14\sum_{v\in A}(-1)^{b\cdot v}.$$

Character orthogonality and subtraction of $x_0=5$ give $\sum_{b\ne0}x_b=11$ and $\sum_{b\ne0}x_b^2=55$. Over nonzero columns let $r$ sum the values of $R$ and let $M$ count the odd $x_b$.

The quadratic form $q(b)=w_b/2\bmod2$ has $M+1$ zeros. Indeed $q=\binom{w_b}{2}\bmod2$ is a sum of products of pairs of linear forms. Write $B$ for its polar form, of even rank. For $W=\sum_b(-1)^{q(b)}$, expanding the square and grouping by the difference of the arguments gives $W^2=64\sum_{h\in\mathrm{rad}(B)}(-1)^{q(h)}$. The restriction to the radical is linear. Hence $W=0$ or $|W|=2^{6-\mathrm{rank}(B)/2}$. Rank zero cannot give negative $W$. The number of zeros $(64+W)/2$ is at least 16 and any value below 24 must be 16. In that case the rank is two, $q$ vanishes on the radical, and the zero set is precisely that four-dimensional subspace $H$.

$$g(x)=8R(x)+4x-x^2-3(x\bmod 2)\ge0,\qquad \sum_{b\ne0}g(x_b)=8r-11-3M.$$

Check the inequality for the integers $-4\le x\le5$. If $r\le8$, then $M=15$ and the sum of $g$ is at most eight. Outside $H$ the only possible even values are 0, 2 and 4 and their sum is at most four. For every $v\in H^\perp$ orthogonality gives

$$\sum_{b\cdot v=1}x_b=8(1-\mathbf 1_A(v)).$$

The left side uses only terms outside $H$, so it must vanish. Every vector outside $H$ pairs nontrivially with some such $v$, forcing all $x_b$ outside $H$ to vanish. Fourier inversion now makes $A$ a union of five cosets of $H^\perp$. The quotient has dimension four. If the four selected nonzero points do not span, a nontrivial character gives $x=5$. If they form a basis, a character gives $x=-3$. Both give $g>8$, a contradiction. Hence $r\ge9$.

Take one such row and one such column. If the intersection has $R=0$ or 1, the union contributes at least 17. For $R=5$, its $g$ is at least 28, giving $r\ge11$ on each side, again enough. For $R=15$ we have $g\ge96$ and $r\ge19$ on each side. An intersection of 35 suffices on its own. Thus **$L_4\ge7928$**. The selected design has 8,165, a gap of 237. Attainability is open.

## Ideal diameter on 25 sites

Ignore the single site. The remaining labels are still distinct and nonzero, so the following double-site argument applies.

Suppose each squared check diameter is at most 13 on the unit triangular lattice. Two sites are far if their squared distance exceeds 13. Take the union of row supports at each site on one side. Far sites must have disjoint supports. A double site needs at least two bits, leaving room for fifteen labels or seven far doubles. Two doubles occupy at least three bits and have at most three common far doubles.

Choose two double sites at maximum separation. At least ten of the other 22 are near both. If the endpoints are far, each has at most six other far doubles. Otherwise every double is near both. By the triangle inequality the squared diameter $d_0$ among doubles is at most 52. Use translation and lattice symmetries to place the endpoints at $(0,0),(i,j)$ with $0\le j\le i\le7$. The norm squared $i^2+ij+j^2$ is at least three quarters of either squared coordinate, so the coordinate range $[-9,9]$ suffices.

The [enumeration](scripts/search/lens.py) chooses 22 sites in order in the intersection of both disks of radius $\sqrt{d_0}$. It prunes by the diameter and the two far-neighbor bounds. The eight endpoint choices required 543,100 recursive visits. None admitted a complete placement. The next possible squared distance after 13 is 16. Thus the largest check diameter on 24 double sites is at least **4**. The selected lattice indices attain this bound. The decimal coordinates add a small spacing margin. Other occupancies and continuous planar placements remain open.
