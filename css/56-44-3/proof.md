# Bounds for the binary CSS code [[56,44,3]]

[中文](proof.zh-CN.md) · [Comparison](README.md) · [Independent checks](scripts/check.py)

We count physical Pauli strings up to phase. Let $L_i$ count the weight-$i$ strings that commute with all checks and lie outside the stabilizer group. We minimize the maximum check weight and then $L_3$. The selected code attains both minima.

## The lightest possible generators force the column set

Suppose $n\le56$, $k\ge44$ and $d\ge3$. Let $r,s$ be the X and Z check ranks. Choose a basis of coordinate vectors modulo the Z row space. The $n-s=k+r$ corresponding X columns must be distinct and nonzero. Otherwise one or two basis elements give an undetected Z error outside the Z row space. Hence $k+r\le2^r-1$. Applying the argument on both sides gives $r,s\ge6$. Since $r+s\le12$, this forces $r=s=6$, $n=56$, $k=44$.

Take six independent checks on each side. A nonzero linear functional can vanish on at most 31 of the 50 basis labels, so every nonidentity stabilizer weighs at least 19. The distance condition now forces all 56 labels on each side to be nonzero and distinct, raising the stabilizer bound to 25. There are exactly 56 six-bit labels of weights one through four. Their total weight is $6+30+60+60=156$. Thus the maximum row weight must be at least **26**, even allowing redundant generators. At cap 26 the six independent rows all weigh 26, and their columns are precisely

$$S=\{v\in\mathbb F_2^6:1\le |v|\le4\}.$$

The omitted nonzero set $U$ contains the all-ones label and its six distance-one neighbors. A row combination indexed by a label of weight $t>0$ has weight $25+t$ for odd $t$, or $32-t$ for even $t$. Indeed, it has 32 ones on all labels, of which $7-t$ or $t$ respectively occur in $U$. The 63 pure combinations therefore have weights 26, 28 and 30 with multiplicities 7, 35 and 21. In particular every stabilizer has even weight since the X and Z supports intersect evenly.

## At least 910 weight-three logical errors

Any two distinct nonzero labels determine a third so the sum is zero. The full set has 651 such triples with 31 through each point. No triple lies in $U$, since any two omitted labels sum to a label of weight one or two. Inclusion-exclusion leaves $651-7\cdot31+\binom72=455$ triples per side.

Each nonempty binary component of an undetected weight-three Pauli must occupy all three sites. Thus $L_3$ equals 910 plus the number of common triples, which are exactly the supports of undetected Y triples. The [selected matrices](evidence/submission.json) commute and their triple families are disjoint. They attain **910**, and pure triples witness distance exactly three.

As another check, let $m_v$ count unordered pairs of distinct labels in $S$ with XOR $v$. Among all 63 labels each nonzero $v$ has 31 such pairs. Removing $U$ costs seven pairs, except that one is saved if $v\in U$ or if a pair lies entirely in $U$. The 21 internal sums are exactly the labels of weights one and two, each once. Hence $m_v=25$ for 28 values and 24 for the other 35. Each side has $\sum_v\binom{m_v}2/3=6020$ zero-sum four-subsets.

## Weight-four lower bound

Assume both minima. For coefficients $a,b\in\mathbb F_2^6$, let $w$ be the union size of their X and Z supports. Put $u=(42-w)/2$, an integer, and $\lambda=168-4w=8u$. Let $K_i$ be the coefficient of $t^i$ in $(1+3t)^{56-w}(1-t)^w$. This coefficient sums commutation signs over all weight-$i$ errors. Averaging over the 4096 stabilizers counts undetected errors by character orthogonality. The average is $L_i$ for $1\le i\le4$ since no nonidentity stabilizer is that light. Differentiating the generating function gives

$$\lambda K_i=(i+1)K_{i+1}+2iK_i+3(57-i)K_{i-1}.$$

With $L_1=L_2=0$ and $L_3=910$, the first four moments of $\lambda$ are $0,168,5796,149856+24L_4$. Thus $\sum u^2=10752$ and $\sum u^4=149856+24L_4$. The origin has $u=21$. On each pure side, $u=8,7,6$ occurs 7, 35, 21 times respectively. Its sums of squares and fourth powers are 2919 and 139923. Removing the origin and both pure sides leaves 3969 mixed entries $a,b\ne0$ with

$$\sum u^2=4473,\qquad \sum u^4=24L_4-324471.$$

Let $D$ count even $u$ in the full array. Then $D-56$ are mixed. Every integer satisfies $u^4\ge4u^2-3+3[2\mid u]$, by checking $|u|\le2$ and using $(u^2-1)(u^2-3)$ for larger values. Consequently

$$24L_4\ge330456+3(D-56).$$

### Why at least 1184 entries are even

Fix $a$. The function $u(a,b)$ modulo two is quadratic in $b$. Let $v$ count the ones of the Z combination outside the X support. It is even by commutation and the pure weights. Therefore $v/2\equiv\binom v2$ modulo two. Its polar matrix $A(a)$ is the binary Gram matrix of the Z rows restricted outside the X support. The product of parity terms in the polarization vanishes since the restricted weights are even. The coordinate mask is affine in $a$, so $A(a)$ is an affine family of alternating matrices.

A quadratic function on $h$ bits with polar rank $2t$ has $2^{h-1}$ or $2^{h-1}\pm2^{h-t-1}$ zeros. Squaring its signed sum and grouping by differences of inputs leaves only differences in the radical. The sign there is a character, giving a square of zero or $2^{2h-2t}$. For six bits and ranks zero, two, four and six the zero counts are at least 0, 16, 24 and 28. The pure side at $a=0$ has 28 zeros, so $A(0)$ has rank six. The same holds with the two sides reversed.

**If the family has no zero matrix**, all 64 rows contribute at least 16. At least 16 matrices have rank at least four, and at least eight have rank six. To see this, the Pfaffian of $A(a)$ is a polynomial of degree at most three which is nonzero at zero. The Pfaffian expansion along a row also gives a principal four-by-four submatrix with nonzero Pfaffian at zero, of degree at most two. The determinant of each alternating matrix is the square of its Pfaffian. A nonzero Boolean polynomial of degree $d$ on six bits is nonzero on at least $2^{6-d}$ inputs. After multilinear reduction, fixing all variables outside a monomial of largest degree leaves its coefficient unchanged. Thus

$$D\ge64\cdot16+16\cdot8+8\cdot4=1184.$$

**If $A(a_*)=0$**, pair each $a$ with $a+a_*$. The two matrices add to $A(0)$, so their ranks sum to at least six. The zero fiber has size $m$, a power of two at most 32 since it is an affine space missing the origin. Exactly $m$ pairs contain a zero matrix, each contributing at least 28. Each other pair contributes at least 40. Thus $D\ge1280-12m$, sufficient when $m\le8$.

For $m=16$ or $32$, restrict the pure function $u(a,0)$ modulo two to the zero fiber of dimension four or five. Its polar rank starts at six and drops by at most twice the codimension. Hence the restricted rank is at least two or four respectively. The same quadratic count gives at least four or twelve zeros. At each such input the row function in $b$ is affine and vanishes at zero. It contributes at least 32 extra zeros beyond the zero-matrix allowance. Both cases give $D\ge1184$.

Substitution proves **$L_4\ge13910$**. The selected matching gives 14,185. The [checker](scripts/check.py) recomputes both affine matrix families, their ranks, the parity counts and the moments. Whether the bound is attainable remains open.

For the selected code the rank frequencies in order 0, 2, 4, 6 are $(0,1,43,20)$ and $(0,3,33,28)$ in the two directions. They force $D\ge1624$. Direct counting gives $D=2072$. Substitution gives $L_4\ge14021$ for any matching with this same value of $D$. The observed 14,185 decomposes into 12,040 pure and 2,145 mixed errors.

## Decoder and geometry

There are $9\binom{56}2=13860$ doubles. Different errors of weight at most two with a common syndrome differ by a logical since no nonidentity stabilizer is that light. Reserving the identity and all 168 singles leaves $B_2\le3927$. The selected design uses 3,884 of these syndromes for doubles. Let $c_s$ count all doubles with syndrome $s$, including those with syndromes reserved for singles. Then $\sum_s\binom{c_s}2=6L_3+3L_4$. Each triple gives three choices of shared site and two splits of its Pauli. Each quadruple gives three unordered pair partitions.

Both layers fill 28 sites. In each of the [23 sampled triangular patches](scripts/search/patches.py), a group of $t$ distinct nonzero labels requires $\lceil\log_2(t+1)\rceil$ bits. Groups with all cross distances exceeding the target must use disjoint bits. At squared diameter 16 every patch has incompatible groups. The next triangular squared distance is 19, achieved here. Optimality for other patches or continuous coordinates is open.
