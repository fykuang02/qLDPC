# Bounds on check weight, logical errors and diameter for 43 qubits

[中文](proof.zh-CN.md) · [Results](README.md) · [Column enumeration](scripts/search/classes.py) · [Lattice check](scripts/search/rigidity.py)

## Rank and degeneracy

Consider binary CSS codes with $n\le43, k\ge31, d\ge3$. After deleting redundant rows, write $C_X,C_Z$ for the X and Z check spaces of ranks $r,s$. Coordinate unit vectors span $\mathbb F_2^n/C_Z$ of dimension $n-s=k+r$. Select a basis from their images. Their X columns must be nonzero and distinct. Otherwise one or two selected coordinates yield a Z error of zero syndrome outside $C_Z$. Hence

$$31+r\le k+r\le2^r-1.$$

Symmetry gives $r,s\ge6$. Since $r+s=n-k\le12$, this forces $r=s=6$, $n=43$, $k=31$.

Suppose a shortest nonzero pure X stabilizer has support $U$ of size $h\le2$. The Z columns there have rank $h-1$. The stabilizer supplies one dependency, and another would give a shorter undetected X error, necessarily a stabilizer by distance. Restricting $C_Z$ to $U$ leaves a kernel of dimension $6-(h-1)$. Thus the outside coordinate vectors span

$$43-h-(6-h+1)=36$$

dimensions modulo $C_Z$. But a nonzero X row combination vanishes outside $U$, leaving X column rank at most five there. This permits at most 31 distinct nonzero columns, a contradiction. Exchanging sides gives the same conclusion. Both matrices therefore have 43 distinct nonzero columns. Any nonzero functional vanishes on at most 31 of the 63 nonzero labels. Each nontrivial pure stabilizer has weight at least twelve, and the union of the two supports gives the same bound for mixed stabilizers.

## Check weight and triples

The 43 lightest nonzero six-bit labels weigh $6+2\cdot15+3\cdot20+2\cdot4=104$ in total. Some row weighs at least $\lceil104/6\rceil=18$. All twelve rows in the selected design have weight eighteen.

At this cap start with the 41 labels of weights one to three. Every row has weight sixteen. Remove $a,b,t$ labels of weights one, two and three, and add $c,d,e$ labels of weights four, five and six, respectively. Cardinality and total weight give

$$c+d+e=2+a+b+t,\qquad 3a+2b+t+d+2e\le4.$$

Enumerate all choices except the removed weight-three labels. For each weak composition of $u=4-3a-2b-t-d-2e$ into six parts, use these parts as final unused row capacities. They determine how many times each coordinate must occur in the removed weight-three labels. Index sets of $t$ removed labels by this six-tuple and take all matches. Every feasible set determines unique changes and final unused capacities, so it occurs exactly once.

Let $T$ be the complement of a single-side set $S$ in the 63 nonzero points. Every pair of distinct points gives one zero-sum triple $\{a,b,a+b\}$. Each point lies on 31 of the 651 triples. Writing $L(S)$ for triples contained in $S$, inclusion-exclusion gives

$$L(S)=651-31\cdot20+\binom{20}{2}-L(T)=221-L(T).$$

| Total weight | Sets | Fewest triples | Minimizers |
|---:|---:|---:|---:|
| 104 | 105 | 211 | 45 |
| 105 | 3,170 | 209 | 90 |
| 106 | 29,535 | 206 | 15 |
| 107 | 115,476 | 205 | 1,440 |
| 108 | 173,600 | 203 | 1,460 |

Each zero-sum X triple gives a ZZZ logical and conversely. If both components of an undetected weight-three error are nonzero, each must occupy all three positions. This adds precisely one YYY for each common triple. Let $A_X,A_Z$ be the two families of triples of qubit indices. Then

$$L_3=|A_X|+|A_Z|+|A_X\cap A_Z|\ge406.$$

The [selected matrices](data/selected.json) have 203 triples per side and no common triple. Singleton labels certify both ranks and all cross products vanish. The triples give weight-three witnesses, so the distance is exactly three. The counts refer to physical Pauli errors up to global phase.

## A bound from 5,985 subsets

Fix the selected matrices and put 21 double sites and one single site on a unit triangular lattice. Among the 903 pairs of qubits, each pair has at most six other qubits sharing no check with either member. At squared check diameter at most twelve, each double site could have at most three double sites farther than $\sqrt{12}$. Four would supply eight such qubits.

Ignore the single site. Translate the lexicographically first double site to the origin. At least 17 of the remaining 20 double sites must belong to

$$P=\{(i,j)>_{\rm lex}(0,0)\mid i^2+ij+j^2\le12\}.$$

There are 21 points in $P$. Every one of its $\binom{21}{17}=5,985$ subsets of size 17 contains a point farther than $\sqrt{12}$ from at least four others, a contradiction. Squared distances are integers, so the maximum diameter is at least $\sqrt{13}$. The [layout check](scripts/check.py) verifies equality on the ideal lattice. The finite-decimal basis enlarges the diameter slightly. The proof is specific to this occupancy and lattice.
