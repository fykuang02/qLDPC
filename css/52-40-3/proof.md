# Bounds for the binary CSS code [[52,40,3]]

[中文](proof.zh-CN.md) · [Designs](README.md) · [Independent checks](scripts/check.py)

Count physical Pauli strings up to phase. Write $L_j$ for the number of weight-$j$ strings in the normalizer outside the stabilizer. The optimization order here is maximum check weight, then $L_3$. We prove both minima and give secondary bounds.

## Six checks on each side

Let the binary check ranks be $r,s$ in a CSS code with $n\le52$, $k\ge40$ and $d\ge3$. A basis of coordinate vectors modulo the Z row space has size $n-s=k+r$. Its X labels are distinct and nonzero. Otherwise one or two basis elements would give an undetectable Z error outside the Z row space. Thus $k+r\le 2^r-1$. Applying the same argument on the other side gives $r,s\ge6$. Since $r+s\le12$, we need $r=s=6$, $n=52$, $k=40$.

Take any six independent rows on each side. A nonzero linear combination vanishes on at most 31 of the 46 basis labels. Every nontrivial stabilizer has weight at least 15. The distance condition now forces all 52 columns on each side to be distinct and nonzero, improving the stabilizer bound to 21. Their minimum total weight is $6+30+60+44=140$. The maximum check weight must therefore be at least **24**, even with redundant rows.

## Minimum number of weight-three logicals

Each side omits eleven labels $U$ from the 63 nonzero six-bit vectors. Set $V=\{63\oplus u:u\in U\}$. Check $i$ has weight $21+\#\{v\in V:v_i=1\}$. At cap 24 each bit occurs at most three times. [Enumeration](scripts/search/classes.py) chooses whether zero occurs and fixes the first $s$ unit vectors, weighting by $\binom6s$. There are at least two unit vectors since the total weight is at most 18. The remaining masks are chosen in increasing order of weight and then value, with the six caps enforced. This counts every labeled choice exactly once up to the indicated multiplicity.

Each unordered pair determines a third label with zero triple sum. There are 651 triples, 31 through each label. Inclusion-exclusion gives $651-11\cdot31+\binom{11}{2}-T(U)=365-T(U)$ retained triples, where $T(U)$ counts triples in $V$ with XOR 63.

| Retained triples | 360 | 361 | 362 | 363 | 364 | 365 |
|---|---:|---:|---:|---:|---:|---:|
| Labeled sets | 1,170 | 9,135 | 42,325 | 61,680 | 38,640 | 7,359 |

The 1,170 minima give nine classes under bit permutations. Their nonzero row combinations have the following spectra, with $Q$ counting zero-sum four-subsets on that side. All have six rows of weight 24 and binary Gram rank at least four. The checker verifies these facts, using unordered pair-sum multiplicities $m_v$ and $Q=\sum_v\binom{m_v}2/3$.

| Class group | Sets | 24 | 26 | 28 | 30 | 32 | $Q$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 990 | 9 | 36 | 14 | 4 | 0 | 4441 |
| B | 180 | 10 | 32 | 20 | 0 | 1 | 4445 |

In a normalizer word of weight three, either binary component must be empty or occupy all three positions. Hence $L_3$ is the sum of the two triple counts plus the number of common triples. The [selected matrices](evidence/submission.json) commute, have no shared triple and attain **720**. Nonzero distinct labels exclude weight one and two and the pure triples give distance exactly three.

## A secondary bound for weight four

Assume both minima. For a product of stabilizer rows indexed by $a,b\in\mathbb F_2^6$, write $w$ for the union weight, $y=39-w$ and $\lambda=4y$. The sign sum for all 156 single-qubit Paulis against this product is $\lambda$. Averaging products of signs over all stabilizers counts undetected products. Equivalently the coefficient $K_j$ of $t^j$ in $(1+3t)^{52-w}(1-t)^w$ averages to $L_j$ for $1\le j\le4$. Differentiation gives $\lambda K_j=(j+1)K_{j+1}+2jK_j+3(53-j)K_{j-1}$. Thus the first four moments are

$$0,\quad156,\quad312+6L_3,\quad72696+72L_3+24L_4.$$

Subtract the origin and the two pure spectra above. Over the 3969 mixed entries $a,b\ne0$, $y$ is odd by commutation. With $x=(y+3)/2$, $R=(y^4-10y^2+9)/384=\binom{x}{4}$ (polynomial convention), $H=1/2+(y^3-7y)/12$ and $G=8R+H$, this gives

$$\sum H=857,\qquad L_4=\frac{31710+Q_X+Q_Z}{4}+\sum R.$$

For integer $x$ here $G\ge0$, $G\bmod16=x\bmod2$, and $3G\ge x(x-2)$. These are checked directly over $-13\le y\le39$ odd. Fix $a\ne0$ with pure weight $u$. The 52 minus $u$ columns outside its support are distinct and nonzero, so the character sum on those columns as $b$ varies has mean zero and second moment $52-u$. Removing $b=0$ gives

$$Y=\sum y=32(26-u)-(39-u),\qquad Z=\sum y^2=16((26-u)^2+52-u)-(39-u)^2.$$

Hence the row sum of $G$ is at least $(Z+2Y-189)/12$. If $M$ of the 63 entries have odd $x$, it also lies in $M+16\mathbb Z_{\ge0}$.

Including $b=0$, the parity of $x$ is quadratic. Indeed $x=(42-u-v)/2$ where $v$ is the even weight of the Z combination outside the fixed support. Modulo two, $v/2=\binom v2$ and the polar matrix is the binary Gram matrix of these restricted Z rows. For rank $2j$, the odd count is 32 or $32\pm2^{5-j}$. Squaring the signed sum and collecting pairs of inputs by their difference leaves only differences in the radical, with a linear sign there. Thus the squared sum is zero or $2^{12-2j}$. Subtract the parity of $(42-u)/2$ to get $M$. Taking the smallest admissible row sum yields the following bounds.

| $u$ | 24 | 26 | 28 | 30 | 32 |
|---|---:|---:|---:|---:|---:|
| All | 23 | 16 | 15 | 16 | 23 |
| Rank at least four, sufficient bounds | 23 | 24 | 23 | 24 | 23 |

The restricted Gram matrix depends affinely on $a$. At $a=0$ its rank is at least four, so a principal four-row Pfaffian is nonzero there. Indeed two successive alternating pivots select four such indices. This Pfaffian has degree at most two, hence is one at least 16 times by the same quadratic count. At least 15 nonzero rows have rank at least four. Among these, at most 9 for A or 11 for B have weight 24 or 32. Thus $\sum G$ is at least $1057+6\cdot8$ for A, or $1065+4\cdot8$ for B. Since $\sum G=857+8\sum R$, we get $\sum R\ge31$ with either side A (choose it as row side), or $\ge30$ for BB. In all cases **$L_4\ge10179$**. The selected code has 10,387. Sharpness is open.

## Decoder and geometry

There are $9\binom{52}2=11934$ doubles. Two distinct errors of weight at most two with the same syndrome differ by a logical since no stabilizer is that light. Reserving the identity and 156 single syndromes gives $B_2\le3939$. Counting occupied double syndromes outside those 157 gives exactly 3,842 for the selected design. As a cross-check, double multiplicities $c_s$ satisfy $\sum_s\binom{c_s}2=6L_3+3L_4$. A triple has three choices of shared site and two splits of its Pauli, and a quadruple has three pair partitions.

For the [68 triangular patches](scripts/search/patches.py), both layers are full. Groups of $t$ distinct nonzero labels require $\lceil\log_2(t+1)\rceil$ bits. Two groups with all cross distances above the target must use disjoint bits. This excludes 67 patches at squared diameter 16. For the remaining patch, [SAT](scripts/search/anyshape.py) assigns two different labels per constrained site from all 63, forbids repeats and shared bits on far pairs, and orders the six bits by first occurrence. The formula is unsatisfiable. The next triangular squared distance is 19, achieved here. This leaves other site sets and continuous layouts open.
