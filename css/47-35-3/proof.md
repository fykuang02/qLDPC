# Bounds on check weight, logical errors and diameter for 47 qubits

[中文](proof.zh-CN.md) · [Results](README.md) · [Column enumeration](scripts/search/classes.py) · [Lattice check](scripts/search/envelope.py)

## Rank and degeneracy

Consider binary CSS codes with $n\le47, k\ge35, d\ge3$. After deleting redundant rows, write $C_X,C_Z$ for the X and Z check spaces of ranks $r,s$. Coordinate unit vectors span $\mathbb F_2^n/C_Z$ of dimension $n-s=k+r$. Select a basis from their images. Their X columns must be nonzero and distinct. Otherwise one or two selected coordinates yield a Z error of zero syndrome outside $C_Z$. Hence

$$35+r\le k+r\le2^r-1.$$

Symmetry gives $r,s\ge6$. Since $r+s=n-k\le12$, this forces $r=s=6$, $n=47$, $k=35$.

Suppose a shortest nonzero pure X stabilizer has support $U$ of size $h\le2$. The Z columns there have rank $h-1$. The stabilizer supplies one dependency, and another would give a shorter undetected X error, necessarily a stabilizer by distance. Restricting $C_Z$ to $U$ leaves a kernel of dimension $6-(h-1)$. Thus the outside coordinate vectors span

$$47-h-(6-h+1)=40$$

dimensions modulo $C_Z$. But a nonzero X row combination vanishes outside $U$, leaving X column rank at most five there. This permits at most 31 distinct nonzero columns, a contradiction. Exchanging sides gives the same conclusion. Both matrices therefore have 47 distinct nonzero columns. Any nonzero functional vanishes on at most 31 of the 63 nonzero labels. Each nontrivial pure stabilizer has weight at least sixteen, and the union of the two supports gives the same bound for mixed stabilizers.

## Two possible column sets up to row permutations

The lightest 47 nonzero six-bit labels weigh $6+30+60+24=120$ in total. Thus some row weighs at least 20. At this cap every row weighs exactly 20. All 41 labels of weights one through three must be present, together with six of weight four. The first 41 put 16 ones in each row. Make one edge from the two bits omitted by each new label. Each bit has degree two, so the graph $G$ is two triangles or a six-cycle. [Enumeration](scripts/search/classes.py) gives ten and sixty labelled choices.

Write $S$ for one set and $T$ for its complement among nonzero labels. Let $L,Q$ count zero-sum triples and quadruples. Every pair occurs in one triple, every point in 31 triples, with 651 triples overall. Each pair lies in 30 quadruples, each point in 620, with 9,765 in total. Any three distinct labels whose XOR is nonzero determine the fourth. Inclusion and exclusion give

$$L(S)=651-31\cdot16+\binom{16}{2}-L(T)=275-L(T),$$
$$Q(S)=9765-620\cdot16+30\binom{16}{2}-\binom{16}{3}+L(T)+Q(T)=2885+L(T)+Q(T).$$

XOR each element of $T$ with 63. The resulting sets are empty, six singletons and the nine edges of $H=\overline G$. A zero-sum triple now has XOR 63, so it is a perfect matching of $H$. Quadruples still have XOR zero. There are nine choices consisting of one edge with its endpoints and the empty set, eighteen consisting of two adjacent edges and their outer endpoints, and the remaining types are triangles with the empty set and four-cycles.

| $G$ | $H$ | $L(T)$ | $Q(T)$ | $L(S)$ | $Q(S)$ |
|---|---|---:|---:|---:|---:|
| Two triangles | $K_{3,3}$ | 6 | 36 | 269 | 2,927 |
| Six-cycle | Triangular prism | 4 | 32 | 271 | 2,921 |

The zero-sum index triples $A_X,A_Z$ give ZZZ and XXX, respectively. Each nonempty component of a mixed weight-three logical must cover its entire support. Thus the mixed terms are YYY on common triples. Up to phase,

$$L_3=|A_X|+|A_Z|+|A_X\cap A_Z|\ge538.$$

The [selected code](data/selected.json) has two disjoint families of size 269. Each side includes all six unit columns and the 36 cross intersections are even. This gives 35 logical qubits, and any triple witnesses distance three.

## A weight-four bound when the triple count is minimal

Call a pair missing on one side if its sum belongs to $T$ on that side. Each side misses $1081-3\cdot269=274$ pairs. Write $J$ for the number missing on both, $C$ for triple inclusions in opposite quadruples in either direction and $D$ for common quadruples. Each pair covered on both sides identifies two triples overlapping in exactly this pair. Their number is $1081-548+J=533+J$. Adding pure errors, inclusions and coincident quadruples gives

$$L_4=5854+(533+J)+C+D.$$

For each of the $274-J$ pairs $(j,k)$ missing on the Z side only, let $x_i=x_j+x_k$ and $t=z_j+z_k\in T_Z$. If $t+z_i\in S_Z$, the pair contributes to an inclusion, with at most three pairs per inclusion. Otherwise $t+z_i\in T_Z$. There are at most

$$\sum_{z\in S_Z}|T_Z\cap(z+T_Z)|=16\cdot15-6\cdot6=204$$

distinct choices of $(i,t)$, by counting ordered pairs in $T_Z$ and removing six for each triple in $T_Z$. For each $(i,t)$ repeated $m$ times the contributing pairs are disjoint. The excess $m-1$ is bounded by $\binom{m}{2}$, which counts partitions of common quadruples into two pairs. Repeat with the sides exchanged. The two directions use disjoint partitions, since the pair sum belongs to the set on one side and its complement on the other. A common quadruple has only three partitions. Hence

$$2(274-J)\le408+3C+3D,\quad J+C+D\ge47,\quad L_4\ge6434.$$

The [independent check](scripts/check.py) verifies the terms. The selected count is 6,852. Attainability of the bound remains open.

## One singleton and 23 double sites

Suppose each squared check diameter is at most 13 on the unit triangular lattice. Two sites are far if their squared distance exceeds 13. Take the union of row supports at each site on one side. Far sites must have disjoint supports. A double site needs at least two bits, leaving room for fifteen labels or seven far doubles. Two doubles occupy at least three bits and have at most three common far doubles.

Choose two double sites at maximum separation. At least nine of the other 21 are near both. If the endpoints are far, each has at most six other far doubles. Otherwise every double is near both. By the triangle inequality the squared diameter $d_0$ among doubles is at most 52. Use translation and lattice symmetries to place the endpoints at $(0,0),(i,j)$ with $0\le j\le i\le7$. The norm squared $i^2+ij+j^2$ is at least three quarters of either squared coordinate, so the coordinate range $[-9,9]$ suffices.

The [enumeration](scripts/search/lens.py) chooses 21 sites in order in the intersection of both disks of radius $\sqrt{d_0}$. It prunes by the diameter and the two far-neighbor bounds. There are 283 configurations and 93 after symmetry reduction. A check through the singleton needs 19 other qubits, so at most thirteen doubles are far from the singleton. It shares a near neighbor with the origin and lies in the same search box. With one double it occupies three labels, with at most seven common far sites. With two doubles it occupies five labels, with at most three common far sites. [Adding and marking the singleton](scripts/search/extend.py) gives 2,901 configurations after symmetry reduction.

Use six bits per site with far neighbors. With $f$ far qubits the site uses at most $6-\lceil\log_2(f+1)\rceil$ bits. Any two bits can contain at most one entire double site and any three can contain at most three. Two pairs of doubles with all cross distances far must use complementary triples of bits. The first split may be fixed by permuting bits.

For every support solution the [solver](scripts/search/cuts.py) tries to [match](scripts/search/hall.py) the constrained qubits to distinct nonempty submasks, allowing all 63 labels. After a failed augmenting path it verifies that the reached sites have fewer available labels than qubits. At least one of those sites must then use a bit outside its current mask. Adding this clause preserves every feasible assignment. All 2,901 instances terminate with no possible assignment. Since the next squared lattice distance is 16, the ideal check diameter is at least four for this occupancy and check cap. The selected indices attain four. Decimal coordinates give a slightly larger diameter. Other occupancies and arbitrary continuous layouts remain outside the proof.
