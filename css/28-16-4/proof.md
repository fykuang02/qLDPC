# Sharp bounds for the binary CSS code [[28,16,4]]

[Study](README.md) · [中文证明](proof.zh-CN.md) · [Selected matrices](data/selected.json) · [Checker](scripts/check.py)

Consider binary CSS codes with $n\le 28$, $k\ge 16$ and $d\ge 4$. Allow degeneracy and redundant checks. Write $w$ for the maximum weight of the supplied checks and $W$ for the sum of their weights. Let $L_j$ count weight-$j$ physical Pauli operators that commute with all checks and lie outside the stabilizer. We ignore global phase and count different physical representatives of a logical operator separately.

| Quantity | Bound or forced value |
|---|---|
| Parameters and check ranks | $n=28$, $k=16$, $d=4$, both ranks six |
| Maximum and total check weights | $w\ge 14$, $W\ge 152$ |
| Weight-four logical Paulis | $L_4\ge 1423$ |
| Weight-five logical Paulis when $L_4=1423$ | $L_5=2400$ |
| Correctable doubles when $L_4=1423$, with perfect readout | At most **2,684 of 3,402** by [exhaustive enumeration](lifting.md) |

The main constraint is that **at least nine four-position supports must sum to zero on both sides**. We prove it by computing the second and fourth moments of a joint character sum. The [selected design](data/selected.json) meets all the bounds. No geometric optimality is assumed or proved.

## 1. Ranks and short stabilizers

Choose independent check rows spanning the X and Z row spaces $C_X,C_Z$. Call the resulting matrices $H_X,H_Z$ and their ranks $r,s$. Then $C_X\perp C_Z$ and $n=k+r+s$.

If $H_Xv=0$ and $\mathrm{wt}(v)\le 3$, then $v\in C_Z$, since otherwise it gives a Z logical operator of weight below four. Choose $n-s=k+r$ coordinate vectors $e_i$ whose images form a basis of $\mathbb F_2^n/C_Z$. The corresponding X columns are nonzero, are distinct and contain no three distinct members summing to zero. Each violation would give a dependence among at most three chosen images. Call a set with these properties **sum-free**.

Translating a nonempty sum-free set by any of its members gives a disjoint set of the same size. Thus a sum-free set in dimension $m$ has at most $2^{m-1}$ members. Applying this to both sides gives

$$
k+r\le 2^{r-1},\qquad k+s\le 2^{s-1}.
$$

Since $k\ge 16$, both ranks are at least six. Their sum is at most twelve. It follows that $r=s=6$, $n=28$ and $k=16$.

Suppose a shortest nonzero word in $C_X$ has support $J$ of size $h\le 4$. The Z columns on $J$ sum to zero by orthogonality. No nonempty proper subset sums to zero, since such a subset has size at most three and would give a shorter X word by the distance condition. The Z columns on $J$ therefore have rank $h-1$. The kernel of restriction to $J$ in $C_Z$ has dimension $6-(h-1)$. Hence the images of the coordinate vectors outside $J$ in $\mathbb F_2^{28}/C_Z$ span a space of dimension

$$
(28-h)-\bigl(6-(h-1)\bigr)=21.
$$

Choose 21 independent images there. The corresponding X columns are sum-free and lie in the kernel of the nonzero linear functional defining the chosen X word. This kernel has dimension five, giving a contradiction to the bound of 16. Exchanging X and Z rules out short Z words too. The distance condition now implies that **all 28 columns on either side are distinct and sum-free**.

## 2. Each column set is an affine five-space with a plane removed

For either column set $A\subset\mathbb F_2^6$, define $F(u)=\sum_{a\in A}(-1)^{u\cdot a}$. Character orthogonality gives

$$
\sum_u F(u)^2=64\cdot28,\qquad \sum_u F(u)^3=0.
$$

The first sum counts equal pairs with a factor of 64. The second vanishes because no ordered triple sums to zero.

Suppose no linear functional equals one throughout $A$. For each $u\ne 0$ there is then some $a\in A$ with $u\cdot a=0$. Translation by $a$ preserves the 32-point set $u\cdot x=1$ and moves its members of $A$ outside $A$. At most 16 points of $A$ lie there, so $F(u)\ge -4$. Since $F(0)=28$, this implies

$$
0=\sum_u F(u)^3\ \ge\ 28^3-4(64\cdot28-28^2)>0,
$$

a contradiction. Both row spaces thus contain the all-ones word. Orthogonality makes every row word even.

Use coordinates on each affine hyperplane to write the columns as $(1,x_i)$ on X and $(1,z_i)$ on Z, with $x_i,z_i\in\mathbb F_2^5$. On either side, the 28 retained points sum to zero since every coordinate word is even. The full 32-point space also sums to zero, so the four omitted points sum to zero. After translating one omitted point to the origin, the other three have the form $p,q,p+q$ with $p,q$ independent. Thus the omitted set is a two-dimensional plane.

Choose these translated coordinates on each side. Write $P_X,P_Z$ for the omitted linear planes and $p_i,q_i$ for the images of $x_i,z_i$ in the respective quotients by those planes. Each quotient has dimension three and each nonzero label occurs four times. In adapted coordinates, $x_i=(p_i,a_i)$ and $z_i=(q_i,b_i)$ with two-bit labels $a_i,b_i$ within the respective fibers. Changing affine coordinates amounts to changing the six-row basis and preserves all even-length zero-sum supports.

## 3. Check weights

On either side the 64 row words are evaluations of the 64 affine functions on the retained points, since the row rank is six. Every nonconstant affine function has weight 16 on the full five-space.

Seven nonzero linear parts vanish on the omitted plane $P$. Their linear functions retain weight 16, and their complements lose four ones, giving weight 12. The other 24 nonzero linear parts restrict to balanced functions on $P$, so both choices of constant give weight 14. Including the two constant words, the row weight enumerator is

$$
1+7y^{12}+48y^{14}+7y^{16}+y^{28}.
$$

The seven weight-12 functions are $1+\ell$ for nonzero linear forms $\ell$ on the three-dimensional quotient. They span exactly four dimensions. For distinct nonzero $\ell,m$, summing the three functions associated with $\ell,m,\ell+m$ gives the constant one, and the three independent quotient coordinates then lie in the span. Two linear forms whose restrictions to $P$ are independent extend any basis of this span to a six-row basis. Both new rows have weight 14.

Consequently a basis needs at least two rows of weight at least 14 per side, and four rows of weight 12 plus two of weight 14 suffice. Redundant rows cannot lower either bound. Thus

$$
w\ge 14,\qquad W\ge 2(4\cdot12+2\cdot14)=152.
$$

## 4. Four-position supports

For any nonzero difference $g$ in a five-space, the 32 points form 16 disjoint pairs summing to $g$. If $g\in P$, the omitted plane removes two whole pairs. Otherwise it removes one member of each of four pairs. The number of retained pairs is therefore 14 for three differences and 12 for the other 28.

Two distinct pairs with equal sum are disjoint. Every zero-sum four-set has three partitions into equal-sum pairs. Hence on either side the number of zero-sum four-sets is

$$
\frac{3\binom{14}{2}+28\binom{12}{2}}{3}=707.
$$

Write $\mathcal Q_X,\mathcal Q_Z$ for these families of position sets and $I=|\mathcal Q_X\cap\mathcal Q_Z|$. A commuting Pauli $X^uZ^v$ satisfies $H_Zu=H_Xv=0$. Each nonzero component has even weight at least four by Sections 1 and 2. Its full support is the union of the two component supports. A nonidentity stabilizer therefore has weight at least 12 by Section 3. At total weight four, pure X and pure Z give 707 operators each. A mixed operator must be Y on a common four-set. Thus $d=4$ and

$$
L_4=1414+I.
$$

## 5. Why at least nine four-sets coincide

For nonzero quotient labels $p,q$ put

$$
M_{pq}=\#\{i:(p_i,q_i)=(p,q)\},\qquad t=\sum_{p,q}\binom{M_{pq}}{2}.
$$

Here $t$ counts pairs of positions that agree in both quotient labels. We prove $I\ge 9+t$.

### 5.1. Character sums and their moments

For linear forms $u,v$ on the two five-spaces, define $H_{uv}$ as half the joint character sum

$$
H_{uv}=\frac12\sum_{i=1}^{28}(-1)^{u\cdot x_i+v\cdot z_i}.
$$

On each side split the nonzero forms into $S$, the seven that vanish on the omitted plane, and $T$, the other 24. The associated linear words have weights 16 and 14 respectively. Thus $H_{00}=14$ and the remaining entries of the zero row and column equal $-2$ on $S$ and zero on $T$.

Call the entries with $u,v\ne0$ the interior. The **same-type** blocks are $S\times S$ and $T\times T$, and the **cross-type** blocks are $S\times T$ and $T\times S$. Each $H_{uv}$ equals 14 minus the weight of the sum of its two words. Their supports overlap in an even number of positions by CSS orthogonality. It follows that $H\equiv 2\pmod 4$ in the same-type blocks and $H\equiv 0\pmod 4$ in the cross-type blocks.

For a vector $x$ in dimension $m$, summing $(-1)^{u\cdot x}$ over all forms $u$ gives $2^m$ when $x=0$ and zero otherwise. Expanding the moments of $H$ therefore counts tuples summing to zero on both sides. The full second moment counts equal pairs and the fourth counts two equal pairs, four equal indices, or 24 orderings of a common four-set. Thus

$$
\begin{aligned}
\sum_{u,v}H_{uv}^2&=\frac{32^2}{4}\,28,\\
\sum_{u,v}H_{uv}^4&=\frac{32^2}{16}\left(28+6\binom{28}{2}+24I\right).
\end{aligned}
$$

Removing the origin and the 14 nonzero margin entries gives the interior sums

$$
\sum_{\rm int}H^2=6916,\qquad \sum_{\rm int}H^4=108304+1536I.
$$

### 5.2. Splitting the second moment

Summing over the eight quotient characters on each side tests equality of the paired quotient labels. Since $\sum M_{pq}^2=28+2t$, removing the same margins gives

$$
\sum_{S\times S}H^2=\frac{8^2}{4}(28+2t)-14^2-14\cdot 2^2=196+32t.
$$

Each full row and column has squared sum $32\cdot28/4=224$ by distinctness of the labels on the other side. Each $S$ row loses four from that sum on removing its zero column. Hence

$$
\sum_{S\times T}H^2=\sum_{T\times S}H^2
=7\cdot220-196-32t=1344-32t.
$$

The two cross-type blocks contribute $2688-64t$ in total. The two same-type blocks contribute $4228+64t$ across $7^2+24^2=625$ entries.

### 5.3. A nonnegative polynomial on each block

For $H\equiv 2\pmod4$, the value $(H^2-4)(H^2-36)$ is nonnegative. For $H\equiv0\pmod4$, $H^2(H^2-16)$ is nonnegative. Expanding their sums with the moments above yields

$$
\begin{aligned}
&\sum_{\rm same}(H^2-4)(H^2-36)+\sum_{\rm cross}H^2(H^2-16)\\
&\quad=108304+1536I-40(4228+64t)+144\cdot625-16(2688-64t)\\
&\quad=1536(I-9-t).
\end{aligned}
$$

This proves $I\ge 9+t\ge9$, so **$L_4\ge1423$**. When $I=9$, we have $t=0$ and every summand vanishes. Thus $|H|$ belongs to $\{2,6\}$ on the same-type blocks and $\{0,4\}$ on the cross-type blocks. In particular all 49 entries in $S\times S$ have magnitude two, since each has magnitude at least two and their squared sum is 196.

## 6. Weight five at the weight-four minimum

A triple of distinct positions extends to a zero-sum four-set on one side exactly when its three labels sum to a retained point. That point is unique and differs from the three given points. Failure is equivalent to the three quotient labels summing to zero. Such labels are distinct. There are $7\cdot6/6=7$ unordered zero-sum triples of nonzero quotient labels, so each side has $7\cdot4^3=448$ failing triples of positions.

Let $J$ count triples failing on both sides. Set $S_0=S\cup\{0\}$ on each side. Orthogonality on the two quotients gives

$$
J=\frac{1}{48}\sum_{u,v\in S_0} H_{uv}^3.
$$

Indeed the factor on each qualifying ordered triple is $8^2/2^3=8$, and there are six orders. A repeated position cannot contribute since the remaining quotient label would be zero.

At $I=9$ we have $H^3=4H$ on $S\times S$. The sum over the seven nontrivial quotient characters at any nonzero label equals $-1$, giving $\sum_{S\times S}H=28/2=14$. Therefore

$$
J=\frac{14^3+14(-2)^3+4\cdot14}{48}=56.
$$

Both kernels are even. A weight-five logical must have two components of weight four intersecting at three positions. Every triple extendible on both sides gives one such Pauli unless its two completions coincide. Each common four-set accounts for exactly four of these exceptions. Hence

$$
L_4=1423\quad\Longrightarrow\quad
L_5=\binom{28}{3}-2\cdot448+56-4\cdot9=2400.
$$

This determines $L_5$ under the stated condition.

## 7. Attainment and double-error recovery

The [checker](scripts/check.py) reads the [selected columns](data/selected.json) with row zero in the least significant bit. The matrices have rank six on each side, satisfy $H_XH_Z^{\mathsf T}=0$, and have four checks of weight 12 and two of weight 14 per side. Direct enumeration gives 707 zero-sum four-sets per side and nine shared sets. This attains $w=14$, $W=152$ and $L_4=1423$. Counting pairs of four-sets meeting in three positions independently gives $L_5=2400$.

In the syndrome $(H_Xv,H_Zu)$, the sum of two distinct columns is nonzero. Its constant coordinate from Section 2 is zero, whereas that of a single column is one. These facts distinguish the six unordered double-error types. A double error of type XZ gives a single column in each component at different positions, while a single Y gives two columns at the same position. All double-error syndromes thus differ from those of single errors and the identity.

| Error type | Distinct syndromes in the selected design |
|---|---|
| XX, ZZ | 31 each, since every nonzero five-bit difference occurs |
| XZ, XY, YZ | $28\cdot27$ each, since one single-column component fixes a position and the other component determines the second |
| YY | 354 distinct paired differences $(x_i+x_j,z_i+z_j)$ with $i<j$ |

Among the 378 YY pairs there are 333 syndromes of multiplicity one, 18 of multiplicity two and three of multiplicity three. Their $18+3\binom{3}{2}=27$ collisions agree with $3I$, since each common four-set gives three partitions into two pairs of equal syndrome.

Two distinct doubles cannot differ by a stabilizer because their product has weight at most four. A minimum-weight decoder with perfect syndrome readout therefore corrects one double per occupied double-error syndrome, giving

$$
B_2=2\cdot31+3\cdot28\cdot27+354=2684
\quad\text{out of}\quad 9\binom{28}{2}=3402.
$$

The separate [enumeration of all admissible lifts](lifting.md) bounds the number of distinct YY syndromes by 354 when $I=9$. Thus **$B_2\le2684$ conditional on $L_4=1423$**, with equality here. This last bound uses the computer search described there in addition to the moment argument above.
