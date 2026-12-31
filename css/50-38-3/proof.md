# Bounds on check weight, logical errors and diameter for 50 qubits

[中文](proof.zh-CN.md) · [Results](README.md) · [Column enumeration](scripts/search/classes.py) · [Lattice check](scripts/search/lens.py)

## Rank and degeneracy

Consider binary CSS codes with $n\le50, k\ge38, d\ge3$. After deleting redundant rows, write $C_X,C_Z$ for the X and Z check spaces of ranks $r,s$. Coordinate unit vectors span $\mathbb F_2^n/C_Z$ of dimension $n-s=k+r$. Select a basis from their images. Their X columns must be nonzero and distinct. Otherwise one or two selected coordinates yield a Z error of zero syndrome outside $C_Z$. Hence

$$38+r\le k+r\le2^r-1.$$

Symmetry gives $r,s\ge6$. Since $r+s=n-k\le12$, this forces $r=s=6$, $n=50$, $k=38$.

A nonzero linear functional vanishes on at most 31 distinct nonzero six-bit labels. Every nontrivial pure stabilizer thus acts on at least $44-31=13$ of the basis columns. The support of a mixed stabilizer is the union of its pure supports. This excludes stabilizers of weight one or two. A zero or repeated column would therefore give a logical error of weight one or two, contradicting distance. Both matrices have 50 distinct nonzero columns, which raises the stabilizer weight bound to **19**.

## Only two types of column sets attain 22

The 50 lightest distinct nonzero six-bit labels have total weight $6+30+60+36=132$. Thus some row weighs at least **22**. Equality forces every row to weigh 22. Each side uses all 41 labels of weights one through three and nine labels of weight four.

Let $S$ be a column set, $U$ the 13 omitted nonzero labels and $V=\{63\oplus u:u\in U\}$. Each bit appears 16 times among the first 41 labels. It must appear six times among the nine selected four-subsets. It appears ten times among all 15 four-subsets and therefore four times among the omitted six. After complementation, $V$ consists of zero, the six unit vectors and the edges of a simple two-regular graph on six vertices.

The [enumeration](scripts/search/classes.py) checks $\binom{15}{6}=5005$ edge sets. Of the 70 regular graphs, 60 are six-cycles and ten are pairs of triangles. Let $T,Q$ count unordered triples and quadruples of zero XOR. Among the 63 nonzero labels each point lies in 31 triples and 620 quadruples. Each pair lies in one triple and 30 quadruples. Three distinct labels determine a unique fourth exactly when their XOR is nonzero. Inclusion-exclusion gives

$$T(S)=651-31\cdot13+\binom{13}{2}-T(U)=326-T(U),$$

$$Q(S)=9765-620\cdot13+30\binom{13}{2}-\binom{13}{3}+T(U)+Q(U)=3759+T(U)+Q(U).$$

Zero-sum triples in $U$ correspond to triples in $V$ whose XOR is 63. These must be perfect matchings. A six-cycle has two and two disjoint triangles have none. Counting pairs grouped by XOR gives the following results.

| Graph | $T(S)$ | $Q(S)$ | Labelled graphs |
|---|---:|---:|---:|
| Six-cycle | 324 | 3,773 | 60 |
| Two triangles | 326 | 3,773 | 10 |

The families $A_X,A_Z$ of zero-sum index triples yield ZZZ and XXX errors respectively. Mixed weight-three errors must be YYY on a common triple. Thus the number of nontrivial logical Pauli errors of weight three up to phase is

$$L_3=|A_X|+|A_Z|+|A_X\cap A_Z|\ge648.$$

The [selected design](data/selected.json) uses the cycle $0,1,2,3,4,5,0$ on both sides. Each contains the six unit columns and all 36 cross inner products are even. Each family has 324 triples and their intersection is empty. This attains the bound and gives exact distance three.

## At both minima there are at least 8,656 logical errors of weight four

Choose a stabilizer uniformly and write $w$ for its weight. The two pure supports and their intersection have even size, so $w$ is even. Let $\lambda,\mu$ sum the commutation signs against all 150 singles and 11,025 doubles respectively, taking commuting as positive. Then $\lambda=150-4w$. Two different letters on the same qubit multiply to the third, so $\lambda^2=150+2\lambda+2\mu$. By character orthogonality a product of signs averages to zero unless the errors have equal syndrome. All nonidentity zero-syndrome errors up to weight four are logical. With $L_4$ denoting the number of weight-four logical errors,

$$\mathbb E\lambda=\mathbb E\mu=0,\quad\mathbb E\lambda^2=150,\quad\mathbb E\lambda\mu=3L_3,\quad\mathbb E\mu^2=11025+12L_3+6L_4.$$

Each triple splits into a single and double in three ways. For ordered doubles there are three choices of shared site, two allocations of the remaining sites and two orders of the letters at the shared site. A quadruple splits into ordered doubles six ways. Substitution and expansion give

$$\mathbb E\lambda^3=4188,\qquad\mathbb E\lambda^4=113856+24L_4.$$

$$x=\frac{\lambda+10}{8}=20-\frac w2,\qquad R(x)=\frac{x(x-1)(x-2)(x-3)}{24},$$

$$H(x)=x-x(x-1)+\frac23 x(x-1)(x-2),\qquad G(x)=8R(x)+H(x).$$

$$\sum R(x)=2568+L_4,\qquad \sum H(x)=20736.$$

Arrange the 4,096 stabilizers in a $64\times64$ table indexed by X and Z coefficient vectors $a,b$. The sums above are over this table. The polynomial $R$ is nonnegative on integers. The identity has $x=20$. For the cycle, the counts of pure nonidentity stabilizers of weights 22, 24, 26 and 28 are 6, 15, 34 and 8. The [checker](scripts/check.py) verifies all 60 column sets. Subtract the identity and both pure sides to obtain

$$\sum_{\rm mix} R=2568+L_4-4845-2\cdot3116=L_4-8509,$$

$$\sum_{\rm mix} H=20736-4200-2\cdot8296=-56.$$

### Contributions by row

Fix $a\ne0$ with X weight $u$. Restrict the Z checks to the $50-u$ positions outside that support. The restricted weight $w_b$ is even by commutation, and $x_b=20-u/2-w_b/2$. Character orthogonality for distinct nonzero Z labels $z_i$ gives

$$4x_b=30-u+\sum_{i\notin\mathrm{supp}(X_a)}(-1)^{b\cdot z_i},$$

$$\sum_b x_b=16(30-u),\qquad\sum_b x_b^2=4((30-u)^2+50-u).$$

Since $w_b/2\bmod 2=\binom{w_b}{2}\bmod2$, the parity of $x_b$ has degree at most two as a function of $b$. Let $M$ count the odd values, including the column $b=0$ if odd. Let $k$ be the rank of the alternating polar form. Squaring the sign sum and grouping by the differences of the two arguments gives 64 times the sign sum on the radical with the constant term removed. The restriction to the radical is affine, so $M=32$ or $32\pm2^{5-k/2}$. Every nonzero parity function has at least 16 ones. Equality requires rank two, with support a coset of the four-dimensional radical.

$$G(x)\ge(x\bmod2),\quad G(x)\equiv(x\bmod2)\pmod{16},\quad 3G(x)\ge x(x-2).$$

These hold by inspection for integers $-5\le x\le9$. At even arguments other than 0 and 2 we have $G(x)\ge16$. If $M>0$, the sum of $G$ over nonzero columns is at least $16-(x_0\bmod 2)$. If $M=0$, the pure weight $u$ is 24 or 28. The two row moments give $\sum_{b\ne0} x_b(x_b-2)$ equal to 8 or 16 respectively. Some value must differ from 0 and 2, giving the same bound. Summing over 63 nonzero rows and subtracting the 40 odd pure values gives $\sum_{\rm mix}G\ge968$.

### Improving the row bound

The polar matrix $B_a=\sum_{i\notin\mathrm{supp}(X_a)}z_i z_i^T$ has entries affine in $a$ over the binary field. Its rank is at least four exactly when some principal submatrix of order four is nonsingular. This follows by choosing a nonzero off-diagonal entry, eliminating its two rows and columns and repeating once. Each order-four Pfaffian is the sum of the three pairing products and is at most quadratic in $a$. Row zero has 40 odd values, hence rank four. Thus the set $K$ of rows of rank at least four contains zero and is the union of the supports of these Pfaffians. It has at least 24 elements or is a 16-element linear subspace. Indeed, two different 16-element affine supports meet in at most eight points.

Every nonzero row of rank at least four has at least 24 odd values, adding at least eight over its baseline. If $|K|\ge24$, this adds at least $23\cdot8$. If $|K|=16$, at least two unit vectors lie outside it. Those rows have $u=22$, with $M=16$ or $M\ge32$ and $\sum_{b\ne0} x_b(x_b-2)=49$. When $M=16$, three times the baseline of 15 is less than 49. By the congruence modulo 16 the sum of $G$ over nonzero columns must be at least 31. This adds at least 16 in each of the two rows. Therefore

$$8(L_4-8509)-56=\sum_{\rm mix}G\ge968+15\cdot8+2\cdot16=1120,\qquad L_4\ge8656.$$

The selected count of 8,977 is 321 above this bound. Attainability is open.

## Upper bound on double recovery

Distinct doubles with equal syndrome cannot share a successful recovery since stabilizer weight is at least 19. Reserving all singles and the identity leaves at most $4096-151=3945$ syndromes. The 13 missing labels on one side paired with the 63 nonzero labels on the other give 819 syndromes. On that first side just $\binom{50}{2}-3\cdot324=253$ column pairs sum to missing labels. Both positions must contribute on that side, leaving only three nonempty choices on the other side. At least $819-3\cdot253=60$ syndromes are unavailable for doubles. Thus $B_2\le3885$.

## Ideal diameter for 25 double sites

Restrict to any 24 of the double sites. The labels remain distinct and nonzero and the following argument applies.

Suppose each squared check diameter is at most 13 on the unit triangular lattice. Two sites are far if their squared distance exceeds 13. Take the union of row supports at each site on one side. Far sites must have disjoint supports. A double site needs at least two bits, leaving room for fifteen labels or seven far doubles. Two doubles occupy at least three bits and have at most three common far doubles.

Choose two double sites at maximum separation. At least ten of the other 22 are near both. If the endpoints are far, each has at most six other far doubles. Otherwise every double is near both. By the triangle inequality the squared diameter $d_0$ among doubles is at most 52. Use translation and lattice symmetries to place the endpoints at $(0,0),(i,j)$ with $0\le j\le i\le7$. The norm squared $i^2+ij+j^2$ is at least three quarters of either squared coordinate, so the coordinate range $[-9,9]$ suffices.

The [enumeration](scripts/search/lens.py) chooses 22 sites in order in the intersection of both disks of radius $\sqrt{d_0}$. It prunes by the diameter and the two far-neighbor bounds. The eight endpoint choices required 543,100 recursive visits. None admitted a complete placement. The next possible squared distance after 13 is 16. Thus the largest check diameter on 24 double sites is at least **4**. The selected lattice indices attain this bound. The decimal coordinates add a small spacing margin. Other occupancies and continuous planar placements remain open.
