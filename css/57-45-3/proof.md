# Bounds for the binary CSS code [[57,45,3]]

[中文](proof.zh-CN.md) · [Comparison](README.md) · [Independent checks](scripts/check.py)

We count physical Pauli errors up to phase. $L_i$ counts weight-$i$ errors that commute with every check and lie outside the stabilizer. The objectives here are first to minimize the maximum check weight, then to minimize $L_3$ at that weight.

## Six missing labels

Suppose $n\le57$, $k\ge45$ and $d\ge3$. Write $r,s$ for the X and Z check ranks. Choose a basis of coordinate vectors modulo the Z row space. The corresponding $n-s=k+r$ columns in an independent X check matrix must be distinct and nonzero. Otherwise one or two of those coordinates give a nontrivial logical Z of weight below three. Thus $k+r\le2^r-1$. The analogous inequality holds for $s$, so $r,s\ge6$. Since $r+s=n-k\le12$, equality forces $r=s=6$, $n=57$, $k=45$.

Each nonzero combination of independent X checks vanishes on at most 31 of these 51 labels. Its weight is at least 20. The same holds on the Z side. Thus no error of weight one or two can be a nonidentity stabilizer, so distance three forces **all 57 columns** on each side to be distinct and nonzero. This raises the minimum stabilizer weight to at least 26.

The 57 lightest distinct nonzero six-bit labels have total weight $6+30+60+60+5=161$. Six independent rows therefore require a maximum weight of at least **27**, even with redundant checks available. The [selected code](evidence/submission.json) uses all 56 labels of weights one through four and the all-ones label. This choice gives every check weight 27. The total per side is 162, one above the minimum sum.

At this cap let $U$ be the six omitted nonzero labels on a given side. Each of the six coordinates occurs in at least five members of $U$ because it occurs in 32 labels before deletion. Their sets of missing bits are consequently pairwise disjoint. They are either six singletons, or five nonempty sets and one empty set. In the second case at most one set has size two. No three members of $U$ sum to zero. This would require their missing sets to cover all six bits.

## Triple and quadruple counts

There are $63\cdot62/6=651$ zero-sum triples of distinct nonzero labels, with 31 through each point. Deleting $U$ leaves $651-6\cdot31+\binom62=480$ triples per side. Any nonzero binary component of an undetected weight-three Pauli must occupy all three sites. Thus $L_3$ is 960 plus the number of triples common to both sides, which support Y triples. The selected matching has no common triples, attaining **960** and witnessing distance exactly three.

For our particular column set the omitted labels all have weight five. For each nonzero difference $v$, the complete set has 31 unordered pairs of that difference. Deleting six points leaves 25 pairs, plus one if $v$ is omitted or if $v$ is an internal difference of two omitted points. The internal differences are the 15 distinct labels of weight two. Thus 21 differences have multiplicity 26, and the other 42 have multiplicity 25. Each zero-sum quadruple has three pairings, giving $(21\binom{26}2+42\binom{25}2)/3=6475$ pure quadruples per side.

## A lower bound on weight four at both minima

For check coefficients $a,b\in\mathbb F_2^6$, let $w$ be the union size of the two supports. Write $u=43-w$ and $\lambda=171-4w=4u-1$. The coefficient $K_i$ of $t^i$ in $(1+3t)^{57-w}(1-t)^w$ sums the commutation signs of weight-$i$ errors. Its mean over the 4096 stabilizers counts undetected errors by character orthogonality. This mean equals $L_i$ for $1\le i\le4$. Differentiation gives

$$\lambda K_i=(i+1)K_{i+1}+2iK_i+3(58-i)K_{i-1}.$$

Using $L_1=L_2=0$ and $L_3=960$, the means of $\lambda^j$ for $j=1,2,3,4$ are $0,171,6102,156501+24L_4$.

For a pure combination let $h$ count omitted labels hit by its coefficient. For a nonzero coefficient, $w=32-h$ so $u=11+h$. The six omitted labels are independent unless the five nonempty missing sets cover all six bits and there is one empty set. Indeed a nonempty even dependence would require the XOR of its distinct disjoint missing sets to vanish. An odd dependence requires their union to be all bits. The sole possible relation then involves those five labels. Across all 64 coefficients the frequencies of $h=0,\ldots,6$ are the coefficients of $(1+t)^6$ or $2(1+t)(1+10t^2+5t^4)$. Both give 12 nonidentity pure entries with $4\mid u$ and power sums of $u$ through order four, after removing the zero coefficient, of

$$(63,885,12519,178317,2557263).$$

Removing both pure sides and the identity $u=43$ from the full array gives the mixed power sums for $a,b\ne0$,

$$(3969,-789,17145,-12717,384L_4-5622351).$$

The two pure weight parities $p_X(a),p_Z(b)$ are nonzero linear forms by the same distributions. Their sum is the parity of $w$ by commutation. Hence 2048 entries have even $u$, including 1984 mixed ones. Let $D$ count entries of the full array with $4\mid u$. There are $D-24$ such mixed entries. For every integer,

$$u^4\ge10u^2-9-15[2\mid u]+24[4\mid u].$$

This follows by checking $|u|\le4$ and bounding the right side by $10u^2$ for larger values. Summation over the mixed entries yields $16L_4\ge16\cdot14916+D$.

### At least 448 multiples of four

Fix $a$ and restrict $b$ to the affine five-dimensional space $p_Z(b)=1+p_X(a)$ where $u$ is even. The function $q_a(b)=u/2\bmod 2$ is quadratic on it. For a direction in $\ker p_Z$, the Z combination restricted outside the X support has even weight by commutation. The XOR weight identity $|x+y|=|x|+|y|-2|\mathrm{supp}(x)\cap\mathrm{supp}(y)|$ shows that the second difference of $q_a$ in two directions is the parity of their overlap outside the X support. Thus the polar matrix $A(a)$ is an alternating Gram matrix in five variables, affine in $a$ because the outside mask is affine.

A binary quadratic function on $m$ bits of polar rank $2t$ has $2^{m-1}$ or $2^{m-1}\pm2^{m-t-1}$ zeros. Squaring the signed sum and grouping by differences leaves only differences in the radical, on which the residual sign is a character. This gives square zero or $2^{2m-2t}$. On five bits, ranks 0, 2 and 4 therefore give at least 0, 8 and 12 zeros. The pure count of 12 forces rank four at $a=0$, in both directions.

If $A$ never vanishes, $D\ge64\cdot8=512$. Otherwise choose $a_*$ with $A(a_*)=0$. The zero set is an affine space missing the origin, of size $m$ a power of two at most 32. Pair $a$ with $a+a_*$. Their matrices sum to $A(0)$, so their ranks sum to at least four. The $m$ pairs containing a zero matrix each contribute at least 12. The other pairs contribute at least 16 each. Hence $D\ge512-4m$, enough for $m\le16$.

If $m=32$, the zero set is a hyperplane missing the origin. Its intersection with $p_X(a)=1$ has dimension four or five. On the latter parity hyperplane the pure quadratic $u(a,0)/2\bmod 2$ has polar rank four. Restricting by at most one more dimension drops the rank by at most two. There are at least four zeros on the intersection. At each such $a$, the row function $q_a$ is affine and vanishes at $b=0$. It contributes at least 16 additional zeros beyond the zero-matrix allowance. Thus $D\ge512-128+64=448$.

Substitution gives **$L_4\ge14944$**. For the selected design the [checker](scripts/check.py) finds $D=1000$, giving $L_4\ge14979$ at this value of $D$. The observed $L_4=15190$ consists of 12,950 pure and 2,240 mixed errors. The minimum remains open.

## Recovery and layout

The 4096 syndromes include the identity and 171 distinct singles. Two different errors of weight at most two with the same syndrome differ by a logical since every nonidentity stabilizer has weight at least 26. Thus a decoder preserving single-error correction can correct at most **3924** of the $9\binom{57}2=14364$ doubles. Our decoder corrects 3,912. Let $c_s$ count all doubles with syndrome $s$, including those sharing a syndrome with a single. Then $\sum_s\binom{c_s}2=6L_3+3L_4$. A triple has three choices of shared site and two Pauli splits. A quadruple has three unordered pair partitions.

The [patch generator](scripts/search/patches.py) samples 12 triangular patches of 29 sites. Each patch has 29 choices of the singly occupied site. A set of $t$ labels needs at least $\lceil\log_2(t+1)\rceil$ bits. Groups separated by more than the target diameter must use disjoint bits. This excludes squared diameter 16 on all these patches. For squared diameter 19 the [SAT test](scripts/search/allsites.py) tries every singleton position with our selected label set on one side. It assigns distinct labels to boundary slots and forbids any common bit between far sites. Sorting the six bit profiles lexicographically removes row permutations without loss since the set is invariant under them. No assignment survives. The next triangular squared distance is 21 and is achieved here. Other column sets, patches and continuous coordinates remain open.
