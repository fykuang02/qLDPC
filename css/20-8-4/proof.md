# Sharp bounds for the binary CSS code [[20,8,4]]

[Study](README.md) · [中文说明](README.zh-CN.md) · [中文证明](proof.zh-CN.md) · [Selected code](data/selected.json) · [Checker](scripts/check.py)

Consider binary CSS codes with $n\le 20$, $k\ge 8$ and $d\ge 4$. We allow degenerate codes. Let $w$ be the largest weight of a supplied X or Z check. Let $L_4$ count physical weight-four Pauli operators that commute with every check and are outside the stabilizer. We ignore global phase and count different physical representatives of the same logical operator separately.

| Conditions | Conclusion |
|---|---|
| Only the parameter inequalities above | $n=20$, $k=8$, both check ranks are six, and $w\ge 8$ |
| Also $w=8$ | $L_4\ge 330$ |
| Also $L_4=330$ | Every minimum-weight recovery with perfect syndrome readout corrects exactly **1,392 of 1,710** weight-two errors |

The [selected code](data/selected.json) attains both lower bounds. The argument below separates the algebraic bounds from the finite checks needed to verify attainment. It places no restriction on the layout.

## 1. Independent positions and short stabilizers

Take independent rows from each supplied check matrix, retaining their row spaces $C_X,C_Z$ and ranks $r,s$. Then $C_X\perp C_Z$ and $n=k+r+s$. Write $x_i$ for column $i$ of the resulting X matrix $H_X$. The analogous Z notation will be used throughout. A set of vectors is **sum-free** here if it excludes zero and has no three distinct members summing to zero.

For every vector $u$ of weight at most three, $H_Xu=0$ implies $u\in C_Z$. Indeed, otherwise the corresponding Z operator would contradict the distance. Choose $k+r=n-s$ positions for which the images of the unit vectors $e_i$ form a basis of $\mathbb F_2^n/C_Z$. Call these the X basis positions. Their X columns are distinct and sum-free. A zero column, a repeated pair or a zero-sum triple would give a dependence among the chosen images. The same argument gives $k+s$ Z basis positions, which may be different.

In dimension $b\ge 1$ a sum-free set has size at most $2^{b-1}$, since translation by any of its members produces a disjoint set. Rank zero cannot supply even one nonzero column. Thus $k+r\le 2^{r-1}$ and $k+s\le 2^{s-1}$, so both ranks are at least five. Their sum is at most twelve.

We will use two observations.

* If a group of $m$ positions has $t$ distinct nonzero X columns, then $C_Z$ contains $m-t$ independent words of weight at most two. Keep one representative of each nonzero label. Use $e_i$ for each zero column and $e_i+e_j$ for each repeat $i$ of its representative $j$. Each word has its own nonrepresentative position.
* If $j$ independent X words are supported on a union of $h$ positions, start a basis of $C_X$ with those words. The other positions have their X columns in a subspace of dimension $r-j$. At least $k+r-h$ X basis positions remain there. Changing the row basis preserves all relations between columns.

## 2. A sum-free set in dimensions five and six

We need two facts about subsets of a binary vector space.

1. A sum-free set of at least 11 points in dimension five lies in an affine hyperplane $f(x)=1$ for a nonzero linear functional $f$.
2. A sum-free set of 20 points in dimension six has the same property unless at least one coordinate is one on exactly ten points.

To prove them, suppose no such $f$ exists. The equations $f(x)=1$ are inconsistent, so an odd number of distinct points sum to zero. A shortest such relation has no proper nonempty dependent subset. An odd subset would already be shorter, and an even subset could be removed. Its length is therefore at most the dimension plus one, and sum-freeness leaves only five or seven.

If the length is seven, the seven points span dimension six. Each vector has a representation using at most three of them, by taking the complement of a subset if needed. Any additional point would be a sum of two or three of the seven. The first case gives a zero-sum triple. In the second case the same point is a sum of the complementary four, giving an odd relation of length five. Neither is possible.

For length five, write $C$ for the five points and $H$ for their four-dimensional span. Each nonzero element of $H$ is uniquely either a member of $C$ or a sum of a pair from $C$. Consider one coset of $H$ meeting the set. Translate a chosen point of the intersection to zero. Each other translated point is a pair sum, since a difference in $C$ would give a forbidden triple in the original set. The pairs must intersect one another, since the sum of two disjoint pairs is the remaining member of $C$. A pairwise intersecting family of pairs on five elements has size at most four. If there is no common vertex, the family is contained in a triangle. Thus the coset contains at most five points, and equality requires a star of four pairs. In that case the five points are a translate of $C$.

In dimension five the two cosets give at most ten points. In dimension six, reaching 20 requires equality in all four cosets. The set is then the union of $C$ and $C+t_i$ for the three other cosets. The sum $t_1+t_2+t_3$ lies in $H$. Every nonzero element of $H$ is a sum of three members of $C$, with repetition allowed. For a pair sum use the complementary three, and for a singleton add the same member twice. Hence a nonzero sum of the three translations would give a zero-sum triple across distinct cosets. Consequently $t_1+t_2+t_3=0$. The four translations including zero form a two-dimensional subspace $T$ complementary to $H$. The set is a union of five cosets of $T$. A coordinate nonzero on $T$ takes value one twice in each such coset, proving the second fact.

We will also use a consequence of the first fact. Suppose a five-dimensional subspace contains at least 11 X basis columns. They lie in a 16-point affine hyperplane $A$ in that subspace. **Every nonzero X column in the subspace belongs to $A$.** Indeed, if $v$ is nonzero and outside $A$, translation by $v$ preserves $A$. For the set $B$ of these basis columns,

$$
|B\cap(B+v)|\ge 2|B|-16\ge 6.
$$

Thus $v$ is a sum of at least three disjoint pairs of basis columns. If $v$ occurred as a column, two such pairs together with that position would give two weight-three words of $C_Z$. Adding them cancels the extra position and contradicts independence in the quotient.

## 3. Both ranks are six and short stabilizers are impossible

Suppose $r=5$. There are at least 13 X basis columns, so Section 2 bounds the number of distinct nonzero X columns by 16. There are at least $n-16\ge s-3$ independent Z words of weight at most two. Choose $s-3$ of them. Outside their supports a space of dimension three contains at least

$$
k+s-2(s-3)\ge 14-s\ge 7
$$

Z basis columns, since $s\le 7$. This exceeds the sum-free limit of four. Interchanging X and Z excludes $s=5$. The parameter inequalities now force $r=s=6$, $n=20$, $k=8$.

Two independent X words of weight at most two would leave at least $14-4=10$ X basis columns in dimension four, exceeding eight. This also holds on the Z side. A single nonzero X word of weight at most two would leave at least 18 positions, including at least 12 X basis columns, in a five-dimensional subspace. By Section 2 there would be at most 16 distinct nonzero X columns there, forcing two independent short Z words, already excluded. Finally a weight-three X word would leave 17 positions including at least 11 X basis columns in dimension five, forcing one Z word of weight at most two. By symmetry neither side has a nonzero word of weight below four.

It follows from the distance condition that **all 20 columns on each side are distinct and sum-free**. This conclusion was derived without assuming nondegeneracy.

## 4. Maximum check weight

If $w\le 8$, the ten-point coordinate alternative in Section 2 is impossible for the independent rows selected from the supplied checks. On each side all 20 columns must therefore lie in an affine hyperplane $f(x)=1$. If $f$ uses $h$ of the six coordinates, that hyperplane contains just $h$ unit vectors and $h(6-h)$ vectors of weight two. Counting the ones in the X matrix by columns gives

$$
6w\ \ge\ 3\cdot20-2h-h(6-h)=44+(h-4)^2.
$$

Hence $w\ge 8$. At $w=8$ both row spaces contain the all-ones word, given by the corresponding functional $f$. Orthogonality then makes every row combination on either side even in weight.

## 5. Counting physical logical operators of weight four

Assume $w=8$. On one side, identify the affine hyperplane with $\mathbb F_2^5$ and let $S$ be the 20 column labels in those coordinates. The sum of four labels is zero before this identification exactly when it is zero afterwards, since translation cancels four times.

The 62 row combinations other than zero and the all-ones word form 31 complementary pairs. Their possible weights are $4/16$, $6/14$, $8/12$ and $10/10$. Let $a,b,c$ count the first three types of pairs. Each nonzero linear functional on the five-dimensional translation space has two extensions to the original six-dimensional space. They differ by $f$, giving a complementary pair. Thus the 31 nontrivial character sums $F(u)=\sum_{x\in S}(-1)^{u\cdot x}$ have absolute values $12,8,4,0$ with those multiplicities. The trivial sum is 20.

Character orthogonality gives $\sum_u F(u)^2=32\cdot20$, hence $9a+4b+c=15$. It also counts ordered zero-sum quadruples as

$$
\frac{20^4+12^4a+8^4b+4^4c}{32}
=5120+576a+96b.
$$

Repeated entries account for $20+6\binom{20}{2}$ tuples, either four equal or two equal pairs. Dividing the remaining count by $4!$ gives the number of four-element zero-sum supports

$$
Q=165+24a+4b.
$$

Use subscripts X and Z for the respective column sets. Let $I$ be the number of four-element supports with zero sum on **both** sides. Let $J$ count the four-element supports whose indicator lies in **both row spaces**.

For a Pauli $X^u Z^v$ to commute with every check we need $H_Zu=H_Xv=0$. Each nonzero component has weight at least four. If both are present at total weight four, their supports must coincide, so the operator is Y on all four sites. The total commuting count is $Q_X+Q_Z+I$. The pure X and pure Z stabilizers contribute $a_X+a_Z$ because each $4/16$ pair supplies exactly one weight-four word. A mixed stabilizer of weight four must be the product of pure stabilizers on the same support, giving exactly $J$ more. Orthogonality implies $J\le I$. Therefore

$$
L_4=330+23(a_X+a_Z)+4(b_X+b_Z)+(I-J)\ \ge\ 330.
$$

Equality requires all four numbers $a_X,a_Z,b_X,b_Z$ to vanish. Then $J=0$, so equality also requires $I=0$. Conversely these conditions suffice.

### Checking attainment

For the [selected matrices](data/selected.json), the [checker](scripts/check.py) provides a finite test of the equality conditions. Each side has rank six, the cross products vanish over $\mathbb F_2$, and the maximum check weight is eight. Each side has 20 distinct nonzero columns with no zero-sum triple. The row-space weight enumerator on **each** side is

$$
1+15z^8+32z^{10}+15z^{12}+z^{20}.
$$

The two families of 165 zero-sum four-element supports have empty intersection. These facts can be checked directly by forming the 64 row combinations on each side and taking column sums on all subsets of size at most four. They give $L_4=330$. There are no smaller undetected errors, and the weight-four logicals witness $d=4$.

## 6. Exactly 1,392 correctable double errors at equality

At equality there is no nonidentity stabilizer of weight at most four. There is also no mixed commuting Pauli of weight four, since $I=0$. If two distinct weight-two errors have the same syndrome, their product is undetected and has weight at most four. It must have weight exactly four, so their supports are disjoint. The product can only be pure X or pure Z. Thus collisions occur only within the XX errors or within the ZZ errors.

For XX, each syndrome is a sum of two distinct Z columns. There are exactly 31 such values. They are nonzero elements of the five-dimensional translation space, and every such element $v$ occurs because $|S|=20>32/2$ implies $S\cap(S+v)\ne\varnothing$. The same count holds for ZZ. Each of the other doubles has a unique syndrome.

No double shares a syndrome with the identity or a single error, since that would produce an undetected error of weight at most three. Every syndrome reached by doubles therefore has minimum weight two. A minimum-weight recovery corrects one double per such syndrome, regardless of tie breaking. Two different doubles cannot be equivalent modulo a stabilizer of weight at most four. The total is

$$
9\binom{20}{2}-2\binom{20}{2}+2\cdot31
=1710-380+62=\boxed{1392}.
$$
