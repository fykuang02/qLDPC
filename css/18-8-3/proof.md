# Three conditional optima for the 18-qubit CSS family

[Study](README.md) · [中文证明](proof.zh-CN.md) · [Column enumeration](scripts/check_bounds.py) · [Pair classification](scripts/classify.py) · [Layout search](scripts/compact.py)

For binary CSS codes with $n\le18$, $k\ge8$ and $d\ge3$, write $w$ for the maximum check weight, and $L_j$ for the number of physical logical Pauli operators of weight $j$ up to global phase. Stabilizers are excluded. Let $B_2$ count correctable double errors for a syndrome table that corrects identity and every single error and picks a double whenever one reaches a new syndrome.

| Conditions, added successively | Sharp result |
|---|---|
| Binary CSS, including degenerate codes | $w\ge7$ |
| $w=7$ | $L_3\ge56$ |
| $L_3=56$ | $L_4\ge278$ and $B_2\le688$ |
| Also $L_4=278$ | $B_2\le684$ |

The two separate optima in the third row require different designs. The [alternative](data/alternative.json) has $(L_4,B_2)=(278,684)$. The [recovery maximum](data/recovery-max.json) has $(280,688)$. In a compact, connected subclass specified below the optimum changes to $L_4=288$ and $B_2=670$ at that minimum. The [competition design](data/selected.json) attains this pair.

## Ranks and short stabilizers

Remove redundant rows. Let $r,s$ be the X and Z ranks. If the X columns have $t_X$ distinct nonzero labels, mark one representative of each. Every zero gives a unit kernel vector and every repeat gives a weight-two vector by pairing it with its representative. The $n-t_X$ vectors are independent by their unmarked coordinates and lie in the Z stabilizers by the distance assumption. Thus

$$k+r\le t_X\le2^r-1,\qquad k+s\le t_Z\le2^s-1.$$

Both ranks are at least four. Suppose $r=4$. Then $s\le6$ and $n-15\ge s-3$ independent short Z words exist. Start a Z basis with $s-3$ of them. They touch at most $2(s-3)$ sites. The three remaining rows give at most seven distinct nonzero labels outside, so $t_Z\le2s+1<8+s$. Exchanging the two roles gives $r=s=5$, $n=18$ and $k=8$.

Two independent checks of weight at most two on either side give at most $4+7=11$ distinct nonzero labels in a basis starting with them, contradicting the lower bound 13. One such check gives at most $2+15=17$, forcing a short check on the opposite side as well. Each side now has exactly 17 distinct nonzero labels, since 16 would force two independent short checks on the other side. To reach 17, all 15 nonzero four-bit labels must occur outside the two-site support. Every row independent of the short check has weight at least eight on these sites. Thus for $w\le7$ all 18 labels must be distinct and nonzero on both sides. The 18 lightest require $5+2\cdot10+3\cdot3=34$ ones. Five checks of weight six cannot suffice.

## All label sets at cap seven

Enumerate 18-subsets of the nonzero five-bit vectors in order of increasing weight, cutting a branch when even the lightest completion exceeds 35 ones. Keep sets with at most seven ones per bit. The [standard-library check](scripts/check_bounds.py) finds 115 sets.

| Zero-XOR triples | 28 | 29 | 30 |
|---|---:|---:|---:|
| Sets | 10 | 60 | 45 |

Each nonzero row combination weighs at least five. Every nonempty component of an undetected Pauli uses at least three sites. Each zero-XOR triple in X gives a pure Z logical, and conversely. Mixed triples must be YYY on shared supports. Equality $L_3=56$ requires two minimizing sets with no shared triple. Their 10 possible sets form one orbit under bit permutations. The 31 nonzero words on each side then have the following spectrum.

| Weight | 7 | 8 | 9 | 10 | 11 | 13 |
|---|---:|---:|---:|---:|---:|---:|
| Multiplicity | 5 | 3 | 7 | 12 | 3 | 1 |

Only five rows per side have weight seven. A redundant row at that cap could only repeat an existing check. It cannot improve the layout.

## Enumerating commuting pairs

Normalize both sets by independent row permutations and sort the X columns by permuting the sites. In decimal, with bit zero denoting the first row, the common set is

$$\{1,2,3,4,5,6,7,8,9,10,12,16,17,18,20,25,26,28\}.$$

For the Z assignment, split the positions into $C,U,V,W$ according to the high bits 11, 01, 10, 00. Their sizes are 3, 4, 4, 7. Orthogonality of the two high Z rows to X requires the XOR sums of the X labels on $C,U,V$ to be equal. We keep the lexicographically least $C$ in its orbit under the $3!\,2!$ X row permutations preserving the two bit groups. Interchanging the two high Z bits lets us put the smaller site mask first for $U,V$. Permuting the three low Z bits fixes labels 25, 26, 28 on the ordered sites of $C$. These choices preserve the check graphs up to relabeling.

The resulting 27,491 partitions each have $24^2$ ways to order low labels 0, 1, 2, 4 on $U$ and $V$. Each low Z bit still needs four sites of $W$. Enumerate four-subsets whose X sum cancels the contribution outside $W$. Choose three with each pair intersecting in two sites and the triple intersection in one. Inclusion-exclusion then gives one occurrence of each nonzero three-bit label and none of 000. This construction covers every admissible permutation up to the symmetries used.

The [classification script](scripts/classify.py) produces 2,351,360 commuting assignments, including 1,261,500 without a shared triple. Counts can include equivalent codes. For each retained assignment all 1,377 doubles are grouped by syndrome. If there are $c_s$ doubles with syndrome $s$, then

$$\sum_s\binom{c_s}{2}=6L_3+3L_4.$$

Two distinct doubles with the same syndrome differ by a logical of weight three or four. A triple admits three choices for the shared site, then two ways to distribute its two different letters. Each quadruple admits three pairings. The absence of nonidentity stabilizers through weight four also makes each newly reached syndrome worth exactly one correctable double.

| $L_4$ | Assignments | Largest $B_2$ | Assignments at this maximum |
|---:|---:|---:|---:|
| 278 | 19 | 684 | 3 |
| 280 | 547 | 688 | 4 |
| 282 | 3,858 | 687 | 4 |

No retained assignment gives fewer than 278 logical quadruples or corrects more than 688 doubles. The standard-library check independently enumerates Paulis of weights one through four on each saved design.

## Restricting the layout

Take the triangular lattice hexagon $\max(|i|,|j|,|i+j|)\le2$ and remove one of its 19 sites. Up to rotations and reflections the four possible holes are $(-2,0),(-2,1),(-1,0),(0,0)$. A displacement $(a,b)$ has ideal squared length $a^2+ab+b^2$. Require a check diameter of at most three lattice units and a connected nearest-neighbor graph on each check.

The [layout script](scripts/compact.py) joins two sites by a constraint edge if their squared distance exceeds nine. Injectively map all sites of positive degree to qubits, ensuring that each such edge maps to qubits sharing no check. Assign remaining qubits in all orders on the isolated sites. Test the ten check graphs for connectivity.

| Hole | Partial assignments | Connected completions |
|---|---:|---:|
| Corner | 2,256 | 804 |
| Edge midpoint | 256 | 160 |
| Inner ring | 144 | 16 |
| Center | 144 | 0 |

The resulting 980 assignments span 85 ordered matrix pairs. All have maximum squared diameter nine. Eight minimize $L_4$ at 288 and each corrects 670 doubles. The selected version has the fewest bridges among those eight. Without the last minimization of $L_4$, the largest $B_2$ in this class is 672. These finite results apply to the specified lattice and do not prove an optimum over arbitrary planar coordinates.
