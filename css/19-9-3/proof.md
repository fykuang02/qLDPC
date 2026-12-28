# Three sharp bounds for [[19,9,3]]

[Study](README.md) · [中文证明](proof.zh-CN.md) · [Executable proof](scripts/check.py)

Within the binary CSS class with $n\le19$, $k\ge9$ and $d\ge3$, the minimum maximum check weight is **8**. At cap eight the smallest possible number of weight-three logical Paulis is **62**. If both equalities hold, at least **358** weight-four logical Paulis are necessary. Both connected designs attain all three bounds. We count physical Pauli operators up to global phase, excluding stabilizers. Degenerate codes are allowed in the proof.

## Ranks and column labels

Remove redundant rows. Let $r,s$ be the X and Z ranks, so $r+s=n-k\le10$. If the X matrix has $t_X$ distinct nonzero column labels, choose a representative for each. Every zero gives a unit vector in the kernel. Each repeat gives a weight-two kernel vector by pairing it with its representative. These $n-t_X$ vectors are independent by their distinct nonrepresentative coordinates. They are Z stabilizers by the distance assumption. Consequently

$$k+r\le t_X\le 2^r-1,\qquad k+s\le t_Z\le 2^s-1.$$

Both ranks are at least four. If $r=4$, then $n-15\ge s-2$ independent short vectors lie in the Z space. Extend $s-2$ of them to a basis. Their supports cover at most $2(s-2)$ positions. The last two basis rows can give at most three distinct nonzero labels outside. This contradicts $t_Z\ge9+s$ since $s\le6$. Exchanging the roles excludes rank four on either side. Thus $r=s=5$, $n=19$, $k=9$.

If X has a zero or repeat, there is a nonzero Z stabilizer of weight at most two. The corresponding nonzero linear functional vanishes on just 15 nonzero five-bit labels, so $t_Z\le17$. This forces two independent short X vectors, supported on at most four sites in total. The remaining three basis rows give at most seven distinct nonzero labels outside. Since invertible row operations preserve label counts, we get $t_X\le11$, contradicting $t_X\ge14$. Both sides therefore have 19 distinct nonzero columns.

## Maximum row weight and logical triples

The lightest possible 19 columns contain $5+2\cdot10+3\cdot4=37$ ones, more than five rows of weight seven could accommodate. Each nonzero row combination weighs at least $19-15=4$. A mixed stabilizer has the union of its two supports. This already rules out stabilizers through weight three.

To impose cap eight, enumerate increasing subsequences of 19 labels from the 31 nonzero five-bit vectors sorted by weight. Stop extending a prefix when even the lightest completion exceeds 40 ones. Check the five row weights at each surviving leaf. Count the triples $a<b<c$ with $a\oplus b=c$ in each set.

| Triples | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Admissible sets | 260 | 125 | 2,850 | 1,260 | 990 | 60 | 0 | 5 |

All 5,550 sets are covered by this finite calculation. A zero-sum X triple gives a pure Z logical, and conversely. Each nonempty component of an undetected error has weight at least three. A mixed triple must therefore be YYY on a common triple. Thus $L_3\ge31+31=62$. Equality requires two minimizing sets with disjoint triple families.

## The fourth moment at equality

The [enumerator](scripts/check.py) checks that in every one of the 260 minimizing sets all five rows have weight eight. The 31 nonzero row combinations have multiplicities 8, 19, 3 and 1 at weights 8, 10, 12 and 14. Hence every nonidentity stabilizer weighs at least eight. All weights are even because the two pure components have even weights and even intersection.

Pick a stabilizer uniformly from 1,024 possibilities. If its weight is $W$, its commutation signs against the 57 single errors sum to $T=57-4W$. Every occupied site gives two negative signs. By character orthogonality, $\mathbb E[T^j]$ counts ordered lists of $j$ single errors whose product commutes with the entire stabilizer group.

| Order | Moment | Contribution |
|---:|---:|---|
| 0 | 1 | Empty list |
| 1 | 0 | No undetected single |
| 2 | 57 | Pairs of identical singles |
| 3 | $114+6L_3=486$ | XYZ at one site in any order, or a logical triple |
| 4 | $3\cdot57^2-2\cdot57+24(3L_3+L_4)=14097+24L_4$ | Identity, split triples and logical quadruples |

At fourth order the identity count uses the three pairings, subtracting two copies of every all-equal list. Each triple allows three choices of the site at which to split a Pauli into the other two letters. Each choice yields 24 orderings, as does each logical quadruple.

Put $z=(14-W)/2=(T-1)/8$. This is an integer, so $P=(z+2)(z+1)z(z-1)\ge0$. Expanding gives

$$4096P=T^4+12T^3-106T^2-852T+945.$$

Summing over the group gives $3708+6L_4$. Identity and pure terms contribute $3024+16\cdot120+38\cdot24=5856$. Among mixed stabilizers only weights 8 and 10 contribute nonzero terms. Let $M_w$ count mixed stabilizers of weight $w$. We obtain

$$L_4=358+4(5M_8+M_{10}).$$

Equality restricts mixed weights to $12,14,16,18$. Moments zero through three form a nonsingular Vandermonde system for their counts. The resulting full distribution is

| Weight | 0 | 8 | 10 | 12 | 14 | 16 | 18 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Count | 1 | 16 | 38 | 130 | 482 | 325 | 32 |

The condition $L_3=62$ matters. The earlier unrestricted [19-9-3-c](https://github.com/unitaryfoundation/qldpc-challenge/blob/9a89fa19101f89b813f153e024405e6ad23de6e9/codes/19-9-3-c.json) has $L_3=67$ and $L_4=354$.

## Independent count using pairs of doubles

If syndrome $s$ contains $c_s$ doubles, each pair multiplies to a logical triple or quadruple. A triple has three choices of shared site and two assignments of the letters there. Each quadruple has three pairings. Consequently $\sum_s\binom{c_s}{2}=6L_3+3L_4=1446$ for the two connected examples. The checker also counts logicals directly by syndrome and weight.
