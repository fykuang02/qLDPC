# Bounds for the binary CSS code [[26,14,4]]

[Study](README.md) · [中文证明](proof.zh-CN.md) · [Selected matrices](data/selected.json) · [Checker](scripts/check.py)

Consider binary CSS codes with $n\le 26$, $k\ge 14$ and $d\ge 4$, allowing degeneracy and redundant checks. Write $w$ for the maximum supplied check weight and $W$ for their sum. Let $L_j$ count physical Pauli operators of weight $j$ that commute with all checks and lie outside the stabilizer. Ignore global phase and count different representatives of the same logical operator separately.

| Quantity | Bound or forced value |
|---|---|
| Parameters and check ranks | $n=26$, $k=14$, $d=4$, both ranks six |
| Maximum and total check weights | $w\ge 12$, $W\ge 140$ |
| Weight-four logical Paulis | $L_4\ge 1030$ |
| Double errors corrected with perfect syndrome readout | At most **2,337 of 2,925** |
| Weight-five logical Paulis conditional on $L_4=1030$ | $L_5$ must be **1,640 or 1,648** |

The last restriction follows from moments of a joint character sum. The [selected code](data/selected.json) attains $L_4=1030$ and then the smallest possible $L_5=1640$. None of the bounds assumes a layout or establishes geometric optimality.

## 1. Ranks and short stabilizers

Choose independent rows from the supplied X and Z checks spanning their respective row spaces $C_X,C_Z$. Write $H_X,H_Z$ for the resulting matrices, $r,s$ for their ranks and $x_i,z_i$ for their columns. Then $C_X\perp C_Z$ and $n=k+r+s$.

If $H_Xu=0$ and $u$ has weight at most three, then $u\in C_Z$. Otherwise it would support a Z logical operator below the required distance. Choose $n-s=k+r$ positions whose coordinate vectors $e_i$ project to a basis of $\mathbb F_2^n/C_Z$. The corresponding X columns are distinct, exclude zero and contain no three distinct members summing to zero. Any violation gives a dependence among the chosen images. Call such a set of columns **sum-free**.

A nonempty sum-free set and its translate by any member are disjoint. In dimension $m$ this bounds its size by $2^{m-1}$. Applying this on each side gives

$$
k+r\le 2^{r-1},\qquad k+s\le 2^{s-1}.
$$

Both ranks are at least six. Their sum is at most twelve, so $r=s=6$, $n=26$ and $k=14$.

Suppose a minimum-weight nonzero word of $C_X$ has support $J$ of size $h\le 4$. Orthogonality gives $\sum_{i\in J}z_i=0$. No proper nonempty subset can sum to zero, since its size is at most three and the distance condition would give a shorter nonzero X word. Thus the Z columns on $J$ have rank $h-1$. The subspace of $C_Z$ supported outside $J$ has dimension $6-(h-1)$, by taking the kernel of restriction to $J$.

In the quotient by $C_Z$, the coordinate vectors outside $J$ therefore span a space of dimension

$$
(26-h)-\bigl(6-(h-1)\bigr)=19.
$$

Choose 19 of them independent there. Their X columns are sum-free, yet all lie in the five-dimensional kernel of the linear functional defining the chosen X word. This contradicts the bound of 16. Interchanging the two sides also excludes such Z words. In particular, no stabilizer of weight one through four exists. The distance condition now makes **all 26 columns on each side distinct and sum-free**.

## 2. The omitted six points are unique up to affine equivalence

Let $A$ be either column set in $\mathbb F_2^6$ and define $F(u)=\sum_{a\in A}(-1)^{u\cdot a}$. Character orthogonality gives $\sum_u F(u)^2=64\cdot26$ by counting equal pairs and $\sum_u F(u)^3=0$ because no ordered triple has zero sum.

Suppose no linear functional is one everywhere on $A$. For every $u\ne 0$ some $a\in A$ has $u\cdot a=0$. Translation by $a$ preserves the 32-point set $u\cdot x=1$ and takes its members of $A$ outside $A$. At most 16 points of $A$ lie there, giving $F(u)\ge -6$. As $F(0)=26$, we have the contradiction

$$
0=\sum_u F(u)^3\ \ge\ 26^3-6(64\cdot26-26^2)>0.
$$

Thus both row spaces contain the all-ones word. By orthogonality every row word has even weight. Identify each side's affine hyperplane with $\mathbb F_2^5$. Let $S$ be the 26 retained points and $B$ the six omitted points. The row words are precisely the restrictions to $S$ of all 64 affine functions, since the matrix has rank six. Affine coordinate changes preserve every even-length zero-sum relation.

Every coordinate sums to zero on $S$ by evenness and on the full space by balance. Consequently the six points of $B$ sum to zero. No two are equal, and a zero-sum four-set would have a zero-sum pair as its complement. The only nonempty affine dependence on $B$ is therefore the full set. Its affine dimension is four. Any five points are affinely independent and the sixth is their sum. Up to affine coordinates,

$$
B=\{0,e_1,e_2,e_3,e_4,e_1+e_2+e_3+e_4\}\subset\mathbb F_2^5.
$$

This proves uniqueness of the **set** on either side. It leaves the pairing of X and Z columns and the choice of row bases free.

## 3. Weight spectrum and minimum total weight

Restriction of affine functions to $B$ has rank five. Its image consists of all even six-bit patterns, each with two preimages. A nonconstant function has weight $16-\mathrm{wt}_B(f)$ on $S$. The all-zero and all-one restrictions each have one constant and one nonconstant lift. There are 15 patterns of weight two and 15 of weight four. Thus each side has enumerator

$$
1+y^{10}+30y^{12}+30y^{14}+y^{16}+y^{26}.
$$

There is exactly one weight-ten word. It marks the ten retained points in the affine span of $B$. A six-row basis has weight at least $10+5\cdot12=70$, so **$w\ge 12$ and $W\ge 140$**. Equality in $W$ requires one weight-ten and five weight-twelve checks per side, apart from any zero rows.

Such a basis exists on either side. The all-ones pattern on $B$ together with all weight-four patterns spans the even six-bit space, since their sums give every weight-two pattern. Extend the all-ones pattern to a basis with four weight-four patterns. Lift the former to the weight-ten word and each of the latter to a weight-twelve word. Also take the other lift of one of those four patterns. The two lifts differ by the nonzero element of the restriction kernel, giving six independent rows. These basis changes preserve commutation and all zero-sum supports.

## 4. Four-sets and logical Paulis

For $D\subseteq\mathbb F_2^5$ let $m_D(g)$ count unordered pairs of distinct points of $D$ summing to $g\ne0$. For each $g$ the 32 points form 16 pairs. Removing $B$ deletes $6-m_B(g)$ of them, so $m_S(g)=10+m_B(g)$. No four points of $B$ sum to zero, hence its 15 pairs have distinct sums.

Two distinct pairs with equal sum are disjoint. Every zero-sum four-set has three partitions into pairs of equal sum. The number of such four-sets on either side is

$$
Q(S)=\frac13\sum_{g\ne0}\binom{m_S(g)}{2}
=\frac{15\binom{11}{2}+16\binom{10}{2}}3=515.
$$

Write $\mathcal Q_X,\mathcal Q_Z$ for the two families of four-position supports and $I=|\mathcal Q_X\cap\mathcal Q_Z|$. A commuting Pauli $X^u Z^v$ must satisfy $H_Zu=H_Xv=0$. Every nonzero component needs at least four positions. At total weight four the two pure types contribute one family each. A mixed operator must be Y on a common support. Every nonzero stabilizer weighs at least ten because its support is the union of its two row-word supports. Hence $d=4$ and

$$
L_4=1030+I.
$$

Both kernels contain only even words. A weight-five logical must have two four-position components meeting in exactly three positions. Write $T_X,T_Z$ for the triples contained in a member of the respective family. A triple has at most one completion per side by distinctness of the columns. Each common four-set contributes four triples whose completions agree. Thus

$$
L_5=|T_X\cap T_Z|-4I.
$$

Section 6 evaluates this intersection when $I=0$.

## 5. Double errors

Write the syndrome as $(H_Xv,H_Zu)$. In each component a single column and a sum of two distinct columns are nonzero and distinguished by the affine hyperplane functional. This separates the following cases.

| Error type | Number of different syndromes |
|---|---|
| XX, ZZ | 31 each. All nonzero pair differences occur since $m_S(g)\ge 10$. |
| XZ, XY, YZ | $26\cdot25$ each. The single-column component identifies one position and the other component then identifies the second. |
| YY | $D$ distinct paired differences $(x_i+x_j,z_i+z_j)$ for $i<j$ |

Two different YY pairs with equal syndrome are disjoint, and their union belongs to both four-set families. Conversely each common four-set yields three colliding pair partitions. The YY map is injective exactly when $I=0$.

No double shares a syndrome with a single error or the identity. Two distinct doubles cannot differ by a stabilizer. Thus a decoder choosing one correction per syndrome can correct at most one double in each occupied syndrome. Any minimum-weight recovery corrects exactly one there. Out of $9\binom{26}{2}=2925$ double errors, it corrects

$$
2\cdot31+3\cdot26\cdot25+D
=2012+D\le 2012+\binom{26}{2}=\boxed{2337}.
$$

The upper bound is attained exactly when $L_4=1030$.

## 6. The weight-five count when the four-set families are disjoint

Let $A_X,A_Z$ be the supports of the unique weight-ten words, and put $\ell=|A_X\cap A_Z|$. Orthogonality makes $\ell$ even. We will prove

$$
I=0\quad\Longrightarrow\quad
(\ell,L_5)\in\{(0,1640),(2,1648)\}.
$$

### 6.1. A choice of signs

For each of the 32 linear parts $u$ on the X affine space, choose the unique affine function with that linear part whose weight on the retained points is divisible by four. The complementary pair has weights summing to 26, so this selects the zero word, the unique weight-sixteen word and all 30 weight-twelve words. Write $\chi_u(i)$ for $(-1)$ raised to this function's value at position $i$. Use $\psi_v(i)$ on the Z side. Define

$$
h_{uv}=\frac12\sum_{i=1}^{26}\chi_u(i)\psi_v(i),\qquad
a_u=h_{u0},\qquad b_v=h_{0v}.
$$

On either side the marginal values are 13 for the zero linear part, $-3$ for the weight-sixteen word (index $s$ on X and $t$ on Z), and 1 for the remaining 30. Every $h_{uv}$ is 13 minus the weight of the binary sum of its two words. Their intersection size is even by CSS orthogonality. Their weights are multiples of four, so

$$
h_{uv}\equiv 1\pmod 4,\qquad h_{st}=2\ell-7.
$$

The last identity uses the fact that both special words are complements of the weight-ten words.

### 6.2. A nonnegative fourth-degree polynomial

For two positions $i,j$, the constants in $\chi_u(i)\chi_u(j)$ cancel. Summing over $u$ gives 32 if the two X points agree and zero otherwise. For four positions the same sum tests whether the four X points sum to zero. The analogous facts hold on Z. Consequently

$$
\begin{aligned}
\sum_{u,v} h_{uv}^2&=\frac{32^2}{4}\cdot26=6656,\\
\sum_{u,v} h_{uv}^4&=\frac{32^2}{16}\left(26+6\binom{26}{2}+24I\right)
=126464+1536I.
\end{aligned}
$$

The repeated-index terms in the fourth moment are four equal positions or two equal pairs. Distinct positions give the 24 orderings of each common four-set.

Write $\sum'$ for the 961 terms with $u\ne0$ and $v\ne0$. Removing the zero row and column yields

$$
\sum' h^2=6409,\qquad \sum' h^4=97681+1536I.
$$

For fixed $i$, orthogonality gives $\sum_u a_u\chi_u(i)=16$. Removing the zero term leaves 3. Replacing the one coefficient $a_s=-3$ by 1 adds $4\chi_s(i)$. As $\chi_s(i)=2\mathbf 1_{A_X}(i)-1$, this gives

$$
\sum_{u\ne0}\chi_u(i)=8\mathbf 1_{A_X}(i)-1.
$$

The corresponding Z expression gives $\sum' h=-67+32\ell$ by multiplying at each position, summing and dividing by two.

For integers $h\equiv1\pmod4$ the polynomial

$$
P(h)=(h+3)^2(h-1)(h-5)=h^4-22h^2-24h+45
$$

is nonnegative, since there is no allowed integer strictly between 1 and 5. Substitution gives

$$
\sum' P(h)=768(2-\ell+2I).
$$

When $I=0$, evenness and nonnegativity force $\ell=0$ or 2. For $\ell=0$ the single term $P(h_{st})=P(-7)=1536$ equals the whole sum. For $\ell=2$ the sum is zero. Every other mixed entry must therefore be in $\{-3,1,5\}$.

### 6.3. Counting the common triples

Let $M$ count ordered triples of positions, allowing repetitions, whose X sum and Z sum each belong to the respective retained set. Expanding the cube of $h_{uv}$ and multiplying by $a_u b_v$ tests these two membership conditions by character orthogonality. Each side has at most one completing point, so

$$
M=\frac1{32}\sum_{u,v}a_u b_v h_{uv}^3.
$$

Indeed the product contributes a factor $2^{-5}$ from five half-sums, and the two character sums supply $32^2$. For $I=0$ the distinct triples give six orderings per weight-five logical. The triples with a repetition always qualify. Thus

$$
M=26+3\cdot26\cdot25+6L_5=1976+6L_5.
$$

To evaluate the weighted cube, put $q=h_{st}=2\ell-7$. The mixed terms satisfy

$$
\begin{aligned}
\sum' a_u b_v&=27^2,\\
\sum' a_u b_v h_{uv}&=26\cdot3^2/2=117,\\
\sum' a_u b_v h_{uv}^2&=6409-8(208-9)+16q^2.
\end{aligned}
$$

The second equality uses the weighted sign sum 3 at each position. For the third, each full row and column has sum of squares $32\cdot26/4=208$ by orthogonality. Each special row or column loses $(-3)^2$ when the zero index is removed. Expand $a_u b_v=(1-4\mathbf1_{u=s})(1-4\mathbf1_{v=t})$ on the mixed terms.

The identity

$$
h^3=3h^2+13h-15+(h+3)(h-1)(h-5)
$$

has zero last term at every mixed entry except possibly $q$, whose coefficient $a_s b_t$ equals 9. The zero row and column together contribute $13^5+2\cdot13(3^4+30)=374179$ to the full weighted cubic sum. Substitution gives

| $\ell$ | $q$ | $\sum' a_u b_v h_{uv}^2$ | $\sum' a_u b_v h_{uv}^3$ | $M$ | $L_5$ |
|---|---|---|---|---|---|
| 0 | $-7$ | 5,601 | 3,933 | 11,816 | **1,640** |
| 2 | $-3$ | 4,961 | 5,469 | 11,864 | **1,648** |

This proves the conditional bound. Among codes with $L_4=1030$, $L_5=1640$ if and only if the two weight-ten row words have disjoint supports.

## 7. Construction and attainment

Use coordinates $(p,t)\in\mathbb F_2^4\times\mathbb F_2$ on each side, with the omitted six points in the layer $t=0$. In the construction, identify four-bit vectors with their decimal labels and take

$$
B=\{1,2,3,4,8,12\},\qquad A=\mathbb F_2^4\setminus B.
$$

These six distinct points sum to zero, as required in Section 2. The ten positions in layer zero are the support of the weight-ten word. For $\ell=0$ let $E=A_X$, $U=A_Z$ and $R$ be the remaining six positions. In the X coordinates the ten points of $U$ lie in layer one and sum to zero by orthogonality with the Z word on $U$. The whole layer sums to zero, so the six X points of $R$ also sum to zero. The same reasoning applies to the Z points of $R$. Each six-point set thus has only the full affine dependence.

The construction chooses these six points in layer one to have the **same** four-bit labels as the omitted six points in layer zero. This is a search restriction. The bound in Section 6 does not use it.

| Position block | X labels | Z labels |
|---|---|---|
| $E$ | $A\times\{0\}$ | $A\times\{1\}$ |
| $U$ | $A\times\{1\}$ | $A\times\{0\}$ |
| $R$ | $B\times\{1\}$ | $B\times\{1\}$ |

Within each block choose a bijection between the two label sets. Adjoin a constant coordinate to obtain six-bit columns. Require zero cross product $H_X H_Z^\mathsf T$ over $\mathbb F_2$ and distinct paired differences for all 325 unordered position pairs. The latter test is equivalent to $I=0$ by Section 5. Independent changes of row basis preserve both conditions and the supports of the unique weight-ten row words.

For the [selected matrices](data/selected.json), the [checker](scripts/check.py) can verify attainment directly. Read the six-bit labels with the low bit in the first row. Check both ranks, all 36 cross inner products and the enumerator from Section 3. The weight-ten words have disjoint supports. Each side has 515 zero-sum four-sets and none is common. The code thus has $d=4$, $w=12$, $W=140$, $L_4=1030$, $L_5=1640$ and 2,337 correctable double errors. An independent count of weight-five logicals is obtained by counting pairs of four-sets, one from each side, whose intersection has size three.
