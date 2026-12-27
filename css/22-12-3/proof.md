# Three tight bounds for binary CSS codes on 22 qubits

[中文](proof.zh-CN.md) · [Data and checks](README.md)

Take binary CSS codes with $n\le22$, $k\ge12$ and $d\ge3$, allowing degeneracy. Let $w$ be the maximum generator weight in the chosen CSS presentation. Let $L_i$ count weight-$i$ physical Pauli operators commuting with the stabilizer but outside it, ignoring global phase. We prove

1. $w\ge10$.
2. If $w=10$, then $L_3\ge100$.
3. If $w=10$ and $L_3=100$, then $L_4\ge685$.

The [selected design](data/selected.json) attains all three. The argument below is analytic. The [checker](scripts/check.py) also verifies the finite counts independently.

## Ranks and degeneracy

Retain independent rows and call the X and Z ranks $r,s$. Each zero X column and each extra copy of a nonzero X column gives a kernel vector of weight at most two, by pairing repeats with a fixed representative. These vectors are independent. If there are $m_X$ distinct nonzero X columns, all $n-m_X$ relations have to be Z stabilizers by distance. Thus

$$2^r-1\ge m_X\ge n-s=k+r.$$

Both ranks must be at least five. Since $r+s=n-k\le10$, both equal five and $(n,k)=(22,12)$.

Both sides have at least 17 distinct nonzero columns. Suppose X has a zero or repeated column. A nonzero Z row combination then has weight at most two. A nonzero functional on five bits vanishes on only 15 nonzero labels, so $m_Z=17$. The resulting five independent relations of weight at most two span the X row space. They cover at most ten sites, contradicting $m_X\ge17$. The same argument applies with X and Z interchanged.

Every side therefore has 22 distinct nonzero labels, and a nonzero row combination has weight at least seven. Mixed stabilizers use the union of the component supports. The 22 lightest labels have total weight $5+20+7\cdot3=46$, proving the first bound.

## Triple count without enumeration

Impose $w=10$. On either side, let $D$ contain the nine omitted labels among the 31 nonzero five-bit vectors. Each coordinate occurs at least six times in $D$. Write $T$ for the number of unordered triples of distinct labels with zero XOR. The full set has 155 triples, with 15 through each point and one through each pair. Inclusion-exclusion gives

$$T(\mathrm{retained})=155-9\cdot15+\binom92-T(D)=56-T(D).$$

Nine distinct nonzero vectors span dimension at least four.

**Rank four.** In this four-dimensional span, six nonzero labels are outside $D$. Choose four independent restrictions of the coordinate functionals as coordinates on the span. Each new coordinate occurs at most twice in the six labels, giving total weight at most eight. The six lightest four-bit nonzero vectors have total weight eight. Equality forces the four unit vectors and two disjoint weight-two vectors. These are the nonzero parts of two complementary two-dimensional subspaces. They have exactly two triples. Applying inclusion-exclusion in dimension four gives $T(D)=35-6\cdot7+15-2=6$.

**Rank five.** Suppose $T(D)\ge6$. The binary dependence space on the nine columns has dimension four and minimum weight at least three. Its even subspace has dimension three because a triple is odd. If $q$ positions occur in that even subspace, summing weights yields $4q\ge7\cdot4$, hence $q\ge7$.

The eight odd words agree outside those $q$ positions. Let them have $c$ common ones there. Pick six weight-three words and call the remaining two $u,v$. Their sum is a nonzero even word, so they differ on at least four positions inside the $q$. Summing the odd weights gives

$$4q+8c=18+|u|+|v|\le18+2q+2c-4.$$

Thus $q+3c\le7$, forcing $q=7,c=0$. All four independent dependencies use only seven columns. Those columns have rank at most three and must be the entire set of seven nonzero vectors of a three-dimensional space. Each coordinate occurs there at most four times. To reach six occurrences, both remaining columns must be all ones, contradicting distinctness.

Consequently $T(D)\le6$. Each side contributes at least 50 pure logical triples. A mixed logical triple needs both components on all three sites, so it is YYY on a common triple. This proves the second bound.

## From triples to quadruples

Equality $L_3=100$ forces both omitted sets to have rank four. The retained labels consist of the 16 points outside the span and the six points described above. One nonzero functional vanishes on the span and has weight 16. Every other nonzero functional takes value one eight times outside the span and twice on each of the two planes where its restriction is nonzero. Among the 15 nonzero restrictions, six are nonzero on just one plane and nine on both. Each extends in two ways. The pure row-space distribution on either side is therefore 12 words of weight ten, 18 of weight twelve and one of weight sixteen.

Choose a uniform stabilizer of weight $j$. Write $t=66-4j$. This is the sum of its commutation signs against the 66 single-qubit errors. The product of signs averages to one if the product error commutes with every stabilizer. Otherwise the signs cancel in pairs. Since stabilizers of weights one through four are absent, expansion gives

$$
\begin{aligned}
E[t]&=0,& E[t^2]&=66,\\
E[t^3]&=6(22+L_3)=732,&
E[t^4]&=3\cdot66^2-2\cdot66+24(3L_3+L_4).
\end{aligned}
$$

The cubic terms are XYZ on one site or a logical triple on distinct sites. For the fourth moment, repeated letters must pair, giving $66+6\binom{66}2$ ordered terms. Four distinct errors can form a logical quadruple or split one letter of a logical triple into two different letters at that site. The split site has three choices.

All stabilizers have even weight, since the two components have even weight and meet evenly. Set $z=(16-j)/2=(t-2)/8$. The polynomial $P(z)=(z+2)(z+1)z(z-1)$ is nonnegative at every integer. Substitution of the moments into $4096P=(t+14)(t+6)(t-2)(t-10)$ gives

$$\sum_{g\in S} P(z_g)=8784+6(L_4-685).$$

The identity and pure stabilizers already contribute $5040+24\cdot120+36\cdot24=8784$. Writing $M_j$ for the number of mixed stabilizers of weight $j$, the remaining terms give the exact identity

$$\boxed{L_4=685+4(M_{22}+M_{12}+5M_{10}).}$$

Equality requires all mixed weights to lie in $\{14,16,18,20\}$. The size and first three moments then determine their multiplicities as 80, 457, 360 and 64. Including pure terms, the full stabilizer weight enumerator is

$$1+24x^{10}+36x^{12}+80x^{14}+459x^{16}+360x^{18}+64x^{20}.$$

The two connected designs have this same enumerator but correct different numbers of doubles. These bounds alone do not determine the decoder's performance.
