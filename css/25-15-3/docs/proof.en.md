# A 25-qubit CSS code with 160 weight-three logical Paulis

[Chinese appendix](../proof.md) · [spectrum](../evidence/spectrum.json) · [lookup](../decoder/lookup.csv)

The variant encodes 15 logical qubits, has distance three and uses ten independent checks of weight 11. It attains two sharp bounds for **binary CSS codes**.

- Among codes with $n\le 25$, $k\ge 15$ and $d\ge 3$, the smallest possible maximum check weight is 11.
- Under the additional constraint $w\le 11$, at least 160 weight-three Pauli errors commute with every check and act nontrivially on the logical qubits.

The variant also corrects 20 more two-qubit Pauli errors than the baseline under joint minimum-weight decoding. Section 5 proves a strict block failure advantage for every choice of minimum-weight representatives under a specified noise model. The optimality results concern check weight and the count of weight-three logical Paulis only.

## 1. Constructing the code

Ignore global Pauli phases. Identify each binary column of length five with an integer, with the least significant bit in the first row. Write $\oplus$ for XOR, $|x|$ for Hamming weight and $R$ for cyclic left rotation of five bits. Partition the 31 nonzero labels into

$$
A=\{x\in\mathbb F_2^5\mid 1\le |x|\le 3\},
\qquad D=\{15,23,27,29,30,31\}.
$$

Number the qubits from 0 to 24 in increasing order of their labels $x\in A$. At label $x$, use column $x$ in $H_X$ and column $P(x)$ in $H_Z$. Specify the variant by

$$
(P(1),P(3),P(5),P(7),P(11))=(6,2,5,14,11),
\qquad P(Rx)=R P(x).
$$

Both lists contain one representative from each of the five rotation orbits, so $P$ is a permutation. Each matrix has rank five because it contains all unit columns. Every row has weight $1+4+\binom{4}{2}=11$.

For the first row of $H_X H_Z^{\mathsf T}$, XOR the images of labels with low bit one. The five orbits, in the order above, contribute $6,3,12,26,19$. Their XOR is zero. Rotation gives the other four rows, proving commutation. Thus $k=25-5-5=15$.

The **baseline** uses the same $H_X$ and replaces $P$ by $P_0$, which swaps $(2,3),(4,6),(8,12),(16,24),(1,17)$ and fixes every other label. Before the swaps, the product $H_X H_X^{\mathsf T}$ is the identity over $\mathbb F_2$ since distinct rows overlap in four positions. Swapping a pair $a,b$ on the Z side adds $(a\oplus b)(a\oplus b)^{\mathsf T}$ to the product. The five differences are the unit columns, so the swaps cancel the identity.

For $X^uZ^v$ the syndrome is $(H_Xv^{\mathsf T},H_Zu^{\mathsf T})$. Each matrix has distinct nonzero columns, so every nonzero component of a zero-syndrome error has weight at least three. A nonzero row combination has weight at least $16-6=10$, since a nonzero linear functional takes value one on 16 of the 31 nonzero labels. The support of a stabilizer is the union of its X and Z supports. Thus no nonidentity stabilizer has weight three. Two explicit witnesses establish $d_X=d_Z=3$ for the variant.

| Pauli | Qubit indices | XOR of the relevant columns |
|---|---|---|
| XXX | 7, 17, 20 | $17\oplus 7\oplus 22=0$ in $H_Z$ |
| ZZZ | 2, 22, 23 | $3\oplus 25\oplus 26=0$ in $H_X$ |

## 2. Why check weight 11 is necessary

Take any binary CSS code in the stated parameter range, allowing degeneracy. Choose independent rows from the X and Z checks, with ranks $r,s$. Suppose the X matrix has $m$ distinct nonzero columns. Each zero column gives a unit vector in its kernel. Within each class of equal nonzero columns, pair every column except the first with the first. The resulting vectors, together with those for zero columns, are $n-m$ independent vectors of weight at most two. Each has a coordinate unique to that vector.

Distance at least three makes all these Z errors stabilizers. Consequently

$$
2^r-1\ge m\ge n-s=k+r.
$$

This forces $r\ge5$, and the same argument gives $s\ge5$. Since $n=k+r+s\le25$, necessarily $r=s=5$, $k=15$ and $n=25$.

Each matrix has at least 20 distinct nonzero columns. A nonzero linear functional vanishes on only 15 nonzero five-bit labels, so every nonzero row combination has weight at least five. A zero or repeated column on either side would force a stabilizer of weight at most two on the other. Hence each side has 25 distinct nonzero columns, and the weight bound of ten from Section 1 applies.

The lightest 25 such columns have total weight $5+2\cdot10+3\cdot10=55$. Some row therefore weighs at least 11. At $w\le11$, equality forces both column sets to be $A$ and all ten independent rows to have weight 11. For a sum of $h=1,2,3,4,5$ different rows, the weights are respectively $11,14,13,12,15$. Indeed, the deleted labels are the all-ones vector $J$ and its five neighbors $J\oplus e_i$. The corresponding functional takes value one on $6-h$ deleted labels for odd $h$ and $h$ for even $h$. Thus every nonidentity stabilizer weighs at least 11.

## 3. Counting undetectable logical errors

Let $L_j$ count weight-$j$ physical Paulis with zero syndrome outside the stabilizer group. Among 31 nonzero five-bit labels there are $31\cdot30/6=155$ unordered zero-sum triples. Every label belongs to 15 triples and each pair determines one triple. If the six deleted labels contain $t$ triples, inclusion-exclusion leaves

$$
155-6\cdot15+\binom{6}{2}-t=80-t.
$$

Each deleted label belongs to at most two triples inside the six, so $t\le4$. Every surviving triple gives a logical Pauli by the stabilizer weight bound. This also proves that the whole parameter range in Section 2 forces $d_X=d_Z=3$.

At $w\le11$ the deleted set is $D$. Two distinct elements of $D$ have XOR of weight at most two, so $t=0$. Write $T_X,T_Z$ for the two families of zero-sum triples of column **positions**. At weight three, each nonzero binary component of a zero-syndrome Pauli must occupy the entire support. Hence XXX contributes $|T_Z|$, ZZZ contributes $|T_X|$ and YYY contributes their intersection.

$$
L_3=160+|T_X\cap T_Z|\ge160.
$$

Distinct weight-three logical Paulis also have distinct logical actions, since their product has weight at most six.

To check the intersection, rotate the three labels together and take the lexicographically least sorted triple in each orbit. Every orbit has length five since a three-element set cannot be a union of five-cycles. The following table lists the XOR of the three images in each of the 16 orbits.

| Triple | Variant | Baseline | Triple | Variant | Baseline |
|---|---|---|---|---|---|
| 1, 2, 3 | 8 | 16 | 3, 5, 6 | 3 | 3 |
| 1, 4, 5 | 27 | 18 | 3, 9, 10 | 1 | 1 |
| 1, 6, 7 | 12 | 18 | 3, 13, 14 | 19 | 1 |
| 1, 10, 11 | 7 | 16 | 3, 21, 22 | 1 | 1 |
| 1, 12, 13 | 3 | 20 | 3, 25, 26 | 11 | 1 |
| 1, 18, 19 | 19 | 16 | 5, 11, 14 | 18 | 0 |
| 1, 20, 21 | 7 | 16 | 5, 19, 22 | 20 | 0 |
| 1, 24, 25 | 5 | 24 | 5, 25, 28 | 15 | 0 |

The variant has no YYY logical of weight three. It attains $L_3=160$, while the baseline has $160+3\cdot5=175$. This difference rules out equivalence under qubit permutations and single-qubit Clifford operations, which preserve Pauli weight.

For the full [spectrum](../evidence/spectrum.json), let $S_h$ count stabilizers of weight $h$. Enumerate the $32^2$ choices of five-bit row coefficients $\alpha,\beta$ and count positions where $(\alpha\cdot x,\beta\cdot P(x))\ne(0,0)$. Averaging the commutation sign over the stabilizer group selects exactly the zero-syndrome Paulis. An identity site contributes $1+3z$ and a nonidentity site contributes $1-z$, since two of the three Pauli letters anticommute there. Subtracting the stabilizers gives

$$
\sum_j L_j z^j=\frac{1}{1024}\sum_h S_h(1+3z)^{25-h}(1-z)^h-\sum_h S_hz^h.
$$

## 4. How 964 syndromes arise at weight at most two

Let $B$ count syndromes reachable by errors of weight at most two. At label $x$, the syndromes of Z, X and Y are $(x,0)$, $(0,P(x))$ and $(x,P(x))$. For $d\in D$ we have $|A\cap(A\oplus d)|=20$. Indeed, the complement $D\cup\{0\}$ meets its translate by $d$ only at $0,d$, so the count is $32-2\cdot7+2$.

First allow at most one Y. The resulting syndromes occupy four disjoint regions.

| Region | Count | Construction |
|---|---|---|
| Both axes, including the origin | 63 | At most two X or two Z errors |
| $A\times A$ | 625 | X and Z, combining to Y on the same site |
| $D\times A$ | 120 | $(d,b)$ from Y and Z exactly when $P^{-1}(b)\oplus d\in A$ |
| $A\times D$ | 120 | $(a,d)$ from Y and X exactly when $P(a)\oplus d\in A$ |

This gives 928 syndromes. For YY, form $(x\oplus y,P(x)\oplus P(y))$ for all 300 pairs $x<y$ in $A$, discard the syndromes already covered, and keep the least element of each simultaneous rotation orbit. Both codes add the representatives

$$
(15,15),\ (15,31),\ (31,15),\ (31,31).
$$

Only the variant also adds

$$
(1,29),\ (5,30),\ (15,1),\ (15,30).
$$

Each orbit has length five except the singleton $(31,31)$. Thus $B=928+36=964$ for the variant and $B_0=928+16=944$ for the baseline.

All remaining syndromes have a representative of weight three. If either coordinate is in $A$, generate that coordinate with one pure Pauli and the other with at most two. For $(a,b)\in D\times D$, each condition $x\oplus a\in A$ and $P(x)\oplus b\in A$ allows 20 of the 25 choices of $x$. Choose any common solution. Apply Y at $x$, Z at $x\oplus a$ and X at $P^{-1}(P(x)\oplus b)$.

There are 75 distinct nonzero single-qubit syndromes. The counts by minimum weight among all 1024 syndromes follow immediately. The [lookup](../decoder/lookup.csv) gives one recovery per syndrome for the variant.

| Code | Weight 0 | Weight 1 | Weight 2 | Weight 3 |
|---|---|---|---|---|
| Baseline | 1 | 75 | 868 | 80 |
| Variant | 1 | 75 | 888 | 60 |

## 5. A strict block failure bound independent of tie breaking

Assume independent depolarizing noise with probability $1-p$ of identity and $p/3$ for each of X, Y and Z. Measure the syndrome perfectly. For each syndrome $\sigma$, choose any joint minimum-weight Pauli recovery $E_\sigma$. A block fails if the residual action on the encoded space is nontrivial.

The correctable errors for $\sigma$ form the coset $E_\sigma\mathcal S$ of the stabilizer group. Two different errors of weight at most two cannot both belong to this coset, since their product would be a nonidentity stabilizer of weight at most four. Exactly $B-76$ of the $9\binom{25}{2}=2700$ weight-two errors are correctable. Thus

$$
P_{\rm fail}(p)=\frac{2776-B}{9}p^2+O(p^3).
$$

The quadratic coefficient drops from $1832/9$ to $1812/9$, a relative reduction of about 1.09%. Before recovery, the probability of an undetected logical error is $L_3(p/3)^3+O(p^4)$. Its cubic coefficient drops by 8.57%.

For $0<p\le1/2$, set $q=p/[3(1-p)]$, so $0<q\le1/3$. Since different syndromes have disjoint success sets,

$$
\frac{1-P_{\rm fail}(p)}{(1-p)^{25}}
=\sum_\sigma\sum_{g\in\mathcal S}q^{\mathrm{wt}(E_\sigma g)}.
$$

For $g=I$, the variant gains $20q^2(1-q)$ by the preceding table. Drop all positive nonidentity terms for the variant. For the baseline, a representative of weight $h$ times a stabilizer of weight $j$ has weight at least $j-h$. Let $m=(1,75,868,80)$ be the baseline representative counts. The baseline stabilizer counts $S_j^{(0)}$ for $j=11,\ldots,25$ are

$$
(10,15,20,20,2,25,70,200,300,191,110,60,0,0,0).
$$

Writing $P_{\rm fail}^{(0)}$ for baseline block failure gives

$$
\frac{P_{\rm fail}^{(0)}(p)-P_{\rm fail}(p)}{(1-p)^{25}q^2}
\ge 20(1-q)-\sum_{h=0}^{3}\sum_{j=11}^{25}
m_h S_j^{(0)}q^{j-h-2}.
$$

All powers in the sum are positive, so the right side decreases with $q$. At $q=1/3$ it equals $4455434762/1162261467>3.83$. The variant therefore has strictly lower block failure throughout $0<p\le1/2$, even if the two decoders break ties differently.

This comparison is specific to the two codes and the stated model. Separate X and Z decoders, noisy syndrome extraction and failure of an individual logical qubit require separate analyses.
