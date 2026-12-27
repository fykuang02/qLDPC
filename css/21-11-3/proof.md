# Why check weight nine and 88 logical triples are sharp

[Study](README.md) · [中文证明](proof.zh-CN.md) · [Executable enumeration](scripts/check.py)

**Claim.** Let a binary CSS stabilizer code have $n\le21$, $k\ge11$ and $d\ge3$. The largest generator in any CSS check presentation has weight at least **9**. Under the cap of 9, at least **88** weight-three physical Pauli operators act nontrivially on the encoded space. We identify global phases only. The construction in this directory attains both bounds. The argument permits degenerate codes.

## The ranks and the columns are forced

Discard redundant checks and denote the ranks by $r,s$ with $r+s=n-k\le10$. For the X matrix let $t_X$ denote the number of distinct nonzero columns. For each zero column take its unit vector. For every repeat add its unit vector to that of a fixed representative. These $n-t_X$ vectors in the kernel are independent by their nonrepresentative coordinates.

Every one of them must be a Z stabilizer, since each has weight at most two. Thus $n-t_X\le s$ and

$$k+r\le t_X\le 2^r-1,\qquad k+s\le t_Z\le 2^s-1.$$

Both ranks are at least four. If $r=4$ then $k=11$, $t_X=15$ and $n-15=s$. The short vectors then span the entire Z space and cover at most $2s$ positions. This contradicts $t_Z\ge11+s$ for $s\le6$. Exchange X and Z for the other case. Hence $r=s=5$, $n=21$, $k=11$.

Suppose X has a zero or a repeat. The resulting nonzero Z stabilizer of weight at most two is a nonzero linear functional on the five-bit Z columns. It vanishes on exactly 15 of the 31 possible nonzero labels. At most two additional labels can occur, so $t_Z\le17$. This forces at least four independent short X stabilizers. Extend four of them to an X basis. At most eight positions lie in their combined supports. Elsewhere the fifth row alone can give at most one nonzero label. An invertible basis change preserves $t_X$, hence $t_X\le9$, contradicting $t_X\ge16$. The same argument applies on the other side.

## The two lower bounds

The 21 lightest distinct nonzero five-bit columns have $5+2\cdot10+3\cdot6=43$ ones. Five rows of weight eight could hold only 40. Every nonzero row combination has weight at least $21-15=6$, and a mixed stabilizer has the union of its two supports.

To enforce the cap of nine, omit ten of the 31 nonzero labels. Each bit must lose at least seven ones, for a total of at least 35. If only three omitted labels had weight at least four, the maximum would be $5+4+4+7\cdot3=34$. This gives a short exhaustive loop over heavy deletions and the remaining light ones.

The full 31-label set has 155 unordered triples summing to zero. Each point lies on 15 triples and each pair determines a unique triple. For the omitted set $D$ and the retained set $S$, inclusion-exclusion gives

$$T(S)=155-10\cdot15+\binom{10}{2}-T(D)=50-T(D).$$

| Retained triples | 44 | 45 | 46 | 47 | 48 |
|---|---:|---:|---:|---:|---:|
| Admissible column sets | 25 | 192 | 360 | 310 | 15 |

A triple of X columns summing to zero gives a Z logical, and conversely. No stabilizer has such low weight. A mixed triple must have both components of weight at least three, hence is YYY on a shared triple. Therefore $L_3=T_X+T_Z+|\mathcal T_X\cap\mathcal T_Z|\ge88$. All three examples have 44 triples per side with empty intersection.

## What the decoder counts

The 1,890 weight-two errors split into syndrome classes of sizes $c_s$. Distinct errors of weight at most two differ on at most four sites, so they cannot differ by a nontrivial stabilizer. With identity and all singles reserved, at most one double per remaining syndrome can be corrected. Choosing one whenever possible achieves this limit for the given code under perfect syndrome readout.

As an independent check, two distinct doubles of equal syndrome multiply to a logical of weight three or four. Each triple arises from six pairs of doubles, by choosing their shared site and splitting its Pauli in two ways. Each quadruple arises from its three pairings. Thus

$$\sum_s\binom{c_s}{2}=6L_3+3L_4.$$

The selected code gives $2169=6\cdot88+3\cdot547$. Our search does not establish a sharp bound for $L_4$, decoder success, or the geometric score.
