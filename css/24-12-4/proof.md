# Bounds for the binary CSS code [[24,12,4]]

[Study](README.md) · [中文证明](proof.zh-CN.md) · [Selected matrices](data/selected.json) · [Checker](scripts/check.py)

Consider binary CSS codes with $n\le 24$, $k\ge 12$ and $d\ge 4$. We allow degeneracy and redundant checks. Let $w$ be the maximum supplied check weight, and let $W$ be the sum of the supplied check weights. We count physical Pauli operators up to phase. In $L_j$ we count every weight-$j$ representative of a nontrivial logical operator separately.

| Quantity | Bound or forced value |
|---|---|
| Parameters and check ranks | $n=24$, $k=12$, $d=4$, both ranks six |
| Maximum and total check weights | $w\ge 10$, $W\ge 120$ |
| Weight-four logical Paulis | $L_4\ge 732$ |
| Double errors corrected with perfect syndrome readout | At most **1,994 of 2,484** |

The [selected matrices](data/selected.json) attain all these bounds. The proof places no restrictions on coordinates and makes no claim of geometric optimality.

## 1. Excluding short stabilizers without assuming purity

Select independent supplied rows spanning the X and Z check spaces $C_X,C_Z$. Write $H_X,H_Z$ for the resulting matrices, $r,s$ for their ranks and $x_i,z_i$ for their columns. The CSS conditions give $C_X\perp C_Z$ and $n=k+r+s$.

If $H_Xu=0$ and $u$ has weight at most three, then $u\in C_Z$. Otherwise it supports a Z logical operator below the required distance. Choose $n-s=k+r$ positions whose coordinate vectors $e_i$ project to a basis of $\mathbb F_2^n/C_Z$. Their X columns are distinct, exclude zero and contain no three distinct members summing to zero. Any violation would give a dependence among the chosen images. Call a set with these properties **sum-free**.

Translation of a nonempty sum-free set by any member gives a disjoint set. Its size in dimension $b$ is thus at most $2^{b-1}$. Applying this argument on both sides gives

$$
k+r\le 2^{r-1},\qquad k+s\le 2^{s-1}.
$$

Both ranks are at least six. Their sum is at most twelve, forcing $r=s=6$, $n=24$ and $k=12$.

Suppose a minimum-weight nonzero word of $C_X$ has support $J$ of size $h\le 4$. Orthogonality gives $\sum_{i\in J}z_i=0$. No proper nonempty subset can sum to zero, since its size is at most three and the distance condition would give a shorter word of $C_X$. Thus the Z columns on $J$ have rank $h-1$. The subspace of $C_Z$ supported **outside** $J$ has dimension $6-(h-1)$, by taking the kernel of restriction to $J$.

The coordinate vectors outside $J$ therefore span a space of dimension

$$
(24-h)-\bigl(6-(h-1)\bigr)=17
$$

in the quotient by $C_Z$. Choose 17 of them independent there. Their X columns are sum-free, yet all lie in the five-dimensional kernel of the nonzero linear functional defining the chosen X word. This contradicts the bound of 16. Symmetry excludes such Z words too. Consequently **all 24 columns on each side are distinct and sum-free**, and no stabilizer of weight one through four exists.

## 2. The eight omitted points

Let $A$ be either column set in $\mathbb F_2^6$. We show that some linear functional is one on all of $A$. Define

$$
F(u)=\sum_{x\in A}(-1)^{u\cdot x}.
$$

Summing characters over $u$ gives 64 for a zero argument and zero otherwise. Thus $\sum_u F(u)^2=64\cdot24$ by counting equal pairs, and $\sum_u F(u)^3=0$ because no ordered triple sums to zero.

If no functional is one everywhere on $A$, then for each $u\ne 0$ there is an $a\in A$ with $u\cdot a=0$. Translation by $a$ preserves the 32-point half-space $u\cdot x=1$ and takes its points of $A$ outside $A$. At most 16 members lie in this half-space, giving $F(u)\ge -8$. As $F(0)=24$, we obtain the contradiction

$$
0=\sum_u F(u)^3\ \ge\ 24^3-8(64\cdot24-24^2)=6144.
$$

Both row spaces therefore contain the all-ones word, and orthogonality makes every row word even. Identify the 32-point affine hyperplane containing a side with $\mathbb F_2^5$. Write $S$ for its 24 retained points and $B$ for the eight omitted points. The row words are exactly the restrictions of affine functions on this five-dimensional space. They are distinct because the matrix has rank six. An affine change of coordinates preserves every even-length zero-sum relation.

Each coordinate sums to zero over $S$ by evenness, and over the full space by balance. Therefore the eight points of $B$ sum to zero. Write $b$ for their affine dimension, necessarily 3, 4 or 5. The matrix with columns $(1,p)$ for $p\in B$ has rank $b+1$. Its kernel has dimension $7-b$ and contains the all-ones word. Every dependency has even size, and size two is impossible by distinctness. Size six is also impossible because its complement would have size two. The number of zero-sum four-element subsets of $B$ is therefore

$$
Q(B)=2^{7-b}-2.
$$

There is at least one such subset. It and its complement are affine planes, since four distinct points summing to zero have the form $p,p+u,p+v,p+u+v$. Write

$$
B=(p+U)\ \cup\ (q+V),\qquad \dim U=\dim V=2.
$$

Disjointness gives $p+q\notin U+V$, so $b=1+\dim(U+V)=5-\dim(U\cap V)$.

## 3. Check weights and total incidences

For a nonconstant affine function $f$, its weight on $S$ is $16-\mathrm{wt}_B(f)$. On each omitted plane it takes the value one at 0, 2 or 4 points. Hence possible nonconstant row weights are 8, 10, 12, 14 and 16. A weight-eight word must be one everywhere on $B$, hence everywhere on its affine span. Exactly $2^{5-b}-1$ nonconstant functions do this, after excluding the constant one.

| $b$ | Reason each six-row basis weighs at least 60 |
|---|---|
| 3 | $B$ is an affine three-space. Nonconstant rows have weights 8, 12 or 16, and only three have weight eight. The sum is at least $3\cdot8+3\cdot12$. |
| 4 | There is only one weight-eight word. Every basis needs a word of weight at least 12, as shown below. The sum is at least $8+4\cdot10+12$. |
| 5 | Every nonzero row has weight at least ten. |

For $b=4$, take the nonzero vector $v$ in the common one-dimensional direction $U\cap V$. Every weight-eight word is constant on **both** omitted planes. A weight-ten word has six ones on $B$, split as four and two, so is constant on **one** plane. In both cases the linear part of $f$ vanishes on $v$. This is one nontrivial linear constraint on the six-dimensional space of affine functions. All words of weight at most ten together span at most five dimensions. A sixth independent row must weigh at least twelve.

Each generating set contains a basis. Hence **$W\ge 120$** and **$w\ge 10$**. If $w=10$, both sides must have $b=5$. In this case every supplied nonzero check weighs exactly ten and $W=120$ holds precisely with six nonzero rows per side.

For $b=5$, one can choose affine coordinates $(a,c,t)$ with $a,c\in\mathbb F_2^2$, $t\in\mathbb F_2$, so the omitted planes are $(a,0,0)$ and $(0,c,1)$. The two directions and the displacement between planes form a direct sum. A weight-ten word is constant one on one plane and balanced on the other. There are two choices of the constant plane, three nonzero linear parts on the balanced plane and two constant terms there. These restrictions uniquely determine the affine function. Complementation gives the weight-fourteen count, and the full enumerator is

$$
1+12y^{10}+38y^{12}+12y^{14}+y^{24}.
$$

## 4. Logical operators of weights four and five

For $D\subseteq\mathbb F_2^5$, let $m_D(g)$ count unordered pairs of distinct members summing to $g\ne 0$. The 32 points partition into 16 pairs for each $g$. Removing eight points deletes $8-m_B(g)$ pairs, so $m_S(g)=8+m_B(g)$. Two different pairs with the same sum are disjoint. A zero-sum four-set splits into two such pairs in three ways. Thus

$$
\begin{aligned}
Q(S)&=\frac13\sum_{g\ne 0}\binom{8+m_B(g)}2\\
&=\frac{31\binom82+8\binom82}{3}+Q(B)\\
&=364+2^{7-b}-2.
\end{aligned}
$$

Here $\sum_g m_B(g)=\binom82$. The possibilities for $Q(S)$ are 378, 370 and 366 for $b=3,4,5$ respectively.

Let $\mathcal Q_X,\mathcal Q_Z$ be the corresponding families of four-position supports and $I=|\mathcal Q_X\cap\mathcal Q_Z|$. A commuting Pauli $X^u Z^v$ satisfies $H_Zu=H_Xv=0$. Every nonzero component has weight at least four. At total weight four, the two pure types contribute one family each. A mixed operator must be Y on a common support. No such operator is a stabilizer, since every nonzero row word has weight at least eight. This proves $d=4$ and

$$
L_4=|\mathcal Q_X|+|\mathcal Q_Z|+I\ \ge\ 732+I.
$$

Equality at **732** requires and suffices that both omitted sets have affine dimension five and $I=0$.

Both kernels contain only even words, since both row spaces contain the all-ones word. A weight-five logical must combine two four-sets meeting in exactly three positions. Let $T_X,T_Z$ consist of triples contained in a four-set of the respective family. A triple has at most one completion on each side because columns are distinct. Each common four-set contributes four common triples whose completions agree. Consequently

$$
L_5=|T_X\cap T_Z|-4I.
$$

If $L_4=732$, each triple family has size $4\cdot366$, so $L_5\ge 2\cdot4\cdot366-\binom{24}{3}=904$. This counting bound need not be sharp.

## 5. How many double errors can a decoder correct?

Write each syndrome as $(H_Xv,H_Zu)$. In each component a single column and a sum of two distinct columns are distinguishable by the affine hyperplane functional, which takes values one and zero respectively. Both are nonzero. This separates the following cases.

| Error type | Number of different syndromes |
|---|---|
| XX or ZZ | 31 each. Every nonzero pair difference occurs since $m_S(g)\ge 8$. |
| XZ, XY or YZ | $24\cdot23$ each. The component with a single column identifies one position and the other component then identifies the second. |
| YY | $D$ distinct paired differences $(x_i+x_j,z_i+z_j)$ with $i<j$ |

The YY map is injective precisely when $I=0$. Two different pairs that collide must be disjoint and their union lies in both four-set families. Conversely, each common four-set gives three colliding pair partitions. If $m_\sigma$ is the multiplicity of a YY syndrome, then $\sum_\sigma\binom{m_\sigma}{2}=3I$.

No double shares a syndrome with a single error or the identity. Two different doubles cannot differ by a stabilizer, whose minimum nonzero weight is at least eight. Thus any decoder choosing one correction per syndrome can correct at most one double in each occupied syndrome. Every minimum-weight recovery corrects exactly one there. The count out of $9\binom{24}{2}=2484$ is

$$
2\cdot31+3\cdot24\cdot23+D
=1718+D\le 1718+\binom{24}{2}=\boxed{1994}.
$$

The upper bound is attained exactly when $I=0$. This criterion alone does not require a particular check basis.

## 6. Attainment by the selected code

The [selected matrices](data/selected.json) give a finite witness. To verify it with the [checker](scripts/check.py), read each column label as six binary digits with bit zero in the first row. The two matrices have rank six, all twelve rows weigh ten and $H_XH_Z^\mathsf{T}=0$ over $\mathbb F_2$. On each side no one, two or three columns sum to zero. The 64 row combinations have the spectrum of Section 3. Enumerating the $\binom{24}{4}$ position sets gives 366 zero-sum supports per side and **no common support**. Thus $I=0$ is attainable. Sections 4 and 5 give $L_4=732$ and 1,994 correctable double errors.

Among the 528 sampled pairings with $I=0$, 491 had $L_5=1056$ and 37 had $L_5=1064$. The selected pairing attains **1,056**, the lowest value in this sample. The proof does not establish its global optimality at weight five.
