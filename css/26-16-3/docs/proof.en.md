# Bounds and decoding for two binary CSS [[26,16,3]] codes

[中文](../proof.md) · [Overview](../README.md) · [Data](../data) · [Integer checks](../checks)

We ignore global Pauli phase. The error $X^uZ^v$ has syndrome $(H_Xv,H_Zu)$ and weight equal to the size of the union of the two supports. Each five-bit label represents one column with the least significant bit first. Sites and rows start at zero.

## 1. Optimal maximum check weight

Let $n\le26,\ k\ge16,\ d\ge3$ in a binary CSS code. Select independent subsets of the two lists of checks. Their ranks $r,s$ satisfy $r+s=n-k$. Suppose the X matrix has $m$ distinct nonzero column labels. Take a unit vector at each zero column. In each repeated class pair every other site with one representative. The resulting $n-m$ vectors are independent, lie in $\ker H_X$ and have weight at most two. Distance forces all of them to be Z stabilizers. Hence

$$2^r-1\ge m\ge n-s=k+r.$$

This gives $r\ge5$ and likewise $s\ge5$. Consequently $n=26$, $k=16$ and $r=s=5$. Degeneracy has been allowed.

Each side contains at least 21 distinct nonzero labels. A nonzero linear functional vanishes on only 15 such labels in five dimensions. Thus any nonzero combination of rows weighs at least six. This rules out the light stabilizers implied by any zero or repeated column. All 26 columns on either side are distinct and nonzero. The 26 lightest labels cost $5+20+30+4=59$ ones. At least one row on each side weighs at least $\lceil59/5\rceil=12$. Comparing with the full set of 31 nonzero labels strengthens the minimum weight of a nonidentity stabilizer to $16-5=11$. A mixed stabilizer has the union of its two supports.

## 2. Constructions and commutation

The [official site table](../data/official/sites.csv) orders the labels left after omitting $7,27,29,30,31$. Write $P(a)=aa^\mathsf{T}$ over the binary field. The Gram matrix on all 31 labels is zero because the diagonal and off-diagonal counts are 16 and 8. Each omitted label has the form $31\oplus t$ with $t\in\{0,1,2,4,24\}$. The XOR of these five values of $t$ is 31. Expanding the five outer products gives the Gram matrix of the remaining columns,

$$P(31)+P(1)+P(2)+P(4)+P(24).$$

Copy X to Z and transpose the five pairs $(13,15),(24,25),(5,26),(18,22),(11,19)$ in Z. Each pair adds $P(a\oplus b)$ to the cross product. Their XORs are $2,1,31,4,24$, canceling all terms.

For the [alternative](../data/alternate/sites.csv), use all labels of weights one through three and add 30. Pair the columns in this order.

    X = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,24,25,26,28,30]
    Z = [5,6,2,18,22,16,30,24,12,11,20,8,19,26,9,4,3,7,21,10,28,1,13,14,17,25]

Direct summation gives $\sum_i x_i z_i^\mathsf{T}=0$, equivalently all 25 cross overlaps are even. Both constructions have all five unit columns on both sides, so the ranks are five. Distinct nonzero columns exclude nonidentity errors of weight below three with zero syndrome.

## 3. Minimum number of weight-three logical Paulis

Any pair of different nonzero labels determines one zero-sum triple. There are $\binom{31}{2}/3=155$ triples and each point lies in 15. After deleting five points, inclusion-exclusion leaves $155-5\cdot15+\binom52-t=90-t$ triples, with $t$ the number entirely deleted. In particular both sectors have distance three even without a check-weight cap.

If the maximum check weight is at most 12, each bit occurs in at least four deleted labels. Across the deletions there are at most five zero bits. A zero-sum triple requires a zero in each position. The other two deleted labels would both be 31, which is impossible. Thus $t=0$ on each side.

In a weight-three undetected Pauli, any nonzero component occupies the entire triple. There are 90 XXX and 90 ZZZ operators. The common triples contribute YYY. Every operator is below the lower bound of 11 on nonidentity stabilizer weight. The same bound ensures distinct triples or Pauli assignments represent distinct logical classes, since a product of two weighs at most six. Therefore

$$L_3=180+|T_X\cap T_Z|\ge180.$$

The [board entry](../data/official/weight3.csv) has 23 common triples. The [alternative](../data/alternate/weight3.csv) has none and achieves both bounds.

## 4. Correctable errors

At site $i$ the Z, X and Y syndromes are $(x_i,0),(0,z_i),(x_i,z_i)$. Count the distinct elements among zero, these values and pairwise sums at different sites to obtain $B$. The decoder uses minimum weight, then lexicographic support order, then X, Y, Z order. Enumeration through weight three covers all 1,024 syndromes.

| Minimum representative weight | 0 | 1 | 2 | 3 | $B$ |
|---|---:|---:|---:|---:|---:|
| [Board entry](../decoder/lookup_official.csv) | 1 | 78 | 913 | 32 | 992 |
| [Alternative](../decoder/lookup_alternate.csv) | 1 | 78 | 902 | 43 | 981 |

Two distinct errors of weight at most two differ by a Pauli of weight at most four. They cannot belong to the same stabilizer coset. Each new syndrome therefore contributes exactly one correctable double error.

Assume independent depolarization with identity probability $1-p$ and each nonidentity probability $p/3$, perfect syndrome measurement and joint minimum-weight recovery. Any residual logical action counts as block failure. There are $9\binom{26}{2}=2925$ weight-two errors. Thus

$$P_{\rm fail}(p)=\frac{2925-(B-79)}9p^2+O(p^3).$$

The coefficients are $2012/9$ and $2023/9$ respectively. The probability of an undetected logical error before recovery starts with $L_3(p/3)^3$. These probabilities measure different events.

## 5. Strict comparison

Each syndrome representative $R_\sigma$ succeeds on exactly the coset $R_\sigma\mathcal S$ of the 1,024-element stabilizer group. Count the $1024^2$ success terms by weight to obtain $A_w$ for each code. Put $\Delta_w=A_w^{\rm off}-A_w^{\rm alt}$. Expanding $1-p=(1-4p/3)+p/3$ yields

$$P_{\rm fail}^{\rm alt}-P_{\rm fail}^{\rm off}=\sum_{j=0}^{26}c_j(p/3)^j(1-4p/3)^{26-j},\quad c_j=\sum_{w=0}^j\Delta_w\binom{26-w}{j-w}.$$

The [integer coefficients](../checks/comparison.json) are positive from index 2 through 23, and zero elsewhere. The board entry has strictly lower block failure for $0<p<3/4$ under the supplied recovery tables. At the endpoints they agree.

We can also allow arbitrary tie breaking. Set $q=p/[3(1-p)]$. Divide each success probability by $(1-p)^{26}$. Identity stabilizers give a difference of $11q^2(1-q)$ in favor of the board entry. Drop its remaining nonnegative terms. For the alternative, multiplying a representative of weight $h$ by a stabilizer of weight $j$ gives weight at least $j-h$. With $m=(1,78,902,43)$ and $S_j$ the alternative's [stabilizer counts](../evidence/spectrum.json), we have for $0<q\le1/3$

$$\frac{P_{\rm fail}^{\rm alt}-P_{\rm fail}^{\rm off}}{(1-p)^{26}q^2}\ge 11(1-q)-\sum_{h=0}^3\sum_{j=11}^{26}m_h S_j q^{j-h-2}.$$

The right side decreases in $q$ and at $q=1/3$ equals $98793479500/31381059609>0$. Thus the board entry wins for $0<p\le1/2$ under any two joint minimum-weight tie rules. The [rational arithmetic check](../runs/compare.py) verifies both results.

These statements concern two particular codes and the stated noise model. No circuit-level, noisy-measurement or globally optimal geometry claim is implied.
