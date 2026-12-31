# Bounds for the 51-qubit CSS design

[中文](proof.zh-CN.md) · [Code and data](README.md) · [Enumeration](scripts/search/classes.py) · [Checker](scripts/check.py)

## Why the maximum check weight must reach 23

Let a binary CSS code have $n\le51,k\ge39,d\ge3$, with X and Z ranks $r,s$. Pick coordinate vectors that form a basis modulo the Z check space. The $n-s=k+r$ X columns on these coordinates are distinct and nonzero, since a violation gives an undetected Z error of weight at most two outside that space. Hence $39+r\le2^r-1$, and likewise for $s$. Both ranks are at least six. Since $r+s=n-k\le12$, the only parameters here are $n=51,k=39,r=s=6$.

A nonzero linear functional vanishes on at most 31 distinct nonzero six-bit labels. A nonidentity pure stabilizer therefore has weight at least $45-31=14$. The support of a mixed stabilizer is a union of pure supports. A zero or repeated column would thus yield a logical error of weight one or two, so all 51 labels on each side are distinct and nonzero. This improves the stabilizer weight bound to **20**. We can choose independent rows among the original checks. The lightest 51 labels have total weight $6+30+60+40=136$, forcing a row of weight **23** or more.

## Minimum number of weight-three logicals at this cap

For a column set $S$, let $U$ be the 12 omitted nonzero labels, and let $V$ be their six-bit complements. If bit $i$ occurs $c_i$ times in $V$, the row weighs $32-(12-c_i)=20+c_i$. Thus $c_i\le3$ and the total weight is at most 18. A set of 12 labels with $s$ singletons and $z$ empty sets has weight at least $s+2(12-z-s)$. This requires $4\le s\le6$. Even with zero and all six singletons the minimum total is 16, so no label can weigh more than four. These bounds give the finite loops in the enumeration. There are 8,317 admissible sets.

Among all 63 nonzero labels there are 651 zero-sum triples, 31 per label and one per pair. Inclusion-exclusion gives

$$T(S)=651-12\cdot31+\binom{12}{2}-T(U)=345-T(U).$$

Here $T(U)$ counts triples of $V$ with XOR 63. At $T(S)=341,342,343,344,345$ the respective counts are 450, 2280, 3225, 2160 and 202. The 450 minimizers fall into three classes under permutations of the six bits. In the table the common part of each $V$ is $\{0,2,4,8,16,32\}$.

| Class | Remaining labels | Sets | Pure weights 23 through 30, in order |
|---|---|---:|---|
| A | 1, 7, 56, 3, 24, 36 | 90 | 6, 5, 12, 18, 14, 6, 0, 2 |
| B | 1, 11, 25, 6, 36, 48 | 180 | 6, 4, 14, 19, 10, 7, 2, 1 |
| C | 7, 6, 9, 24, 48, 33 | 180 | 6, 4, 14, 19, 10, 7, 2, 1 |

Write $A_X,A_Z$ for the zero-sum index triples on each side. Each gives a pure logical. Any nonzero component of an undetected weight-three error must occupy all three sites, so the only other possibility is YYY on a common triple. Hence $L_3=|A_X|+|A_Z|+|A_X\cap A_Z|\ge682$. The selected pair uses class A twice, with no common triples. Each side contains the unit columns and all cross inner products are even. This proves exact distance three and attainment of both minima.

## At most 3,930 correctable doubles

Assume both minima hold. Distinct doubles cannot share a successful correction in one syndrome because the stabilizer weight is at least 20. Preserving the identity and all singles leaves $4096-154=3942$ syndromes. For $u\in U$, let $t_u$ count triples in $U$ containing $u$. There are $31-11+t_u$ pairs of selected columns with XOR $u$. Each pair $i,j$ can cover only three nonzero entries of the other syndrome component, namely $z_i,z_j,z_i+z_j$, whose XOR is zero.

For $t_u=0$ this misses at least three entries out of 63. The frequencies of $t=0,1,2$ are $(4,4,4)$ in classes A and C and $(3,6,3)$ in B. Four such rows or columns leave 12 holes. If both sides are B, first count nine holes in the three zero-triple rows. Each of the three zero-triple columns must miss at least one entry outside those rows. Otherwise it covers the other 60 entries exactly once. As all 63 labels have XOR zero and the covered labels have XOR zero, the three missing row labels must form a zero-sum triple, contradicting their zero triple counts. These cells cannot hold the identity or a single, so $B_2\le3942-12=3930$.

## At least 9,341 weight-four logicals

Assume both minima hold. With uniform stabilizer coefficients $a,b\in\mathbb F_2^6$, let $w$ be the stabilizer weight, $y=39-w$, and $\lambda=153-4w=4y-3$. This is the sum of the 153 single-error commutation signs. For the sum $\mu$ of double-error signs we have $\lambda^2=153+2\lambda+2\mu$. By character orthogonality, averaging a product of signs counts equal syndromes. Thus $E\lambda=E\mu=0$, $E\lambda\mu=3L_3$ and $E\mu^2=11475+12L_3+6L_4$. In the last identity the factors count ordered splittings of a triple with one shared site or of a quadruple into disjoint doubles. This gives

$$E\lambda^2=153,\quad E\lambda^3=4398,\quad E\lambda^4=119025+24L_4.$$

Every row weighs 23 and cross intersections are even. Thus $w\equiv |a|+|b|\pmod2$. Exactly half of the 4,096 values of $y$ are even. Put $P(y)=y^4-10y^2+9+15[2\mid y]$, nonnegative on integers. Summing gives $2535168+384L_4$. The identity contributes 2298240 and each nonidentity pure side contributes $1904064+96[\text{class A}]$ from the table. If $A$ counts class A sides,

$$\sum_{a,b\ne0}P(y)=384(L_4-9300)-96A.$$

### Cells divisible by four

On the odd-$w$ slice, $F=[4\mid y]=\binom{w}{2}\bmod 2$. Fix $a$ and vary $b$ in the prescribed parity class. The directions form the five-dimensional even subspace $H$. The restricted function is quadratic. Its alternating polar form on $H$ is

$$B_a(h,k)=\sum_{i:a\cdot x_i=0}(h\cdot z_i)(k\cdot z_i).$$

Indeed $w$ is the X weight plus the Z weight outside the X support. Direction vectors there have even weight by commutation and parity. The polar matrix varies affinely with $a$. A quadratic function on $m$ bits of polar rank $r$ has weight $2^{m-1}$ or $2^{m-1}\pm2^{m-1-r/2}$, by squaring its signed sum and grouping by differences in the radical.

At $a=0$ the same matrix, on even $b$, has rank four since the weight table gives 20 ones for the second bit of the pure weight (weights 26 and 30). A principal order-four Pfaffian nonzero there has degree at most two in $a$, hence at least 16 rows have rank four. Ranks two and four guarantee at least 8 and 12 ones per row respectively.

The rank-zero rows form an affine subspace or the empty set. If there are at most 16, we count at least $48\cdot8+16\cdot4=448$ ones. Otherwise they form a hyperplane $\ell(a)=1$ and the other 32 rows all have rank four, giving 384. If $\ell$ is parity, at least 16 zero-rank rows have $F(a,0)=1$ by the pure table. Otherwise restrict to odd $a$ in that hyperplane. The pure X polar rank on even directions is four by the same calculation, and restricting by one linear condition lowers it by at most two. At least four of the 16 points therefore have $F(a,0)=1$. Each such rank-zero row is a nonzero affine function and adds at least 16. Both cases reach 448. Removing pure cells leaves at least $416-4A$ mixed cells with $4\mid y$.

### Extra contribution from weight 23

Fix a weight-23 X row of the stabilizer table. Over nonzero $b$, 31 values of $y$ are even and 32 odd. At least $t=7$ of the even values are multiples of four, since the quadratic on even $b$ is one at zero and has at least eight ones including zero. For the 28 remaining labels, $2y=4+\sum_i(-1)^{b\cdot z_i}$. Orthogonality gives $\sum_{b\ne0}y^2=16(16+28)-256=448$. Set $D=9,4,0$ on odd, two modulo four, and zero modulo four arguments respectively, and $E=(y^2-D)_+$. Then $\sum E\ge36+4t$.

On odd $b$, the sum of $y$ is 64 and the sum of squares is $352-16R$, where $R$ counts pairs of remaining labels with XOR 63. Restricting the character sum to odd parity gives these identities since no label is 63. If all odd values have magnitude at most three, some have magnitude one because 64 is not divisible by three. Their count is even by the square sum. The deficit relative to $D$ therefore improves the bound on $\sum E$ by 16. Otherwise an odd cell has $E\ge16$.

Pointwise $P\ge24[4\mid y]+6E$ and on odd arguments $P\ge24E$. The six weight-23 rows and six analogous columns intersect only on odd arguments. Each can charge $6E$ per cell and, in the large odd case, another $6E$ at one such cell without double counting beyond the available $24E$. Thus each adds at least $6(36+4\cdot7+16)=480$ above the divisible-by-four term.

$$384(L_4-9300)-96A\ge24(416-4A)+12\cdot480,\qquad L_4\ge9341.$$

The selected value is 9,584. Whether the bound is attainable remains open.

## Layout claim

The [patch generator](scripts/search/patches.py) lists 68 shapes from a finite grid of centers with ties. Each has one singly occupied site and 25 double sites. For diameter four, groups mutually separated by distances above four must use disjoint row bits. A group of $t$ qubits needs at least $\lceil\log_2(t+1)\rceil$ bits. This necessary condition leaves 91 cases. The [SAT test](scripts/search/anyshape.py) allows all 63 nonzero labels on one side and still rules out each case. It orders the bits by first appearance and constrains two double sites with at least four common far qubits to use at most three bits in total. The next possible squared distance is 19 and the selected layout attains it on this lattice. This conclusion only covers the sampled shapes and occupancy pattern.
