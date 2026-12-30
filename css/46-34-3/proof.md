# Bounds on check weight, logical errors and diameter for 46 qubits

[中文](proof.zh-CN.md) · [Results](README.md) · [Column enumeration](scripts/search/classes.py) · [Lattice check](scripts/search/lens.py)

## Rank and degeneracy

Consider binary CSS codes with $n\le46, k\ge34, d\ge3$. After deleting redundant rows, write $C_X,C_Z$ for the X and Z check spaces of ranks $r,s$. Coordinate unit vectors span $\mathbb F_2^n/C_Z$ of dimension $n-s=k+r$. Select a basis from their images. Their X columns must be nonzero and distinct. Otherwise one or two selected coordinates yield a Z error of zero syndrome outside $C_Z$. Hence

$$34+r\le k+r\le2^r-1.$$

Symmetry gives $r,s\ge6$. Since $r+s=n-k\le12$, this forces $r=s=6$, $n=46$, $k=34$.

Suppose a shortest nonzero pure X stabilizer has support $U$ of size $h\le2$. The Z columns there have rank $h-1$. The stabilizer supplies one dependency, and another would give a shorter undetected X error, necessarily a stabilizer by distance. Restricting $C_Z$ to $U$ leaves a kernel of dimension $6-(h-1)$. Thus the outside coordinate vectors span

$$46-h-(6-h+1)=39$$

dimensions modulo $C_Z$. But a nonzero X row combination vanishes outside $U$, leaving X column rank at most five there. This permits at most 31 distinct nonzero columns, a contradiction. Exchanging sides gives the same conclusion. Both matrices therefore have 46 distinct nonzero columns. Any nonzero functional vanishes on at most 31 of the 63 nonzero labels. Each nontrivial pure stabilizer has weight at least fifteen, and the union of the two supports gives the same bound for mixed stabilizers.

## Check weight and triples

The lightest 46 nonzero six-bit labels have total weight $6+2\cdot15+3\cdot20+4\cdot5=116$. Some row on each side must have weight at least 20. With this cap, six rows have total weight at most 120. The selected matrices have all rows of weight 20.

Start with all 41 labels of weights one to three. Each row has 16 ones. Remove $a,b,t$ labels of weights one, two and three. Add $c,d,e$ of weights four, five and six. Column count and total weight give

$$c+d+e=5+a+b+t,\qquad 3a+2b+t+d+2e\le4.$$

Given the other changes and $t$, enumerate weak compositions of $4-3a-2b-t-d-2e$ into six row vacancies. Write $u_i$ for the vacancies in row $i$ and $v_i$ for additions in that row minus the contribution from removed weight-one and weight-two labels. The $t$ removed weight-three labels must cover row $i$ exactly $v_i+u_i-4$ times. Index all removal sets by these six counts. Each feasible set determines its changes and vacancy vector uniquely.

Let $T$ be the complement of the single-side set $S$ among nonzero labels. Each pair determines one zero-sum triple. Each point lies in 31 triples and there are 651 triples in total. If $L(S)$ counts triples inside $S$, inclusion and exclusion on $T$ gives

$$L(S)=651-31\cdot17+\binom{17}{2}-L(T)=260-L(T).$$

| Total weight | Feasible sets | Minimum triples | Minimizers |
|---|---:|---:|---:|
| 116 | 1,581 | 254 | 60 |
| 117 | 23,810 | 252 | 180 |
| 118 | 134,895 | 250 | 60 |
| 119 | 361,590 | 248 | 420 |
| 120 | 402,417 | 246 | 270 |

Let $A_X,A_Z$ denote the zero-sum triples of qubit indices on each side, giving ZZZ and XXX respectively. Both nonempty components of a mixed error of weight three must use its full support, giving YYY. Up to phase,

$$L_3=|A_X|+|A_Z|+|A_X\cap A_Z|\ge492.$$

The [selected matrices](data/selected.json) have 246 triples each with no intersection. Both matrices contain all six unit columns. All 36 cross products are even, so the code encodes 34 logical qubits. Any zero-sum triple witnesses distance three.

## Weight-four errors for the chosen sets

[Direct enumeration](scripts/check.py) gives 2,690 zero-sum quadruples in each of the two archived label sets. They contribute 5,380 pure errors. Mixed errors arise from triples overlapping in exactly two positions, a triple contained in a quadruple on the opposite side, or identical quadruples. Each such pair of supports determines one physical Pauli error.

Every pair of columns belongs to at most one triple per side. Each family covers $246\cdot3=738$ pairs out of $\binom{46}{2}=1035$. With disjoint triple families, at least $2\cdot738-1035=441$ pairs contribute to the first mixed term. For these column sets this gives a loose bound $L_4\ge5,821$. The selected count of 6,330 has no optimality guarantee.

## Diameter on 23 double sites

Place the qubits in pairs on 23 sites of the unit triangular lattice. Suppose each squared check diameter is at most $b$. Call sites far if their squared distance exceeds $b$. On either side, the two columns at any site occupy at least two bits. Its far neighbors can use at most the remaining four bits, allowing 15 labels and thus at most seven double sites. Four columns at two sites occupy at least three bits, so two sites have at most three common far neighbors.

Choose endpoints of a site diameter of squared length $D$. At least nine of the remaining 21 sites lie within $\sqrt b$ of both. Indeed, if the endpoints are far, each has at most six other far neighbors. Otherwise all sites are near both. Hence $D\le4b$ by the triangle inequality.

Use translation and lattice symmetries to place the endpoints at $(0,0)$ and $(i,j)$ with $0\le j\le i$. The squared norm is $i^2+ij+j^2$. For $b\le13$ we have $D\le52$, so $i\le7$. Since the norm squared is at least three quarters of the square of either coordinate, coordinates in $[-9,9]$ suffice for enumerating the intersection of both disks of radius $\sqrt D$.

The [enumeration](scripts/search/lens.py) chooses 21 further sites in order, enforcing the diameter and both bounds on far neighbors. It backtracks if remaining near sites plus the unused allowance for distant sites cannot fill the set. No configuration survives for $b=12$, proving the lower bound $\sqrt{13}$ by integrality. At $b=13$ there are 283 configurations before identifying translations, rotations and reflections, and 93 after. Further filters only guide construction. The [selected indices](data/selected.json) attain the bound. Decimal coordinates have a slightly larger diameter. This proof does not cover arbitrary continuous placements.
