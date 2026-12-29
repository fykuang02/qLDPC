# A conditional optimum for correcting two errors

[Study](README.md) · [Analytic bounds](proof.md) · [中文](lifting.zh-CN.md) · [Enumeration](scripts/search/enumerate_css.py)

**Result.** In the binary CSS class of the [analytic proof](proof.md), fix the minimum number of weight-four logical Paulis, equivalently $I=9$ common zero-sum four-sets. With perfect syndrome readout, at most **2,684 of the 3,402** weight-two Pauli errors can be corrected. The bound is attained. This is a finite computational proof conditional on $I=9$. It leaves open the optimum if the weight-four constraint is relaxed.

## 1. Why count distinct YY syndromes?

Write the X and Z columns at position $i$ as $(1,x_i)$ and $(1,z_i)$, with five-bit labels. Each side has the same set of labels after independent coordinate choices. The high three bits give a nonzero quotient label and the low two bits give the position within a four-point plane. Bits are read as binary vectors, and addition is XOR.

Each nonzero five-bit difference occurs on either side because two translates of a 28-point set in a 32-point space must intersect. Thus XX and ZZ each reach 31 syndromes. XZ, XY and YZ each reach $28\cdot27$ syndromes because the two sites can be recovered in order. For instance, an X at $i$ and Y at $j$ give $x_j$ and $z_i+z_j$, so $j$ is known first and then $i$. The two constant check bits and whether either syndrome component vanishes distinguish the six types.

Let $D$ count the distinct pairs $(x_i+x_j,z_i+z_j)$ with $i<j$. These are exactly the YY syndromes. No double shares a syndrome with a lighter error by the distance and the stabilizer weights. Two distinct doubles sharing a syndrome differ by a logical operator since their product has weight at most four and cannot be a nonidentity stabilizer. A minimum-weight recovery therefore achieves the maximum

$$
B_2=2\cdot31+3\cdot28\cdot27+D=2330+D.
$$

For multiplicities $m_s$ of the YY syndromes, we have

$$
\sum_s m_s=378,\qquad \sum_s\binom{m_s}{2}=3I=27.
$$

Two colliding pairs must be disjoint and their union is a common four-set. Each such set has three pairings. These identities allow different values of $D$ when a syndrome occurs more than twice. We show $D\le354$ by exhausting the permitted label assignments.

## 2. Reducing to 15 quotient tables

Let $P=\mathbb F_2^3\setminus\{0\}$ and write $x=(p,a)$ and $z=(q,b)$ with $p,q\in P$ and $a,b\in\mathbb F_2^2$. By the equality conditions in the [analytic proof](proof.md), no pair $(p,q)$ occurs twice at $I=9$. Record occupied pairs by a binary $7\times7$ matrix $M$. Each row and column has four ones.

Take $r(p)=\sum_{q:M_{pq}=1}q$ in binary arithmetic. We have $\sum_p r(p)=0$ by the column degrees and $\sum_p p\,r(p)^\mathsf T=0$ by commutation. In the seven coordinates indexed by $p$, the three coordinate functions of $p$ span the orthogonal complement of the constant function and the three coordinates together. Indeed, each coordinate has weight four, two different coordinates overlap twice and the four functions are independent. Consequently $r(p)=Kp$ for a binary linear map $K$.

Independent changes of the two quotient bases put $K$ in diagonal form with its first $k$ diagonal entries equal to one, in order from the low bit, where $k$ is its rank. The four neighbors of $p$ determine a unique normal $v(p)\in P$.

* If $Kp=0$, the three omitted neighbors sum to zero and are the nonzero points on a binary plane. The neighbors are all $q$ with $v(p)\cdot q=1$.
* If $Kp\ne0$, then $Kp$ belongs to the row. Otherwise the three omitted neighbors would sum to one of their own members, forcing the other two to coincide. The other three neighbors sum to zero. Thus the row consists of $Kp$ and the three nonzero points with $v(p)\cdot q=0$, with $v(p)\cdot Kp=1$.

To see that $v$ is a permutation, fix $w\in P$ and take the ordinary integer sum $d_p(w)=\sum_q M_{pq}(-1)^{w\cdot q}$. The two row descriptions give

$$
d_p(w)=
\begin{cases}
-4[w=v(p)] & Kp=0,\\
-2[w\cdot Kp=1]+4[w=v(p)] & Kp\ne0 .
\end{cases}
$$

Here brackets denote indicators. The column degrees give $\sum_p d_p(w)=-4$. If $K^\mathsf T w=0$, only a row with $Kp=0$ can have $v(p)=w$, and the sum requires exactly one. There are as many such rows as nonzero elements of $\ker K^\mathsf T$, so all these rows are accounted for. For every other $w$, four rows have $w\cdot Kp=1$ and the sum again requires exactly one occurrence of $w$. Conversely these permutation conditions give the required column degrees by inversion of the character sums.

For each rank the enumeration loops over the $7!$ permutations, keeping those with $v(p)\in\ker K^\mathsf T$ when $Kp=0$ and $v(p)\cdot Kp=1$ otherwise. For invertible $A,B$ with $BK=KA$, the change $(p,q)\mapsto(Ap,Bq)$ sends $v$ to $v'(Ap)=B^{-\mathsf T}v(p)$. The program marks this entire orbit when it first sees a valid permutation. It keeps the two sides ordered. The ranks $0,1,2,3$ give respectively **4, 3, 4, 4** representatives. No change here affects coincidence of pair differences.

## 3. Exhausting the two low bits

Each table indexes 28 physical positions. For one side, a single low bit is a binary word $f$ with exactly two ones in each of its seven fibers. The two low bits together must assign the four distinct labels in every fiber.

Adding an affine function of the quotient to $f$ is an invertible change of check basis and preserves equality of pair differences. The quotient points $1,2,3,4$ form an affine basis. Hence there is a unique such addition setting the first entry of each of those four fibers to one. In each fiber choose one of the three two-element subsets containing its first entry. Optionally complement each of the last three fibers. This gives exactly $3^7\,2^3=17,496$ normalized words per side before filtering.

The [analytic proof](proof.md) uses $H$ for half the joint character sum, $S$ for the seven nonzero quotient characters and $T$ for the other 24 nonzero characters on either side. For a binary word $c$, the half sum of its signs is $14-\operatorname{wt}(c)$. Let $h$ range over the 64 words $u\cdot p+v\cdot q$ with $u,v\in\mathbb F_2^3$, including the zero word. The equality conditions give two tests.

1. For a single low-bit word $f$ on either side, require $\operatorname{wt}(f+h)\in\{10,14,18\}$ for every $h$. This covers the $T,S$ and $S,T$ entries and the corresponding zero margins.
2. For low-bit words $f,g$ on opposite sides, require $\operatorname{wt}(f+g+h)\in\{8,12,16,20\}$ for every $h$. This covers the $T,T$ entries.

In each fiber the three nonconstant linear forms on two low bits are balanced. If the first two normalized words are $f_1,f_2$, the third normalized word is $\mathbf1+f_1+f_2$ because the first entries must all be one in fibers $1,2,3,4$. Conversely, if all three are balanced, then the two two-element supports intersect in exactly one position per fiber. Thus $(f_1,f_2)$ takes all four values there. The complement in the third word does not change either weight test. An unordered triple suffices because any two members determine the same labeling up to an invertible affine change of the low bits.

Keep every triple passing the first test, then every pair of triples passing the second test on all nine cross pairs. These tests also enforce commutation. The quotient rows commute by the formula for $K$, low-bit rows have weight 14 and quotient coordinate rows have weight 16. The tested weights of their sums imply even intersections by $2|U\cap V|=|U|+|V|-|U\mathbin{\triangle}V|$. The constant rows commute by even weights. The program independently checks the 27 colliding pair-of-pairs count on each retained assignment.

## 4. Reproduction and counts

Run the [enumeration](scripts/search/enumerate_css.py) from this study directory with Python and NumPy 2 or newer. Leave assertions enabled.

~~~sh
python -B scripts/search/enumerate_css.py
~~~

The permutation column lists $v(1)$ through $v(7)$ as binary-vector labels in decimal. Each count is the number of normalized pairs of triples for that representative and that value of $D$. The count of assignments need not equal the number of inequivalent codes.

| Rank | Permutation | 351 | 352 | 353 | 354 |
|---|---|---|---|---|---|
| 0 | 1234567 | 6608 | 840 | 0 | 56 |
| 0 | 1234576 | 6272 | 1824 | 216 | 48 |
| 0 | 1234675 | 8172 | 2652 | 336 | 36 |
| 0 | 1243675 | 8085 | 3192 | 252 | 0 |
| 1 | 1234567 | 6272 | 1824 | 216 | 48 |
| 1 | 1234765 | 6056 | 2224 | 128 | 0 |
| 1 | 1254763 | 5812 | 1836 | 204 | 0 |
| 2 | 1254376 | 3668 | 1497 | 135 | 19 |
| 2 | 1254736 | 5556 | 2151 | 186 | 27 |
| 2 | 1324576 | 5812 | 1836 | 204 | 0 |
| 2 | 1364572 | 8172 | 2652 | 336 | 36 |
| 3 | 1254637 | 3418 | 1440 | 186 | 6 |
| 3 | 1256437 | 3129 | 1323 | 70 | 7 |
| 3 | 1257634 | 3668 | 1497 | 135 | 19 |
| 3 | 1367452 | 8085 | 3192 | 252 | 0 |
| **Total** | | **88,785** | **29,980** | **2,856** | **302** |

Of the **121,923** assignments, 302 attain $D=354$ and none exceeds it. This gives $B_2=2330+354=2684$ at the optimum under $I=9$. The enumeration uses integer operations and has no random search or geometry constraint.
