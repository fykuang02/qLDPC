# Bounds on check weight, logical errors and diameter for 44 qubits

[中文](proof.zh-CN.md) · [Results](README.md) · [Column enumeration](scripts/search/classes.py) · [Lattice check](scripts/search/rigidity.py)

## Rank and degeneracy

Consider binary CSS codes with $n\le44, k\ge32, d\ge3$. After deleting redundant rows, write $C_X,C_Z$ for the X and Z check spaces of ranks $r,s$. Coordinate unit vectors span $\mathbb F_2^n/C_Z$ of dimension $n-s=k+r$. Select a basis from their images. Their X columns must be nonzero and distinct. Otherwise one or two selected coordinates yield a Z error of zero syndrome outside $C_Z$. Hence

$$32+r\le k+r\le2^r-1.$$

Symmetry gives $r,s\ge6$. Since $r+s=n-k\le12$, this forces $r=s=6$, $n=44$, $k=32$.

Suppose a shortest nonzero pure X stabilizer has support $U$ of size $h\le2$. The Z columns there have rank $h-1$. The stabilizer supplies one dependency, and another would give a shorter undetected X error, necessarily a stabilizer by distance. Restricting $C_Z$ to $U$ leaves a kernel of dimension $6-(h-1)$. Thus the outside coordinate vectors span

$$44-h-(6-h+1)=37$$

dimensions modulo $C_Z$. But a nonzero X row combination vanishes outside $U$, leaving X column rank at most five there. This permits at most 31 distinct nonzero columns, a contradiction. Exchanging sides gives the same conclusion. Both matrices therefore have 44 distinct nonzero columns. Any nonzero functional vanishes on at most 31 of the 63 nonzero labels. Each nontrivial pure stabilizer has weight at least thirteen, and the union of the two supports gives the same bound for mixed stabilizers.

## Check weight and triples

The 44 lightest nonzero six-bit labels have total weight $6+2\cdot15+3\cdot20+3\cdot4=108$. Some row on each side must have weight at least 18. At this cap all rows must have exactly 18 ones. The 41 labels of weights one to three contribute 16 per row. Among the three remaining labels of weight four, each bit is absent exactly once. Their missing pairs form a perfect matching on the six bits, giving $5\cdot3=15$ possible sets.

Two labels determine the third label of a zero-sum triple uniquely. For the first 41 labels the counts by sorted column weights are as follows.

| Weights | Count | Choices |
|---|---:|---|
| 1,1,2 | 15 | Two bits |
| 1,2,3 | 60 | One bit and a disjoint pair |
| 2,2,2 | 20 | Three edges on three bits |
| 2,3,3 | 90 | Two differing bits and two common bits chosen from the other four |

These contribute 185 triples. Each new label admits four splits into a singleton and a triple, three splits into two pairs and six representations as the sum of two triples. For the last case choose a common bit outside the label and partition the four inside bits into pairs. Any two new labels sum to the third. The count per side is $185+3\cdot13+1=225$.

Let $A_X,A_Z$ denote the zero-sum triples of qubit indices on each side. They give ZZZ and XXX logicals respectively. Both nonempty components of a mixed error of weight three must have full support, yielding YYY. Up to phase,

$$L_3=450+|A_X\cap A_Z|.$$

The [selected matrices](data/selected.json) include both sets of unit columns and have all 36 cross inner products zero. The triple families are disjoint, attaining 450. Any zero-sum triple witnesses distance three.

## Sources of weight-four errors

[Direct enumeration](scripts/check.py) gives 2,225 zero-sum quadruples per side. These contribute 4,450 pure errors. Mixed errors correspond to a triple on each side sharing exactly two positions, a triple contained in a quadruple on the opposite side, or identical quadruples. Each such pair of supports determines one physical Pauli error.

Every pair of columns belongs to at most one triple per side, so each family covers $225\cdot3=675$ pairs out of $\binom{44}{2}=946$. At $L_3=450$ the families have no common triple. At least $2\cdot675-946=404$ pairs contribute to the first mixed term. This gives a loose bound $L_4\ge4,854$. The selected count of 5,260 has no optimality guarantee.

## Diameter on the triangular lattice with double occupancy

Fix the selected matrices and use 22 sites with two qubits each. For each of the 946 pairs of qubits count how many others share no check with either. The maximum is nine. If every squared check diameter were at most twelve, each site could have at most four other sites farther than $\sqrt{12}$ away. Five such sites would supply ten qubits.

Translate the lexicographically first site to the origin. At least 17 of the remaining 21 sites must belong to

$$P=\{(i,j)>_{\rm lex}(0,0)\mid i^2+ij+j^2\le12\}.$$

Here $|P|=21$. Each of the $\binom{21}{17}=5,985$ subsets of size 17 has a point with five or more partners at squared distance above twelve, a contradiction. Squared lattice distances are integers, so the largest diameter is at least $\sqrt{13}$. The selected integer lattice indices attain this. Finite decimal coordinates give a slightly larger diameter. This argument does not cover arbitrary continuous placements.
