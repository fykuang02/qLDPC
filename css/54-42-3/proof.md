# Bounds for the binary CSS code [[54,42,3]]

[中文](proof.zh-CN.md) · [Comparison](README.md) · [Independent checks](scripts/check.py)

We count physical Pauli strings up to phase. Write $L_j$ for the number of weight-$j$ strings in the normalizer outside the stabilizer. We first minimize the maximum check weight and then $L_3$. Both minima are attained.

## Why a check must weigh at least 25

Suppose a binary CSS code has $n\le54$, $k\ge42$ and $d\ge3$. Write $r,s$ for the X and Z check ranks. Take a basis of coordinate vectors modulo the Z row space. Its $n-s=k+r$ X labels are distinct and nonzero. Otherwise one or two basis elements give an undetected Z error outside that row space. Hence $k+r\le2^r-1$. Applying this on both sides gives $r,s\ge6$. Since $r+s\le12$, the only possibility is $r=s=6,n=54,k=42$.

Take six independent checks on each side. A nonzero linear functional can vanish on at most 31 of the 48 basis labels. Thus a nonidentity stabilizer has weight at least 17. The distance condition now forces all 54 columns on each side to be distinct and nonzero, raising the stabilizer bound to 23. The lightest 54 such labels have total weight $6+30+60+52=148$. Even allowing redundant generators, the maximum row weight must be at least **25**.

## The two types of minimizing sets

Write $U$ for the nine omitted nonzero six-bit labels and let $V=\{63\oplus u:u\in U\}$. Row $i$ weighs $23+\#\{v\in V:v_i=1\}$. At cap 25 each bit occurs at most twice. If $V$ has $s$ singletons and $z$ copies of zero, its total weight is at least $18-2z-s$ and at most 12. Thus $s\ge6-2z$.

An unordered pair of distinct nonzero labels determines a unique third with zero triple sum. The full set has 651 such triples with 31 through each point. Inclusion-exclusion leaves $651-9\cdot31+\binom92-T(U)=408-T(U)$ triples. Here $T(U)$ counts triples in $V$ with XOR 63.

[Enumeration](scripts/search/classes.py) fixes the first $s$ singleton bits, weights by $\binom6s$, and takes remaining masks in order of increasing weight and value, respecting the six caps. This counts each labeled choice exactly once with the indicated multiplicity.

| Retained triples | 406 | 407 | 408 |
|---|---:|---:|---:|
| Labeled sets | 75 | 535 | 315 |

The 75 minimizers form two classes under bit permutations. The table gives the multiplicities of the nonzero row combinations by weight. Each of the six chosen rows has weight 25. For a single side $Q$ counts zero-sum four-subsets. With $m_v$ the number of unordered pairs of XOR $v$, we have $Q=\sum_v\binom{m_v}2/3$.

| Type | Sets | 25 | 26 | 27 | 28 | 29 | 30 | 31 | $Q$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 15 | 6 | 9 | 20 | 15 | 6 | 7 | 0 | 5184 |
| B | 60 | 7 | 7 | 19 | 19 | 5 | 5 | 1 | 5185 |

For an undetected weight-three Pauli, each nonempty binary component must use all three sites. Hence $L_3$ equals the two triple counts plus the number of common triples. The [selected matrices](evidence/submission.json) have type B on both sides, commute and have disjoint triple families. They achieve **812**. Pure triples witness distance exactly three.

## Lower bound on weight-four errors

Assume both minima. Let $j$ denote the number of type B sides. For row combinations $a,b\in\mathbb F_2^6$, let $w$ be the size of the union of their supports and put $y=41-w$, $\lambda=162-4w=4y-2$. Let $K_i$ be the coefficient of $t^i$ in $(1+3t)^{54-w}(1-t)^w$. Averaging the commutation signs over stabilizers counts undetected words. The average of $K_i$ for $1\le i\le4$ is therefore $L_i$. Differentiation gives $\lambda K_i=(i+1)K_{i+1}+2iK_i+3(55-i)K_{i-1}$. The first four moments of $\lambda$ are

$$0,\qquad 162,\qquad 5196,\qquad 136872+24L_4.$$

Over all 4096 pairs we obtain $\sum y^2=42496$ and $\sum y^4=2917504+384L_4$. Removing the origin and both pure spectra in the table gives, over the 3969 mixed pairs $a,b\ne0$,

$$\sum y^2=17361,\qquad\sum y^4=384L_4-4453215-96j.$$

By commutation the intersection has even size. Since each row is odd, $y$ is even exactly when the coefficient vectors have opposite parity. There are $2\cdot31\cdot32=1984$ even mixed entries. Thus for $P(y)=(y^2-1)(y^2-9)+15[y\text{ even}]$ we get

$$P(y)\ge24[4\mid y],\qquad \sum_{\rm mixed}P(y)=384L_4-4561344-96j.$$

The inequality holds directly for $|y|\le3$ and follows from the product for larger integers.

### At least 424 mixed multiples of four

Let $D$ count all multiples of four, now including the pure entries. Fix $a$ and take the 32 vectors $b$ of opposite parity. On that affine five-space, $y/2$ modulo two is quadratic. Indeed, if $v$ is the weight of the Z combination outside the X support, its parity is fixed and $\lfloor v/2\rfloor\equiv\binom v2$ modulo two. The polar matrix $A(a)$ is the binary Gram matrix of the restricted Z rows, on the even coefficient subspace. The coordinate restriction depends affinely on $a$, hence so does $A(a)$.

A quadratic function on five bits with polar rank $2t$ has $16$ or $16\pm2^{4-t}$ zeros. Squaring the signed sum and grouping inputs by their difference leaves only differences in the radical. The sign there is a character, giving a square of zero or $2^{10-2t}$. For ranks 0, 2, 4 the zero counts are therefore at least 0, 8, 12. Each pure side contributes exactly twelve multiples of four (weights 25 and 29), so $A(0)$ has rank four, and the same is true with the roles reversed.

If the image contains no zero matrix, $D\ge64\cdot8=512$. Otherwise let $A(a_*)=0$. Pair each $a$ with $a+a_*$. The two matrices sum to $A(0)$, so their ranks sum to at least four. Write $m$ for the number of zero matrices counted with multiplicity. The zero fiber is an affine subspace avoiding the origin, so $m$ is a power of two at most 32. Exactly $m$ pairs contain a zero matrix. These pairs contribute at least twelve each. Every other pair contributes at least sixteen. Hence $D\ge512-4m$, sufficient for $D\ge448$ if $m\le16$.

If $m=32$, the zero fiber is a hyperplane avoiding zero. Its intersection with the odd vectors is either all 32 odd vectors or a four-dimensional affine subspace. On the odd vectors, the pure function $y(a,0)/2$ modulo two has polar rank four. Restricting to codimension one drops rank by at most two. On four bits this leaves at least four zeros by the same signed-sum calculation. For these at least four inputs the row function is affine and takes value zero at $b=0$, so it contributes at least 16 zeros beyond the zero-matrix allowance. Thus $D\ge384+4\cdot16=448$ also in this case.

Subtract the 24 pure multiples, leaving at least 424 mixed ones. We conclude

$$L_4\ge\left\lceil11905+\frac{j}{4}\right\rceil.$$

For this type B pair the lower bound is 11,906 and the observed count is 12,176. Whether the bound is sharp is open.

## Decoder and geometry

There are $9\binom{54}2=12879$ doubles. Different errors of weight at most two having the same syndrome differ by a logical since no nonidentity stabilizer is that light. Reserving the identity and all 162 singles gives $B_2\le3933$. The selected design occupies 3,849 remaining syndromes with doubles. The double multiplicities $c_s$ also satisfy $\sum_s\binom{c_s}2=6L_3+3L_4$. Each triple has three choices of shared site and two splits of its Pauli. Each quadruple has three unordered pair partitions.

Both layers fill all 27 sites. In each of the [53 sampled triangular patches](scripts/search/patches.py), a group of $t$ different nonzero labels requires $\lceil\log_2(t+1)\rceil$ bits. Groups with all cross distances exceeding the target must use disjoint bits. For squared diameter 16 the checker finds incompatible groups in every patch. The next triangular squared distance is 19, achieved here. Optimality for other patches or continuous coordinates is open.
