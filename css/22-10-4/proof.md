# Sharp bounds for the binary CSS code [[22,10,4]]

[Study](README.md) · [中文证明](proof.zh-CN.md) · [Selected matrices](data/selected.json) · [Checker](scripts/check.py)

Consider binary CSS codes with $n\le 22$, $k\ge 10$ and $d\ge 4$, including degenerate codes. Let $w$ be the maximum weight of a supplied X or Z check. Let $L_4$ count the physical Pauli operators of weight four that commute with every check and lie outside the stabilizer. We ignore global phase and count different physical representatives of one logical operator separately.

| Conditions | Conclusion |
|---|---|
| The parameter inequalities above | $n=22$, $k=10$, both check ranks are six and $w\ge 10$, with at least 108 incidences |
| The same inequalities, with any check weight | $L_4\ge 504$ |
| Also $L_4=504$ | Every minimum-weight recovery with perfect syndrome readout corrects exactly **1,679 of 2,079** double errors |

The [selected code](data/selected.json) attains all three lower bounds. The proof uses no assumption on the layout.

## 1. Independent positions in the presence of degeneracy

Choose independent rows from the two check matrices, spanning the same spaces $C_X,C_Z$ as the supplied checks. Write $H_X,H_Z$ for the resulting matrices, $r,s$ for their ranks and $x_i,z_i$ for their columns. We have $C_X\perp C_Z$ and $n=k+r+s$. Call a set of binary vectors **sum-free** if it excludes zero and contains no three distinct members summing to zero.

For any vector $u$ of weight at most three, $H_Xu=0$ implies $u\in C_Z$. Otherwise the Z operator supported on $u$ would contradict the distance. Choose $n-s=k+r$ positions whose unit vectors have images forming a basis of $\mathbb F_2^n/C_Z$. Call these the X basis positions. Their X columns are distinct and sum-free. A zero column, a repeated pair or a zero-sum triple would give a dependence among the chosen images. The symmetric argument gives $k+s$ Z basis positions.

A nonempty sum-free set in dimension $b$ has at most $2^{b-1}$ points, since translation by one of its members gives a disjoint set. Dimension zero cannot contain a nonempty sum-free set. Hence

$$
k+r\le 2^{r-1},\qquad k+s\le 2^{s-1}.
$$

Both ranks are at least five and their sum is at most twelve.

Two consequences of the distance condition will be useful.

* If $m$ positions have $t$ distinct nonzero X columns, they yield $m-t$ independent words in $C_Z$ of weight at most two. Keep a representative for each nonzero label. Take $e_i$ for a zero column and $e_i+e_j$ for a repeat $i$ of representative $j$. Each word has a distinct nonrepresentative position.
* If $j$ independent X words have a union of supports of size $h$, start a basis of $C_X$ with them. The other columns lie in a subspace of dimension $r-j$. At least $k+r-h$ X basis positions remain there. An invertible row operation preserves all dependencies among columns.

Both statements hold with X and Z exchanged.

## 2. Two facts about sum-free sets

In dimension five every sum-free set of size at least 11 lies in an affine hyperplane $f(x)=1$ for some nonzero linear functional $f$. In dimension six the same holds for every sum-free set of size at least 21.

Indeed, if the linear equations $f(x)=1$ are inconsistent, an odd number of distinct points have sum zero. Choose a shortest such relation. No proper nonempty subset can be dependent, because an odd zero-sum subset would be shorter and an even zero-sum subset could be removed. The length is at most the dimension plus one. Sum-freeness leaves only five or seven.

A relation of length seven spans dimension six. Every vector is a sum of at most three of those seven points, by replacing a representing subset by its complement if necessary. An additional point must be a sum of two or three. The first case gives a forbidden triple. In the second case the point also equals the sum of the complementary four, giving a shorter odd relation.

For length five, let $C$ be the five points and $H$ their four-dimensional span. Every nonzero vector of $H$ is uniquely a point of $C$ or a sum of two points of $C$. In any occupied coset of $H$, translate one point of the intersection to zero. All other translated points must be pair sums, because a difference in $C$ would give a forbidden triple in the original set. The pairs must intersect one another. The sum of two disjoint pairs would be the fifth member of $C$, again a forbidden difference. A pairwise intersecting family of pairs on five elements has at most four members. A common vertex allows four, and in the absence of a common vertex the family lies in a triangle. Thus each coset has at most five points. There are two cosets in dimension five and four in dimension six, proving the claims.

We also need a statement about columns outside the chosen basis positions. Suppose a five-dimensional subspace contains at least 11 X basis columns, forming a set $B$. By the preceding result $B$ lies in a 16-point affine hyperplane $A$ of this subspace. **Every nonzero X column in the subspace lies in $A$.** To see this, let $v$ be a nonzero column outside $A$ in the subspace. Translation by $v$ preserves $A$, so

$$
|B\cap(B+v)|\ge 2|B|-16\ge 6.
$$

Thus at least three disjoint pairs of basis columns sum to $v$. Each pair together with the position of $v$ gives a word in $C_Z$ by the distance condition. Adding two such words cancels that position and contradicts independence in the quotient.

## 3. The ranks and the absence of short stabilizers

Suppose $r=5$. At least 15 X basis columns lie in dimension five, so all nonzero X labels belong to a set of size at most 16. This gives at least $n-16\ge s-1$ independent Z words of weight at most two. Start a Z basis with $s-1$ of them. Outside their supports at least

$$
k+s-2(s-1)\ge 12-s\ge 5
$$

Z basis columns lie in dimension one, impossible. Here $s\le 7$ follows from the rank sum. Symmetry excludes $s=5$. Consequently $r=s=6$, $n=22$ and $k=10$.

If a nonzero X word had weight at most three, at least 19 positions outside its support would lie in dimension five after a change of basis. At least $16-3=13$ of these would be X basis positions. Section 2 bounds the number of distinct nonzero X columns there by 16, giving three independent Z words of weight at most two. Outside their combined supports at least $16-6=10$ Z basis columns would lie in dimension three, exceeding the limit of four. The same reasoning applies to Z words.

Thus neither row space contains a nonzero word of weight below four. The distance condition now forces **all 22 columns on each side to be distinct and sum-free**. This conclusion includes the initially allowed degenerate case.

## 4. The maximum check weight

By Section 2 each column set is contained in an affine hyperplane $f(x)=1$ in dimension six. Both row spaces therefore contain the all-ones word. Orthogonality makes every word of either space even in weight.

Return to the independent rows selected from the supplied checks. If the defining functional on the X side uses $h$ coordinates, the hyperplane contains $h$ unit vectors and $h(6-h)$ vectors of weight two. Counting ones by columns gives

$$
6w\ \ge\ 3\cdot22-2h-h(6-h)=50+(h-4)^2>48.
$$

At least one row weighs more than eight. Since all weights are even, **$w\ge 10$**.

## 5. Weight-four logical Paulis

Identify one of the two affine hyperplanes with $\mathbb F_2^5$ and let $S$ be its 22 column labels in these coordinates. The sum of four labels vanishes exactly when it did before this change, since translation cancels four times.

The row space has 64 words. Apart from zero and the all-ones word, they form 31 complementary pairs. Every nonconstant affine functional is one on 16 of the 32 possible points. Its restriction to $S$ therefore has weight between six and 16. With even weights, the only pairs are $6/16$, $8/14$ and $10/12$. Write $a,b,c$ for their multiplicities.

For $u\in\mathbb F_2^5$, put $F(u)=\sum_{x\in S}(-1)^{u\cdot x}$. Each nonzero $u$ corresponds to one complementary pair of affine functionals. The magnitudes of the 31 nontrivial sums are $10,6,2$ with multiplicities $a,b,c$. The trivial sum is 22. Character orthogonality gives

$$
a+b+c=31,\qquad
100a+36b+4c=32\cdot22-22^2=220.
$$

Thus $3a+b=3$ and $a$ is zero or one. Orthogonality also gives the number of ordered zero-sum quadruples as $\sum_u F(u)^4/32$. Among these, $22+6\binom{22}{2}$ have repetitions, either four equal entries or two equal pairs. Dividing the remaining count by $4!$ yields the number of zero-sum four-element sets

$$
Q=\frac{1}{24}\left(\frac{22^4+10^4a+6^4b+2^4c}{32}
-22-6\binom{22}{2}\right)=252+8a.
$$

Write $Q_X,Q_Z$ for the two counts and $I$ for the number of supports common to both families. A commuting Pauli $X^u Z^v$ must satisfy $H_Zu=H_Xv=0$. Each nonzero component needs at least four positions. At total weight four a mixed operator must therefore be Y on the same four positions in both components. Every such operator contributes one common support. Since all nonzero row words weigh at least six and a mixed stabilizer has the union of its component supports, no weight-four stabilizer needs to be removed. Hence

$$
L_4=Q_X+Q_Z+I=504+8(a_X+a_Z)+I\ge 504.
$$

Equality holds exactly when $a_X=a_Z=0$ and $I=0$. In this case the weight enumerator on **each** side is

$$
1+3z^8+28z^{10}+28z^{12}+3z^{14}+z^{22}.
$$

For the [selected matrices](data/selected.json), the [checker](scripts/check.py) gives a finite way to verify attainment. Form the 64 row combinations per side, check the two ranks, the cross products and the maximum supplied check weight of ten. The spectrum above holds on both sides. No set of one to three columns sums to zero, and the two families of 252 zero-sum four-element supports are disjoint. These facts give distance exactly four and $L_4=504$.

### Total number of incidences and weight five

If $a=0$, at most three nonzero row words weigh less than ten and each weighs eight. If $a=1$, only one does, and it weighs six. Any basis on either side thus has total weight at least $\min(3\cdot8+3\cdot10,6+5\cdot10)=54$. A generating set contains a basis. The selected design has exactly **108** check incidences and attains this bound.

Since both row spaces contain the all-ones word, every vector in either kernel has even weight. A commuting operator of weight five must have two nonzero components of weight four whose supports meet on three sites. Conversely each such X/Z pair gives one weight-five logical Pauli, since every nonzero stabilizer has weight at least six. The selected pair has **642** such operators. This is a direct count for these matrices. The argument gives no global lower bound of 642.

## 6. Double errors at equality

Two distinct double errors with equal syndrome have an undetected product of weight at most four. It must weigh exactly four and be pure X or pure Z, since there are no short stabilizers and $I=0$. Their supports must be disjoint, so collisions occur only among XX errors or among ZZ errors.

An XX syndrome is a sum of two distinct Z columns. All 31 nonzero vectors in the five-dimensional translation space occur, since $|S|=22>32/2$ implies $S\cap(S+t)\ne\varnothing$ for each nonzero translation $t$. The same count holds for ZZ. No double shares a syndrome with the identity or any single error. Every syndrome reached by doubles has minimum weight two, and any minimum-weight recovery corrects exactly one of the doubles in it. Two distinct doubles cannot differ by a stabilizer of weight at most four. Thus the count is

$$
9\binom{22}{2}-2\binom{22}{2}+2\cdot31
=2079-462+62=\boxed{1679}.
$$

## 7. The initial column sets in the search

This last observation concerns only seeds consisting of all six units and 16 distinct weight-three labels on a side, with even row weights at most ten. Their total column weight is 54. These labels are distinct, span dimension six and lie in the odd-parity hyperplane. Section 5 therefore applies to their spectrum. If $a=1$, then $b=0$ and the row space contains only one word lighter than ten apart from zero. Six independent rows would require at least $6+5\cdot10=56$ ones. Thus $a=0$ and the six rows must consist of three of weight eight and three of weight ten.

With all 20 triples present, each bit occurs 11 times including its unit. The four omitted triples therefore have degrees $3,3,3,1,1,1$. Call the first three bits high-degree bits. Their nine occurrences force one omitted triple to contain all three, since otherwise the four triples would provide at most eight occurrences. The other three triples each contain two high-degree bits and one low-degree bit. Each high-degree bit is omitted once among these three pairs and each low-degree bit occurs once. Up to bit permutations the missing triples are

$$
\{0,1,2\},\quad\{1,2,3\},\quad\{0,2,4\},\quad\{0,1,5\}.
$$

This proves uniqueness of the seed **set** within the specified category. The pairing of the two sides and the choice of final check bases remain free. A change of basis can change individual column weights while preserving all zero-sum supports.
