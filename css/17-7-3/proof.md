# Optimal check weight and logical counts for [[17,7,3]]

[Study](README.md) · [中文证明](proof.zh-CN.md) · [Column sets](scripts/check_bounds.py) · [Commuting pairs](scripts/classify.py) · [Layout enumeration](scripts/compact.py)

Consider binary CSS codes with $n\le17$, $k\ge7$ and $d\ge3$, including degenerate codes. Let $w$ denote maximum check weight. Count physical logical Paulis of weight $j$ up to phase, excluding stabilizers, and call the count $L_j$. Let $B_2$ count the correctable doubles for a minimum-weight recovery with perfect syndrome measurements.

| Successive constraints | Sharp result |
|---|---|
| Only the conditions above | $w\ge7$ |
| Also $w=7$ | $L_3\ge36$ |
| Also $L_3=36$ | $L_4\ge228$ and $B_2\le713$ |
| Also the compact layout conditions below | $L_4\ge228$ and $B_2\le710$ |

The [wider design](data/alternative.json) simultaneously attains the two bounds in the third row. The [competition design](data/selected.json) does so for the last row. The two upper bounds for double recovery also hold for any deterministic recovery that corrects identity and all singles in these classes.

## Short stabilizers and ranks

Remove redundant checks. Let $r,s$ be the X and Z ranks. Given $t_X$ distinct nonzero X column labels, choose a representative of each. Zero columns and repetitions yield $n-t_X$ independent kernel words of weight at most two. Take a unit vector at a zero or pair a repeat with its representative. By distance these words are Z stabilizers. Thus

$$k+r\le t_X\le 2^r-1,\qquad k+s\le t_Z\le 2^s-1.$$

Both ranks are at least four and $r+s\le10$. In a basis of rank $b$ starting with $j$ independent words of weight at most two, there are at most $2j+2^{b-j}-1$ distinct nonzero labels. The first $j$ checks touch at most $2j$ sites, and elsewhere only the remaining bits can be nonzero. A change of basis preserves the label count.

Assume $w\le7$. If $r=4$, all 15 nonzero labels cannot occur because every nonzero row would then have weight at least eight. Hence $n-t_X\ge s-3$. Starting a Z basis with $s-3$ short words gives

$$s+7\le t_Z\le 2(s-3)+7=2s+1.$$

This forces $s=6$, $t_Z=13$, $n=17$ and $k=7$. The four independent short X words then span the entire X space and cover at most eight sites, contradicting $t_X\ge11$. By symmetry the only possibility is $r=s=5$, $n=17$, $k=7$.

If either side had at most 15 distinct nonzero labels, two independent short checks on the opposite side would give at most 11 distinct nonzero labels there, below 12. Thus each side has at least 16. Suppose a nonzero short check exists. In a basis starting with it, outside its support at least 14 of the 15 nonzero four-bit labels occur. Each original generator independent of this check has weight at least seven outside, so must vanish on the support. Thus the support contains at most one distinct nonzero label. At least 15 distinct nonzero labels remain outside. This forces weight at least eight there, a contradiction. Therefore both sides have 17 distinct nonzero labels.

The lightest possible 17 columns contain $5+2\cdot10+3\cdot2=31$ ones. Five checks of weight six cannot suffice.

## The smallest triple count

Order the 31 possible labels by weight and enumerate increasing sets of size 17. Stop when the lightest completion exceeds 35 ones. Keep sets with at most seven ones per bit. The [standard-library checker](scripts/check_bounds.py) gives the following distribution.

| Zero-XOR triples | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Label sets | 10 | 0 | 120 | 600 | 2,135 | 5,280 | 4,710 | 1,960 | 435 | 60 | 25 |

Across all 15,335 sets no nonzero row combination weighs below four. The support of a mixed stabilizer is the union of the supports of its components. An undetected nonempty component needs at least three sites. Thus each zero-sum triple gives a pure logical on the opposite side. Shared triples add YYY. Equality $L_3=36$ requires minimizing sets on both sides and no shared triple.

The ten minimizing sets form a single orbit under bit permutations. Each has five nonzero row combinations of weight 7, nine of weight 8, ten of weight 9, five of weight 10, one of weight 11 and one of weight 14. The five rows at the cap are therefore forced up to ordering. Extra nonzero checks at that cap could only repeat existing ones.

## Pair classification

Use independent row permutations to normalize both sets. Permute sites to put X in increasing order. The labels on both sides are

$$\{1,2,3,4,5,7,8,9,11,13,16,18,20,22,24,26,28\}.$$

The outer bit values 1 and 16 define disjoint Z supports $U,V$ of size seven. The remaining sites $C$ have labels 2, 4, 8. On each of $U,V$ the middle three bits take values 0 through 6 exactly once.

1. Enumerate disjoint seven-subsets $U,V$ each having zero X-label XOR. These conditions express the two outer commutation constraints. Put the lexicographically smaller subset first by exchanging the outer Z bits.
2. Keep the least $C$ under permutations of the middle three X bits and of the outer two X bits. These permutations preserve the X label set. Order the Z labels on $C$ by permuting the middle Z bits. This leaves 174 partitions.
3. For each of $7!$ assignments on $U$, compute three X-label XOR sums, one for each middle Z-bit support. Store every assignment indexed by its tuple. For each assignment on $V$, retrieve the entire list whose tuple cancels the contributions of $V$ and $C$. This enforces all the remaining commutation conditions.

The [complete calculation](scripts/classify.py) produces 169,472 commuting assignments. Among them 98,770 have no shared triple. These counts after partial symmetry reduction can include equivalent codes.

There are $9\binom{17}{2}=1224$ doubles. None of the nonidentity stabilizers has weight below seven. Two different errors of weight at most two therefore cannot differ by a stabilizer. Each syndrome newly reached by the doubles accounts for one correctable double after reserving the identity and all singles. For $c_s$ doubles of syndrome $s$,

$$\sum_s \binom{c_s}{2}=6L_3+3L_4.$$

Two distinct doubles of equal syndrome multiply to a logical triple or quadruple. For a triple one chooses a shared site and one of two assignments of its letters. A quadruple permits three pairings. The checker also counts the logicals directly on the saved examples.

| $L_4$ | Assignments | Best $B_2$ | Multiplicity at that maximum |
|---:|---:|---:|---:|
| 228 | 484 | 713 | 4 |
| 230 | 3,004 | 711 | 4 |
| 232 | 9,898 | 709 | 4 |

No assignment has $L_4<228$ or $B_2>713$. All four maximizers of $B_2$ attain $L_4=228$.

## Compact layout constraint

Take the triangular lattice hexagon $\max(|i|,|j|,|i+j|)\le2$ and remove two of the 19 sites. A displacement $(a,b)$ has ideal squared length $a^2+ab+b^2$. Require each check to be connected by nearest-neighbor edges and have diameter at most three lattice units.

The 171 pairs of holes give 22 representatives under rotations and reflections. Join two sites by a constraint edge when their squared distance exceeds nine. The [layout script](scripts/compact.py) assigns qubits to the nonisolated sites by injective backtracking. A constraint edge requires that its qubits share no check. A qubit must have at least as many available partners as the site's constraint degree. Try every ordering on the remaining isolated sites and test all ten check graphs for connectivity. The earlier row and column permutations preserve the layout problem.

There are 83,616 partial assignments and 50,952 connected completions on 2,216 ordered pairs of matrices. All connected completions have maximum squared diameter nine. Of these, 656 have $L_4=228$, and 572 of the 656 attain the compact maximum $B_2=710$. Among those 572, the least total bridge count is 22. Raising the squared diameter limit to twelve for the four assignments with $B_2=713$ gives 312 connected completions. This classification does not establish optimality over arbitrary planar coordinates.
