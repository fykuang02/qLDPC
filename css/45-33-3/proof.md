# Bounds on check weight, logical errors and diameter for 45 qubits

[中文](proof.zh-CN.md) · [Results](README.md) · [Column enumeration](scripts/search/classes.py) · [Lattice check](scripts/search/rigidity.py)

## Rank and degeneracy

Consider binary CSS codes with $n\le45, k\ge33, d\ge3$. After deleting redundant rows, write $C_X,C_Z$ for the X and Z check spaces of ranks $r,s$. Coordinate unit vectors span $\mathbb F_2^n/C_Z$ of dimension $n-s=k+r$. Select a basis from their images. Their X columns must be nonzero and distinct. Otherwise one or two selected coordinates yield a Z error of zero syndrome outside $C_Z$. Hence

$$33+r\le k+r\le2^r-1.$$

Symmetry gives $r,s\ge6$. Since $r+s=n-k\le12$, this forces $r=s=6$, $n=45$, $k=33$.

Suppose a shortest nonzero pure X stabilizer has support $U$ of size $h\le2$. The Z columns there have rank $h-1$. The stabilizer supplies one dependency, and another would give a shorter undetected X error, necessarily a stabilizer by distance. Restricting $C_Z$ to $U$ leaves a kernel of dimension $6-(h-1)$. Thus the outside coordinate vectors span

$$45-h-(6-h+1)=38$$

dimensions modulo $C_Z$. But a nonzero X row combination vanishes outside $U$, leaving X column rank at most five there. This permits at most 31 distinct nonzero columns, a contradiction. Exchanging sides gives the same conclusion. Both matrices therefore have 45 distinct nonzero columns. Any nonzero functional vanishes on at most 31 of the 63 nonzero labels. Each nontrivial pure stabilizer has weight at least fourteen, and the union of the two supports gives the same bound for mixed stabilizers.

## Check weight and triples

The lightest 45 nonzero six-bit labels have total weight $6+2\cdot15+3\cdot20+4\cdot4=112$. Some row on each side must have weight at least 19. With this cap, six rows have total weight at most 114. The selected matrices have all rows of weight 19.

Start with all 41 labels of weights one to three. Each row has 16 ones. Remove $a,b,t$ labels of weights one, two and three. Add $c,d,e$ of weights four, five and six. Column count and total weight give

$$c+d+e=4+a+b+t,\qquad 3a+2b+t+d+2e\le2.$$

Hence $a=0$. Given the other changes and $t$, enumerate weak compositions of $2-2b-t-d-2e$ into six row vacancies. Write $u_i$ for the vacancies in row $i$ and $v_i$ for additions in that row minus the contribution from removed weight-two labels. The $t$ removed weight-three labels must cover row $i$ exactly $v_i+u_i-3$ times. Index all removal sets by these six counts. Each feasible set determines its changes and vacancy vector uniquely.

Let $T$ be the complement of the single-side set $S$ among nonzero labels. Each pair determines one zero-sum triple. Each point lies in 31 triples and there are 651 triples in total. If $L(S)$ counts triples inside $S$, inclusion and exclusion on $T$ gives

$$L(S)=651-31\cdot18+\binom{18}{2}-L(T)=246-L(T).$$

| Total weight | Feasible sets | Minimum triples | Minimizers |
|---|---:|---:|---:|
| 112 | 330 | 239 | 90 |
| 113 | 3,030 | 237 | 180 |
| 114 | 7,495 | 235 | 210 |

Let $A_X,A_Z$ denote the zero-sum triples of qubit indices on each side, giving ZZZ and XXX respectively. Both nonempty components of a mixed error of weight three must use its full support, giving YYY. Up to phase,

$$L_3=|A_X|+|A_Z|+|A_X\cap A_Z|\ge470.$$

The [selected matrices](data/selected.json) have 235 triples each with no intersection. Both matrices contain all six unit columns. All 36 cross products are even, so the code encodes 33 logical qubits. Any zero-sum triple witnesses distance three.

## Weight-four errors for the chosen sets

[Direct enumeration](scripts/check.py) gives 2,442 zero-sum quadruples in each of the two archived label sets. They contribute 4,884 pure errors. Mixed errors arise from triples overlapping in exactly two positions, a triple contained in a quadruple on the opposite side, or identical quadruples. Each such pair of supports determines one physical Pauli error.

Every pair of columns belongs to at most one triple per side. Each family covers $235\cdot3=705$ pairs out of $\binom{45}{2}=990$. With disjoint triple families, at least $2\cdot705-990=420$ pairs contribute to the first mixed term. For these column sets this gives a loose bound $L_4\ge5,304$. The selected count of 5,728 has no optimality guarantee.

## Diameter and scope

Fix the selected matrices on a unit triangular lattice with 22 double sites and one singleton. For each of the 990 qubit pairs count how many others share no check with either. The maximum is nine. If every squared check diameter were at most twelve, each double site could have at most four other double sites farther than $\sqrt{12}$ away. Five such sites would supply ten qubits.

Ignore the singleton. Translate the lexicographically first double site to the origin. At least 17 of the remaining 21 double sites must belong to

$$P=\{(i,j)>_{\rm lex}(0,0)\mid i^2+ij+j^2\le12\}.$$

Here $|P|=21$. Each of the $\binom{21}{17}=5,985$ subsets of size 17 has a point with five or more partners at squared distance above twelve, a contradiction. Squared lattice distances are integers, so the largest diameter is at least $\sqrt{13}$. The selected integer lattice indices attain this. Finite decimal coordinates give a slightly larger diameter. This argument does not cover arbitrary continuous placements.
