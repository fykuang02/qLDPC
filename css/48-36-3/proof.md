# Bounds on check weight, logical errors and diameter for 48 qubits

[中文](proof.zh-CN.md) · [Results](README.md) · [Column enumeration](scripts/search/classes.py) · [Lattice check](scripts/search/lens.py)

## Rank and degeneracy

Consider binary CSS codes with $n\le48, k\ge36, d\ge3$. After deleting redundant rows, write $C_X,C_Z$ for the X and Z check spaces of ranks $r,s$. Coordinate unit vectors span $\mathbb F_2^n/C_Z$ of dimension $n-s=k+r$. Select a basis from their images. Their X columns must be nonzero and distinct. Otherwise one or two selected coordinates yield a Z error of zero syndrome outside $C_Z$. Hence

$$36+r\le k+r\le2^r-1.$$

Symmetry gives $r,s\ge6$. Since $r+s=n-k\le12$, this forces $r=s=6$, $n=48$, $k=36$.

A nonzero linear functional vanishes on at most 31 distinct nonzero six-bit labels. Every nontrivial pure stabilizer thus acts on at least $42-31=11$ of the basis columns. The support of a mixed stabilizer is the union of its pure supports. This excludes stabilizers of weight one or two. A zero or repeated column would therefore give a logical error of weight one or two, contradicting distance. Both matrices have 48 distinct nonzero columns, which raises the stabilizer weight bound to **17**.

## Column sets and the triple bound

The 48 lightest distinct nonzero six-bit labels consist of all 6 singletons, 15 pairs and 20 triples, plus 7 labels of weight four. Their total weight is $6+30+60+28=124$. At least one row weighs 21 or more. We now impose a maximum of 21.

Let $S$ be one side's set of columns, $U$ the 15 labels missing from the 63 nonzero vectors and $V$ the result of taking the XOR of each missing label with 63. Each bit appears 32 times in the full set, hence at least eleven times in $U$ and at most four times in $V$. Conversely those six caps suffice. Thus $V$ weighs at most 24 in total. If one element weighed five or more, the remaining 14 would contribute at least $0+6+14=20$, exceeding the budget.

The [enumeration](scripts/search/classes.py) tries both choices for including zero and all subsets of the singletons. It completes the set with distinct labels of weights two through four under the remaining budget. It keeps every set of fifteen satisfying all six caps, for **19,025** labelled choices. Write $T,Q$ for counts of unordered zero-XOR triples and quadruples. Each point belongs to 31 triples and every pair to one. Each point belongs to 620 quadruples, each pair to 30. Three distinct labels determine a fourth exactly when their XOR is nonzero. By inclusion and exclusion,

$$T(S)=651-31\cdot15+\binom{15}{2}-T(U)=291-T(U),$$

$$Q(S)=9765-620\cdot15+30\binom{15}{2}-\binom{15}{3}+T(U)+Q(U)=3160+T(U)+Q(U).$$

If $c_v$ counts pairs of labels in $U$ with XOR $v$, then $T(U)=\sum_{v\in U} c_v/3$ and $Q(U)=\sum_v\binom{c_v}{2}/3$. Each triple has three pairs and each quadruple has three partitions into pairs.

| Objective | $T(S)$ | $Q(S)$ | Labelled sets |
|---|---:|---:|---:|
| Fewest triples | 283 | 3,196 | 90 |
| Fewest quadruples | 288 | 3,183 | 60 |

All 90 minimizers for triples are row permutations of one set. The [independent check](scripts/check.py) compares them with the orbit of 720 permutations. Write $(a,b,c,d,e,f)=(1,8,2,16,4,32)$ and concatenate letters to indicate set union. The selected set is

$$V=\{0,a,b,c,d,e,f,ab,ce,cf,de,df,ef,abc,abd\}.$$

The two zero-XOR index families $A_X,A_Z$ account for ZZZ and XXX, respectively. A mixed weight-three logical must be YYY on a common triple. Thus up to phase

$$L_3=|A_X|+|A_Z|+|A_X\cap A_Z|\ge566.$$

The [selected code](data/selected.json) contains all six unit columns on both sides, has 36 even cross intersections and has two disjoint families of size 283. It encodes 36 logical qubits at distance exactly three. In the next section $T_X,T_Z$ denote the two missing sets $U$.

## A weight-four bound when the triple count is minimal

Call a pair missing on one side if its sum belongs to $U$ on that side. Each side misses $1128-3\cdot283=279$ pairs. Write $J$ for the number missing on both, $C$ for triple inclusions in opposite quadruples in either direction and $D$ for common quadruples. Each pair covered on both sides identifies two triples overlapping in exactly this pair. Their number is $1128-558+J=570+J$. Adding pure errors, inclusions and coincident quadruples gives

$$L_4=6392+(570+J)+C+D.$$

For each of the $279-J$ pairs $(j,k)$ missing on the Z side only, let $x_i=x_j+x_k$ and $t=z_j+z_k\in T_Z$. If $t+z_i\in S_Z$, the pair contributes to an inclusion, with at most three pairs per inclusion. Otherwise $t+z_i\in T_Z$. There are at most

$$\sum_{z\in S_Z}|T_Z\cap(z+T_Z)|=15\cdot14-6\cdot8=162$$

distinct choices of $(i,t)$, by counting ordered pairs in $T_Z$ and removing six for each triple in $T_Z$. For each $(i,t)$ repeated $m$ times the contributing pairs are disjoint. The excess $m-1$ is bounded by $\binom{m}{2}$, which counts partitions of common quadruples into two pairs. Repeat with the sides exchanged. The two directions use disjoint partitions, since the pair sum belongs to the set on one side and its complement on the other. A common quadruple has only three partitions. Hence

$$2(279-J)\le324+3C+3D,\quad J+C+D\ge78,\quad L_4\ge7040.$$

The [independent check](scripts/check.py) verifies the terms. For the selection, $J=109,C=332,D=72$, giving $6392+679+332+72=7475$ errors. Attainability of the bound remains open.

## Twenty-four sites with two qubits each

Suppose each squared check diameter is at most 13 on the unit triangular lattice. Two sites are far if their squared distance exceeds 13. Take the union of row supports at each site on one side. Far sites must have disjoint supports. A double site needs at least two bits, leaving room for fifteen labels or seven far doubles. Two doubles occupy at least three bits and have at most three common far doubles.

Choose two double sites at maximum separation. At least ten of the other 22 are near both. If the endpoints are far, each has at most six other far doubles. Otherwise every double is near both. By the triangle inequality the squared diameter $d_0$ among doubles is at most 52. Use translation and lattice symmetries to place the endpoints at $(0,0),(i,j)$ with $0\le j\le i\le7$. The norm squared $i^2+ij+j^2$ is at least three quarters of either squared coordinate, so the coordinate range $[-9,9]$ suffices.

The [enumeration](scripts/search/lens.py) chooses 22 sites in order in the intersection of both disks of radius $\sqrt{d_0}$. It prunes by the diameter and the two far-neighbor bounds. The eight endpoint choices required 543,100 recursive visits. None admitted a complete placement. The next possible squared distance after 13 is 16. Thus the largest check diameter on 24 double sites is at least **4**. The selected lattice indices attain this bound. The decimal coordinates add a small spacing margin. Other occupancies and continuous planar placements remain open.
