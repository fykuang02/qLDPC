# Bounds for the binary CSS code [[53,41,3]]

[中文](proof.zh-CN.md) · [Designs](README.md) · [Independent checks](scripts/check.py)

Count physical Pauli strings up to phase. Let $L_j$ count weight-$j$ strings in the normalizer outside the stabilizer. We first minimize maximum check weight, then $L_3$. Both optima are attained here.

## Rank and row weight

Write $r,s$ for the two check ranks of a binary CSS code with $n\le53$, $k\ge41$, $d\ge3$. A basis of coordinate vectors modulo the Z row space has $n-s=k+r$ members. Their X labels are distinct and nonzero. Otherwise one or two basis elements would give an undetected Z error outside the Z row space. Thus $k+r\le2^r-1$. Applying this on both sides forces $r,s\ge6$. Since $r+s\le12$, we have $r=s=6$, $n=53$ and $k=41$.

Take six independent checks on each side. A nonzero linear combination vanishes on at most 31 of the 47 basis labels. This rules out nonidentity stabilizers of weight below 16. Distance three then forces all 53 labels to be distinct and nonzero on each side, raising the stabilizer lower bound to 22. The 53 lightest labels have total weight $6+30+60+48=144$. Hence the maximum check weight is at least **24**, even if redundant checks are allowed.

## The labels are forced

At cap 24 each side contains all labels of weights one through three and twelve of the fifteen labels of weight four. The rows must all have weight 24. Write $U$ for the ten omitted labels and $V=\{63\oplus u:u\in U\}$ for their six-bit complements. Row $i$ has weight $22+\#\{v\in V:v_i=1\}$. Thus $V$ consists of zero, six unit vectors and three pairs partitioning the bits. [Enumeration](scripts/search/classes.py) checks all $5\cdot3=15$ possibilities, equivalent under bit permutations.

Every unordered pair in the original nonzero space determines a third label with zero triple sum. Out of 651 triples there are 31 through each point. Exactly one triple is wholly omitted, since the only three elements of $V$ with XOR 63 are the three pairs. Inclusion-exclusion leaves $651-10\cdot31+\binom{10}2-1=385$ triples on each side. Every nonempty component of an undetected weight-three Pauli must use all three sites. Therefore $L_3$ equals 770 plus the number of shared triples. The [submitted matrices](evidence/submission.json) commute and have no shared triples, attaining **770**. The pure triples give exact distance three.

## A lower bound on weight four

Assume both optima. For stabilizer row combinations $a,b\in\mathbb F_2^6$ write $w$ for the union weight. Nonzero pure combinations have weights $24,26,28,30$ with multiplicities $6,25,29,3$ per side. To see this, a combination touching $t$ pairs takes value one on $2t$ elements of $V$. The count on $U$ is $2t$ for even combinations and $10-2t$ for odd ones. Subtract from 32. The binary Gram matrix on either side is a direct sum of three alternating two-by-two blocks after ordering the bits by pairs. This follows by removing the omitted columns from the full nonzero space. In particular the rank is six.

All $w$ are even by commutation. Put $x=20-w/2$ and $\lambda=159-4w=8x-1$. Let $K_j$ be the coefficient of $t^j$ in $(1+3t)^{53-w}(1-t)^w$. Averaging the Pauli commutation signs over stabilizers leaves exactly the undetected strings, so for $1\le j\le4$ the average of $K_j$ is $L_j$. Differentiation gives $\lambda K_j=(j+1)K_{j+1}+2jK_j+3(54-j)K_{j-1}$. The first four moments of $\lambda$ are

$$0,\quad159,\quad4938,\quad130965+24L_4.$$

Subtract the origin and both pure spectra. In the 3969 mixed entries $a,b\ne0$ we obtain

$$\sum x^2=4384,\qquad \sum x^4=24L_4-256448.$$

Let $M$ count odd $x$ among these entries. For integers $x$, $x^4-4x^2+3[x\text{ odd}]\ge0$, hence $L_4\ge11416-M/8$.

### Counting odd entries

Let $D=M+56$ include the pure combinations and the origin. For fixed $a$, the parity of $x$ as a function of $b$ is quadratic. The Z weight $v$ outside the X support is even and $v/2\equiv\binom v2$ modulo two. Thus its polar matrix $A(a)$ is the Gram matrix of the Z rows on those outside coordinates. It is affine in $a$ and $F=A(0)$ has rank six.

For rank $2j$, the odd count of a quadratic function on six bits is 32 or $32\pm2^{5-j}$. Indeed, square its signed sum and group the pairs of inputs by their difference. Only differences in the radical of the polar form contribute. The residual sign there is a character, so the square is zero or $2^{12-2j}$. Thus ranks $0,2,4,6$ allow at most $64,48,40,36$ odd entries respectively. In particular any nonzero quadratic polynomial function has weight at least 16.

**No zero matrix in the image.** If rank four never occurs, take a four-dimensional subspace where $F$ is nondegenerate. The Pfaffian of the restriction of $A(a)$ has degree at most two and is nonzero at the origin. Its support contains at least 16 inputs, all of rank six. Thus $D\le16\cdot36+48\cdot48=2880$.

If a rank-four matrix $A_*$ occurs, take an $F$-nondegenerate four-space containing a nonzero vector of its kernel. Such a vector extends to a symplectic basis for $F$. The restricted Pfaffian equals one at the origin and zero at $A_*$. A second four-space nondegenerate for $A_*$ gives a second, independent Pfaffian. Both functions and their sum have weight at least 16, so the union of their supports has at least 24 inputs. Those inputs have rank at least four. Thus $D\le24\cdot40+40\cdot48=2880$.

**A zero matrix occurs.** Suppose $A(a_*)=0$. The fiber $U_0$ of zero is an affine space of size $m$, a power of two. Pair $a$ with $a+a_*$. The matrices sum to $F$, so their ranks sum to at least six. The $m$ pairs containing a zero matrix have at most 100 odd entries each. All other pairs have at most 88. If $x(a,0)$ is even on a zero-matrix row, its affine parity function gives at most 32 odd entries. With $h$ the number of $a\in U_0$ for which $x(a,0)$ is odd, this gives

$$D\le2816+12m-32(m-h).$$

The pure parity function $q(a)=x(a,0)\bmod2$ has full polar rank, so all Walsh coefficients are $\pm8$, including $+8$ at zero. Expanding the indicator of $U_0$ into $64/m$ characters, each with coefficient $\pm m/64$ and positive constant coefficient, gives $m-2h\ge m/4-8$. Therefore $D\le\min(2816+12m,2944-8m)\le2880$, using the first bound for $m\le4$ and the second for $m\ge8$.

Both cases give $M\le2824$ and **$L_4\ge11063$**. The selected code has 11,258 weight-four logicals. Sharpness remains open.

## Decoder and geometry

There are $9\binom{53}2=12402$ doubles. Distinct errors of weight at most two with the same syndrome differ by a logical, since no stabilizer is that light. Reserving the identity and the 159 single syndromes gives $B_2\le3936$. Counting occupied double syndromes outside these 160 gives exactly 3,816 for the selected design. As a cross-check, double multiplicities $c_s$ satisfy $\sum_s\binom{c_s}2=6L_3+3L_4$. A triple has three choices of shared site and two splits of its Pauli. A quadruple has three pair partitions.

Each of the [53 triangular patches](scripts/search/patches.py) has 27 sites, one singly occupied and the others double. A group of $t$ distinct nonzero labels requires $\lceil\log_2(t+1)\rceil$ bits. Groups with all cross distances above the target must use disjoint bits. This leaves only two combinations of shape and singleton site at squared diameter 16. [SAT](scripts/search/anyshape.py) rules out both, allowing any of the 63 nonzero labels on the constrained sites of one side, forbidding duplicates and shared bits on far pairs, and ordering bits by their first occurrence. The next triangular squared distance is 19, attained here. Other site sets and continuous layouts remain open.
