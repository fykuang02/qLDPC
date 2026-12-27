# A hierarchy of three sharp bounds for [[20,10,3]]

[Study](README.md) · [中文证明](proof.zh-CN.md) · [Executable checks](scripts/check.py)

For binary CSS stabilizer codes with $n\le20$, $k\ge10$ and $d\ge3$, the minimum possible maximum check weight is **8**. At that cap the minimum number of weight-three logical Paulis is **80**. Imposing both equalities forces **at least 451 weight-four logical Paulis**. The selected and alternative designs attain all three bounds. We count physical Pauli operators up to phase and exclude stabilizers. The proof allows degenerate codes.

## The ranks and the columns

Discard redundant check rows. Write $r,s$ for the two ranks, $r+s=n-k\le10$. If X has $t_X$ distinct nonzero column labels, choose one position for each such label. Every zero gives a unit vector in the kernel and every repeat gives a weight-two vector by pairing it with its representative. These $n-t_X$ vectors are independent by their distinct nonrepresentative coordinates. Distance at least three forces them into the Z check space. Thus

$$k+r\le t_X\le 2^r-1,\qquad k+s\le t_Z\le 2^s-1.$$

Both ranks are at least four. If $r=4$, at least $n-15\ge s-1$ independent short vectors belong to the Z space. Extend $s-1$ of them to a basis. They cover at most $2(s-1)$ positions, with at most one different nonzero label outside that union. This contradicts $t_Z\ge10+s$ since $s\le6$. Exchanging X and Z gives $r=s=5$ and hence $n=20$, $k=10$.

If X has a zero or repeat, a nonzero Z stabilizer has weight at most two. Viewed as a linear functional, it vanishes on exactly 15 nonzero labels in five bits. Thus $t_Z\le17$. The same kernel argument forces three independent short X vectors. Their combined supports cover at most six positions. The remaining two basis rows give at most three different nonzero labels outside. An invertible change of basis preserves the label count, so $t_X\le9$, contradicting $t_X\ge15$. By symmetry both sides have 20 distinct nonzero columns.

## First and second bounds

The lightest possible 20 columns contain $5+2\cdot10+3\cdot5=40$ ones. Each side therefore needs a check of weight at least eight. The cap of eight forces all five rows to have exactly eight ones. The columns must consist of all weight-one and weight-two labels, plus five weight-three labels with each bit present three times. The complements of those last five labels form a simple 2-regular graph on five vertices, necessarily a five-cycle. All $5!/10=12$ possibilities differ only by bit permutations.

The [enumeration](scripts/check.py) checks all 12 sets. Each has 40 unordered triples summing to zero. The 31 nonzero row combinations have weights 8, 10 and 12 with multiplicities 5, 16 and 10. Every mixed stabilizer has the union of its two supports. In particular, no nonidentity stabilizer has weight below eight.

A zero-sum X triple gives a pure Z logical, and conversely. In a mixed triple both nonempty components have weight at least three. Consequently the only mixed triples are YYY on shared triples. There are at least $40+40=80$ logical triples, with equality precisely for disjoint families.

## Third bound from commutation signs

Assume $L_3=80$ under this cap. Pick a stabilizer uniformly from the 1,024 possibilities. If its weight is $W$, the sum of its commutation signs against the 60 single errors is $T=60-4W$. Each occupied qubit gives two negative signs. By character orthogonality, $\mathbb E[T^j]$ counts ordered lists of $j$ single errors whose product commutes with every stabilizer.

| Order | Count | Reason |
|---:|---:|---|
| 0 | 1 | Empty product |
| 1 | 0 | No undetected single |
| 2 | 60 | Two identical singles |
| 3 | $120+6L_3=600$ | XYZ on one qubit in any order, or an ordered logical triple |
| 4 | $3\cdot60^2-2\cdot60+24(3L_3+L_4)=16440+24L_4$ | Identity, split triples or quadruples |

In the last row the identity count takes the three pairings and removes the extra copies of four equal letters. A logical triple has three choices of site to split into its two other letters. The resulting four errors have 24 orderings. Each logical quadruple also has 24 orderings.

All stabilizer weights are even because pure weights and cross intersections are even. Therefore $z=(14-W)/2$ is integral and $P(z)=(z+2)(z+1)z(z-1)\ge0$. Expanding gives $4096 P=T^4-160T^2+2304$. The moments give

$$\sum_{S}P(z(S))=2286+6L_4.$$

The identity and the pure stabilizers contribute $P(7)+10P(3)+32P(2)+20P(1)=4992$. For mixed elements only weights 8, 10 and 20 can contribute, with values 120, 24 and 24. With $M_w$ denoting their counts, we get

$$L_4=451+4(5M_8+M_{10}+M_{20}).$$

Equality means that all mixed weights lie in $\{12,14,16,18\}$. The moments through order three then form a nonsingular Vandermonde system for their multiplicities. The full stabilizer distribution is as follows.

| Weight | 0 | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Count | 1 | 10 | 32 | 64 | 344 | 469 | 104 | 0 |

Both connected examples have this distribution. They correct different numbers of double errors, so the distribution alone does not determine that count.

## Independent collision check

For a syndrome containing $c_s$ weight-two errors, each pair multiplies to a logical of weight three or four. A triple has three choices of shared site and two assignments for the letters there. A quadruple has three pairings. Thus $\sum_s\binom{c_s}{2}=6L_3+3L_4$, which gives 1,833 for either connected example. The checker also counts logicals directly by syndrome and weight.
