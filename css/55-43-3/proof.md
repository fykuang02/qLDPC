# Bounds for the binary CSS code [[55,43,3]]

[中文](proof.zh-CN.md) · [Comparison](README.md) · [Independent checks](scripts/check.py)

We count physical Pauli strings up to phase. Let $L_i$ count the weight-$i$ strings that commute with all checks and lie outside the stabilizer group. We minimize the maximum check weight and then $L_3$. The selected code attains both minima.

## The minimum maximum check weight is 26

Suppose $n\le55$, $k\ge43$ and $d\ge3$. Let $r,s$ be the binary CSS check ranks. Choose a basis of coordinate vectors modulo the Z row space. The $n-s=k+r$ corresponding X columns must be distinct and nonzero. Otherwise one or two basis elements give an undetected Z error outside the Z row space. Thus $k+r\le2^r-1$. The same argument on the other side gives $r,s\ge6$. Since $r+s\le12$, this forces $r=s=6$, $n=55$, $k=43$.

Take six independent checks on each side. Any nonzero linear functional vanishes on at most 31 of the 49 basis labels, so any nonidentity stabilizer weighs at least 18. The distance condition now forces all 55 columns on each side to be nonzero and distinct, raising that stabilizer bound to 24. The lightest 55 labels weigh $6+30+60+56=152$ in total. Even allowing redundant generators, the maximum row weight must be at least **26**.

## Nine classes attain the single-side triple minimum

Let $U$ be the eight omitted nonzero six-bit labels and $V=\{63\oplus u:u\in U\}$. Each check weighs 24 plus the number of elements of $V$ containing its bit. Thus each bit is used at most twice. If $V$ has $s$ unit vectors and $z$ copies of zero, its total weight is at least $16-2z-s$ and at most 12, so $s\ge4-2z$.

Every unordered pair of distinct nonzero labels belongs to a unique zero-sum triple. The full set has 651 triples and 31 through each point. Inclusion-exclusion gives $651-8\cdot31+\binom82-T(U)=431-T(U)$ retained triples. Here $T(U)$ counts triples in $V$ with XOR 63.

Each such triple partitions the six bits since each bit occurs at most twice in all of $V$. Two such triples cannot be disjoint. They would exhaust every bit twice and leave two distinct empty masks. They share at most one mask because two masks determine the third. Write the two triples as $ABC$ and $ADE$. The three remaining masks are disjoint subsets of $A$ since every bit outside $A$ is saturated. A third triple containing $A$ could use only those remaining masks, which cannot cover the complement of $A$. A third triple omitting $A$ would use one of $B,C$, one of $D,E$ and a remaining mask equal to $A$, a duplicate. Thus $T(U)\le2$.

The [enumerator](scripts/search/classes.py) fixes the first $s$ units, weights by $\binom6s$ and takes remaining masks in increasing weight and integer order under the bit caps. It counts each labeled choice once with this multiplicity.

| Retained triples | 429 | 430 | 431 |
|---|---:|---:|---:|
| Labeled sets | 945 | 5781 | 3680 |

The 945 minimizers form nine orbits under bit permutations. The table gives the multiplicities of nonzero row combinations by weight. Type E has six rows of weight 26. Type O has one of weight 25 and five of weight 26. Each contains all six unit labels, also checked by enumeration. Let $m_v$ count unordered pairs with XOR $v$. The number of zero-sum four-subsets is $Q=\sum_v\binom{m_v}2/3$.

| Type | Sets | Orbits | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | $Q$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| E | 705 | 7 | 0 | 14 | 0 | 38 | 0 | 10 | 0 | 1 | 5593 |
| O | 240 | 2 | 1 | 7 | 17 | 19 | 11 | 5 | 3 | 0 | 5592 |

For undetected weight-three Paulis each nonempty binary component must use all three positions. Thus $L_3$ is the sum of the two triple counts plus their intersection size. The [submitted checks](evidence/submission.json) are both E, commute and have disjoint triple families. They attain **858**. The pure triples witness distance exactly three.

## A lower bound on weight-four errors

Assume both minima. For coefficient vectors $a,b\in\mathbb F_2^6$, write $w$ for the size of the union of the X and Z supports and put $y=42-w$, $\lambda=165-4w=4y-3$. Let $K_i$ be the coefficient of $t^i$ in $(1+3t)^{55-w}(1-t)^w$. Averaging commutation signs over the stabilizers counts undetected errors. No nontrivial stabilizer has weight at most four, so the average of $K_i$ equals $L_i$ for $1\le i\le4$. Differentiation gives $\lambda K_i=(i+1)K_{i+1}+2iK_i+3(56-i)K_{i-1}$. The first four moments of $\lambda$ are

$$0,\qquad 165,\qquad 5478,\qquad 143121+24L_4.$$

Across all 4096 pairs we get $\sum y^2=44544$ and $\sum y^4=3485568+384L_4$. Remove the origin and the two pure spectra above. The remaining 3969 mixed pairs $a,b\ne0$ have $\sum y^2=17636$ and $\sum y^4=384L_4-C$. The following table collects the needed constants. Here $M$ counts even mixed entries, $H$ sums their squares and $D'$ counts mixed entries divisible by four.

| Pair | $C$ | $M$ | $H$ at least | $D'$ at least | $L_4$ at least |
|---|---:|---:|---:|---:|---:|
| O/O | 4815280 | 1985 | 8292 | 360 | 12879 |
| E/O | 4815376 | 1953 | 8612 | 412 | 12894 |
| E/E | 4815472 | 3969 | 17636 | 848 | 12885 |

### The even entries

The overlap has even size by commutation. Thus $\chi=(-1)^y$ is a character of the coefficient space. E contributes the trivial character. O contributes the bit of its single odd row. Splitting the 63 nonzero coefficient vectors of an O side into 31 even and 32 odd combinations gives $M$ immediately.

For a nontrivial $\chi$, let $N_i$ count weight-$i$ Paulis whose syndrome gives this character. Character orthogonality gives $\mathbb E(\chi K_i)=N_i$. Since $16y^2=2K_2+8K_1+174$, over all pairs

$$\sum\chi y^2=256(2N_2+8N_1).$$

The unit label of the odd row occurs on each O side. For O/O the two units therefore give a Pauli on one or two sites, so the sum is at least 512. For E/O the unit gives a single error and at least 23 doubles, since at most eight of the 31 unordered pairs summing to this unit can be lost. This gives at least 13824. Subtract 1764 for the origin and the pure signed sums of 12572 for E and $-100$ for O. Adding the unsigned mixed sum of 17636 and dividing by two gives the bounds on $H$.

### Counting multiples of four

Use E first for the mixed type. Fix $a$ and let $b$ vary over all combinations making $y$ even. These form an affine space of dimension five for an O second side and six for E. Put $s=1$ or $2$ respectively. On it $y/2$ modulo two is quadratic. Indeed, if $v$ is the Z weight outside the X support then its parity is fixed, and $\lfloor v/2\rfloor\equiv\binom v2$ modulo two. The polar matrix $A(a)$ is the binary Gram matrix of the restricted Z combinations on the subspace of even weight. The product of the two parity terms vanishes there. The mask selecting coordinates outside the X support depends affinely on $a$, hence so does $A(a)$.

A quadratic function on $h$ bits with polar rank $2t$ has $2^{h-1}$ or $2^{h-1}\pm2^{h-t-1}$ zeros. Squaring the signed sum and grouping by the difference of the two inputs leaves only differences in the radical. The sign there is a character, giving a square of zero or $2^{2h-2t}$. For ranks zero, two and at least four this gives lower bounds $0,8s,12s$. At $a=0$ the pure side has exactly $12s$ multiples of four by the weight table. The origin is excluded automatically since $y=42$. Thus $A(0)$ has rank four. The argument works on each pure side.

Write $D$ for the count including pure entries. If $A$ never vanishes then $D\ge512s$. Otherwise choose $A(a_*)=0$ and pair $a$ with $a+a_*$. The two matrices sum to $A(0)$, so their ranks sum to at least four. The zero fiber is an affine space avoiding zero. Its size $m$ is a power of two at most 32. Exactly $m$ pairs contain a zero matrix, each contributing at least $12s$. The others contribute at least $16s$. Hence $D\ge(512-4m)s$.

For O/O this gives $D\ge384$. With E first we have $D\ge448s$ when $m\le16$. If $m=32$ the zero fiber is a hyperplane. The pure function $y(a,0)/2$ modulo two has polar rank four and restricting to that hyperplane reduces rank by at most two. At least eight inputs there give a pure zero. For each, the affine row function in $b$ vanishes at $b=0$ and contributes at least $16s$ extra zeros beyond the zero-matrix allowance. This also gives $D\ge448s$. Subtract 12 per O side and 24 per E side to get $D'$.

### Combining the bounds

Odd integers satisfy $y^4\ge10y^2-9$ by factoring $(y^2-1)(y^2-9)$. Even integers satisfy $y^4\ge16y^2-48+48[4\mid y]$ by checking $0,\pm2,\pm4$ and using $(y^2-4)(y^2-12)$ for larger magnitudes. Summing yields

$$384L_4\ge C+10\cdot17636+6H-39M-9\cdot3969+48D'.$$

This proves the table. For the selected E/E pair the bound is **12,885** and the observed count is **13,144**. Sharpness is open.

## Decoder and geometry

There are $9\binom{55}2=13365$ doubles. Two distinct errors of weight at most two with the same syndrome differ by a logical since no nonidentity stabilizer is that light. Reserving the identity and all 165 singles leaves $B_2\le3930$. The selected design uses 3,874 of these syndromes for doubles. Their multiplicities $c_s$ satisfy $\sum_s\binom{c_s}2=6L_3+3L_4$. Each triple gives three shared sites and two splits of its Pauli. Each quadruple gives three unordered pair partitions.

There are [23 sampled triangular patches](scripts/search/patches.py) with one singly occupied site among 28. A group of $t$ distinct nonzero labels needs at least $\lceil\log_2(t+1)\rceil$ bits. Groups with every cross distance exceeding the target must use disjoint bits. For squared diameter 16 the checker finds incompatible groups for every patch and every singleton placement. The next triangular squared distance is 19, achieved here. Optimality for other patches or continuous coordinates remains open.
