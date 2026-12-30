# Sharp bounds and a fixed logical weight distribution for [[32,20,4]]

[Study](README.md) · [中文证明](proof.zh-CN.md) · [Layout analysis](lattice.md) · [Checker](scripts/check.py)

Consider binary CSS codes with $n\le 32$, $k\ge 20$ and $d\ge 4$. We allow degeneracy and redundant checks. Let $w$ be the heaviest supplied check and $W$ the sum of their weights. Write $L_j$ for the number of weight-$j$ physical Paulis commuting with all checks and lying outside the stabilizer. Ignore global phase and count different physical representatives of the same logical action separately.

| Quantity | Bound or forced value |
|---|---|
| Parameters and check ranks | $n=32$, $k=20$, $d=4$, both ranks six |
| Maximum and total check weights | $w\ge 16$, $W\ge 192$ |
| Weight-four logical count | $L_4\ge 2480$ |
| Correctable double errors with perfect syndrome readout | At most **3,534 of 4,464** |
| At $L_4=2480$ | The entire distribution $(L_j)_{j=0}^{32}$ is fixed, including $L_5=4960$ and $L_6=183024$ |

The constructions in Section 6 attain all three weight bounds and the double-error bound simultaneously. The proof is independent of the physical layout.

## 1. Both check ranks are six

Choose bases $H_X,H_Z$ for the two check row spaces $C_X,C_Z$, of ranks $r,s$. All vector sums and inner products on binary labels are over $\mathbb F_2$. We have $C_X\perp C_Z$ and $n=k+r+s$. If $H_Xv=0$ and $\mathrm{wt}(v)\le 3$, then $v\in C_Z$, since otherwise $Z^v$ would contradict the distance assumption. This implication accommodates short stabilizers.

Choose $n-s=k+r$ coordinate unit vectors whose images form a basis modulo $C_Z$. The corresponding X columns are nonzero and distinct, with no three distinct columns summing to zero. A violation would produce a nonempty sum of at most three of the chosen vectors in $C_Z$. Call a set of columns satisfying these conditions sum-free.

Translating a nonempty sum-free set by one of its members gives a disjoint set of equal size. Applying this fact on both sides gives

$$
k+r\le 2^{r-1},\qquad k+s\le 2^{s-1}.
$$

Both ranks must be at least six and their sum is at most twelve. Thus $r=s=6$, $n=32$ and $k=20$.

Suppose a shortest nonzero word in $C_X$ has support $J$ of size $h\le 4$. The Z columns on $J$ sum to zero. No nonempty proper subset can sum to zero, since it would have size at most three and yield a shorter nonzero word of $C_X$. These columns have rank $h-1$. Restriction of $C_Z$ to $J$ therefore has kernel of dimension $6-(h-1)$. The coordinate unit vectors outside $J$ span, modulo $C_Z$, a space of dimension

$$
32-h-\bigl(6-(h-1)\bigr)=25.
$$

Select 25 independent images. The associated X columns are sum-free and all lie in the kernel of the nonzero functional defining the word on $J$. That kernel has dimension five and contains at most 16 members of a sum-free set, a contradiction. The same argument applies after exchanging the two sides. The distance assumption now makes each **full** set of 32 columns sum-free.

## 2. The two complete affine spaces

For either column set $A\subset\mathbb F_2^6$, define $F(u)=\sum_{a\in A}(-1)^{u\cdot a}$. Summing over all characters gives

$$
\sum_u F(u)^3=64\,\#\{(a,b,c)\in A^3:a+b+c=0\}=0.
$$

There are no such triples, even with repeated indices. Suppose no functional is identically one on $A$. For each $u\ne 0$, choose $a\in A$ with $u\cdot a=0$. Translation by $a$ preserves the 32-point hyperplane $u\cdot x=1$ and takes its members in $A$ outside $A$. Thus at most 16 members of $A$ lie in that hyperplane and $F(u)\ge 0$. Since $F(0)=32$, this contradicts the cubic sum.

Consequently $A$ fills an affine hyperplane. After independent changes of row basis the columns are

$$
h^X_i=(1,x_i),\qquad h^Z_i=(1,z_i),
$$

where each of $(x_i)$ and $(z_i)$ lists all 32 points of $\mathbb F_2^5$ once. Each row space consists of the evaluations of all affine functions on these points. Apart from zero and the all-ones word, all 62 words have weight 16.

Every nonidentity stabilizer therefore has weight at least 16. Twelve independent generators are necessary, giving $w\ge 16$ and $W\ge 192$. A basis of six weight-16 words exists on each side. For example, use the five coordinate functions and the complement of the first.

## 3. Four-sets and double errors

Let $\mathcal Q_X$ and $\mathcal Q_Z$ be the families of four-element position sets with label sum zero on the indicated side. Write $I=|\mathcal Q_X\cap\mathcal Q_Z|$. Each of the 31 nonzero differences occurs on 16 disjoint unordered pairs on either side. Two pairs of equal difference give a zero-sum four-set, and each four-set has three such partitions. Thus

$$
|\mathcal Q_X|=|\mathcal Q_Z|=\frac{31\binom{16}{2}}3=1240.
$$

A commuting Pauli $X^u Z^v$ must satisfy $H_Zu=H_Xv=0$. Each nonzero component has even weight at least four. Its physical support is the union of the component supports. At weight four the possibilities are pure X, pure Z and four Y operators on a shared four-set. All lie outside the stabilizer by Section 2. This proves $d=4$ and

$$
L_4=2480+I.
$$

For double errors the two syndrome components are $H_Xv,H_Zu$. A single column has constant coordinate one, a sum of two different columns has constant coordinate zero and is nonzero, and an empty component is zero. These three cases distinguish the six unordered double-error types. The XZ case has two single columns at different positions, distinguishing it from a single Y.

| Type | Number of distinct syndromes |
|---|---:|
| XX and ZZ | 31 each |
| XZ, XY and YZ | $32\cdot31$ each |
| YY | At most $\binom{32}{2}=496$ |

For XY and YZ the single-column component fixes the Y position, from which the other component fixes the second position. Two different YY pairs have equal syndrome exactly when their union is a shared four-set. Indeed pairs sharing one position cannot collide because columns are distinct.

Two distinct double errors of the same syndrome differ by a commuting Pauli of weight at most four, hence by a nontrivial logical. A syndrome-based Pauli recovery can correct at most one of them. No double error shares a syndrome with a lighter error, so minimum-weight recovery reaches one success per occupied double-error syndrome. The maximum possible count is

$$
B_2\le 2\cdot31+3\cdot32\cdot31+496=3534
\quad\text{out of}\quad 9\binom{32}{2}=4464.
$$

Equality holds exactly when $I=0$, the same condition as $L_4=2480$.

## 4. The joint character sums at equality

Assume $I=0$ for the rest of the counting argument. Define the full character sum

$$
C(a,b)=\sum_{i=0}^{31}(-1)^{a\cdot x_i+b\cdot z_i},\qquad a,b\in\mathbb F_2^5.
$$

At the origin $C=32$ and elsewhere on either axis $C=0$. For $a,b\ne 0$, the two linear functions have weight 16. Their supports meet in an even number $m$ of positions by CSS orthogonality. Hence $C=4m-32$ is divisible by eight.

By character orthogonality the full second moment is $1024\cdot32$. In a quadruple of positions summing to zero on both sides, all indices must occur with even multiplicity. Four distinct indices would give a shared four-set, and exactly two indices of odd multiplicity are impossible by distinctness. There are $32+6\binom{32}{2}=3008$ ordered quadruples of the allowed forms. Removing the origin gives

$$
\sum_{a,b\ne0} C^2=1024\cdot32-32^2=31744,
\qquad
\sum_{a,b\ne0} C^4=1024\cdot3008-32^4=2031616.
$$

The latter equals 64 times the former. Each summand $C^2(C^2-64)$ is nonnegative by divisibility, so **every mixed character sum is $0$ or $\pm8$**. Of the $31^2$ mixed entries, 496 have magnitude eight and 465 vanish.

## 5. All physical logical weights

Let $A(t)$ count stabilizers by weight, including the identity. Choose affine row words with linear parts $a,b$ and constant terms $\epsilon,\delta$. With both linear parts nonzero, the weight of their union is

$$
24-(-1)^{\epsilon+\delta}C(a,b)/4.
$$

Each nonzero mixed sum gives two words of weight 22 and two of weight 26. Each vanishing mixed sum gives four of weight 24. With exactly one nonzero linear part, there are 124 choices of weight 16 and 124 of weight 32. The two constant functions alone give one identity and three words of weight 32. Therefore

$$
A(t)=1+124t^{16}+992t^{22}+1860t^{24}+992t^{26}+127t^{32}.
$$

For any physical Pauli, average its commutation sign over the $4096$ stabilizers. This average is one if it commutes with all checks and zero otherwise, since multiplication by an anticommuting stabilizer pairs opposite signs. For a fixed stabilizer, summing the signed contributions of the four local Paulis at one site gives $1+3t$ on an identity site and $1-t$ elsewhere. Multiplication over sites and removal of the stabilizers gives the full logical enumerator

$$
\boxed{\sum_{j=0}^{32} L_j t^j
=\frac{(1+3t)^{32}}{4096} A\left(\frac{1-t}{1+3t}\right)-A(t).}
$$

In particular,

$$
L_4=2480,\qquad L_5=4960,\qquad L_6=183024.
$$

The weight-five coefficient has a direct interpretation. Each triple has a unique fourth position completing a zero-sum four-set on each side. The completions differ because $I=0$. These two four-sets give a unique commuting Pauli with support of size five. Conversely the two components of any weight-five logical have weight four and share a triple. Thus $L_5=\binom{32}{3}$.

The fixed distribution concerns the number of physical logical operators. Failure probabilities for a specified recovery rule require a separate count.

## 6. Two attaining constructions

Represent $\mathbb F_{32}$ in the polynomial basis modulo $T^5+T^2+1$, with the constant coefficient in bit zero. The polynomial has no binary root and has remainder one modulo the only irreducible binary quadratic $T^2+T+1$. Every reducible polynomial of degree five has a factor of degree at most two, so this defines a field.

For each element $x$ take the X label $x$ and the Z label $x^e$ with $e=3$ or $5$. Adjoin a constant high bit. In decimal the two six-bit columns are $32+\mathrm{label}(x)$ and $32+\mathrm{label}(x^e)$. Both exponents are coprime to 31, so each side visits every point once.

Write $e=1+2^j$ with $j=1$ or $2$. Squaring is binary linear. Each coordinate of $x^{2^j}x$ is a binary polynomial of degree at most two in the five input bits. Its product with any affine X coordinate has degree at most three. Every monomial of that degree has even sum over the 32 inputs, giving $H_XH_Z^{\mathsf T}=0$.

If a common four-set existed, write its inputs as $x,x+h,y,y+h$ for $h\ne0$ and four distinct elements. Equality of the two output pair sums would imply

$$
h^{2^j}(x+y)+h(x+y)^{2^j}=0.
$$

Thus $u=(x+y)/h$ satisfies $u^{2^j}=u$. Since $\gcd(2^j-1,31)=1$, its only possibilities are zero and one, both contradicting distinctness. Hence $I=0$ for either exponent.

Independent invertible row changes preserve commutation, all column dependencies and the stabilizer group. Any basis consisting of six weight-16 words on each side also attains $w=16$ and $W=192$. The two exponents provide constructions without requiring any claim of inequivalence.
