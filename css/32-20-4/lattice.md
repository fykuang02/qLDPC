# A triangular-lattice lower bound for [[32,20,4]]

[Study](README.md) · [Code bounds](proof.md) · [中文证明](lattice.zh-CN.md)

## Scope and result

Place the 32 qubits at **16 distinct sites with exactly two qubits per site**. The sites lie on a unit triangular lattice. Two qubits at the same site have the same planar coordinates. A displacement $(i,j)$ has squared length $i^2+ij+j^2$. Let $R$ be the largest planar diameter of the support of any of the twelve checks.

On each side take any basis of six weight-16 checks for the affine functions of five binary variables. Before changing bases the two column lists are $(1,x)$ and $(1,z(x))$, with $x$ running over all 32 points and $z$ a permutation. Assume CSS commutation and **no common zero-sum four-set**, as in the [code bounds](proof.md). In other words, no four distinct positions have zero column sum on both sides.

These hypotheses include the pairings $z(x)=x^3$ and $z(x)=x^5$ in $\mathbb F_{32}$ with modulus $t^5+t^2+1$. In decimal the initial labels are $32+x$ and $32+z(x)$, with the leading bit representing the constant function. The bound holds for either pairing and for every independent choice of the two check bases.

$$
\boxed{R\ge\sqrt{12}}.
$$

The result concerns the exact lattice and the stated occupancy. It does not bound arbitrary continuous placements, layouts with more than sixteen occupied sites, or codes with shared zero-sum four-sets. A decimal approximation to a lattice must be evaluated at its actual coordinates.

## 1. Two constraints on distant sites

Suppose $R<\sqrt{12}$. Join sites by a **far edge** if their distance is at least $\sqrt{12}$. No check contains qubits from both ends of such an edge. Thus, on either side, the coordinates used by the check columns at one end are disjoint from those used at the other. Here the coordinates of a column are its six check bits.

**There is no far $K_{2,2}$.** Suppose all four edges between two pairs of sites were far. Each pair of sites carries four distinct columns on either side. These have rank at least three since a binary subspace of dimension two contains at most three nonzero vectors. Disjoint coordinate supports force the ranks of the two groups to sum to at most six. Each rank is therefore three. The four columns of a group have a dependence. It must involve all four since the columns are distinct, nonzero and lie in an affine hyperplane excluding zero, which rules out an odd dependence. This holds on both sides, giving a forbidden common four-set.

**Each site has at most three far neighbors.** The two columns of a site are distinct and nonzero. Together they use at least two of the six check bits. All columns at far neighbors vanish in these bits, so they lie in a linear subspace of dimension at most four. Intersecting with the affine hyperplane containing the columns leaves at most eight points. If four far neighbors exist, their eight positions thus form a complete affine three-dimensional flat in each five-bit labeling.

We show that such a common eight-position flat is impossible. On each side translate the flat to a linear subspace and take the quotient by it. Write $p_i,q_i\in\mathbb F_2^2$ for the two quotient labels at position $i$. Every label occurs eight times on its side. The eight positions in question have $(p_i,q_i)=(0,0)$, exhausting the zero labels. The incidence counts $M_{pq}$ on the remaining three nonzero labels per side form a $3\times3$ array with row and column sums eight.

For each nonzero $p$ let $t_p=\sum_q M_{pq}q$ over the binary field. Quotient bits are affine functions of the original labels, hence lie in the respective check spaces. Commutation gives

$$
0=\sum_i p_iq_i^{\mathsf T}=\sum_{p\ne0}p\,t_p^{\mathsf T}.
$$

The three nonzero vectors of the binary plane have just one nontrivial relation, their sum. Thus the three $t_p$ are equal. Their sum is zero by the column sums, so each is zero. Within each row the three counts must therefore have the same parity. The row sum is eight, making all three even.

An even nonnegative triple of sum eight minimizes the number of unordered pairs within its entries at $(4,2,2)$ up to order. Indeed moving two units from a larger entry to a smaller one lowers the count whenever the two differ by at least four. Including the zero cell, at least

$$
\binom82+3\left(\binom42+2\binom22\right)=52
$$

unordered position pairs have identical quotient labels at both ends. For each such pair the full difference on either side is a nonzero element of the corresponding three-dimensional subspace. There are only $7^2=49$ possible paired differences. A repeated paired difference gives a common zero-sum four-set, since two distinct pairs sharing an endpoint cannot have the same difference in even one bijective labeling. This contradiction proves the degree bound.

## 2. Bounding the lattice span

For a displacement $(a,b)$ put $m=\max(|a|,|b|,|a+b|)$. Lattice symmetries bring the displacement to $a\ge b\ge0$ with $a+b=m$. Then

$$
\frac34m^2\le a^2+ab+b^2=m^2-ab\le m^2.
$$

Consequently sites are far exactly when $m\ge4$. A site and all its non-far neighbors lie in the closed lattice hexagon $m\le3$ around it.

If two sites had $m\ge5$, put them at $(0,0)$ and $(a,b)$ as above. They are far neighbors of one another. Of the other fourteen sites at most two per endpoint can be far from it. The two closed hexagons must therefore share at least ten sites. A common lattice point $(i,j)$ satisfies

$$
a-3\le i\le3,\qquad m-3\le i+j\le3.
$$

Since $a\ge3$ and $m\ge5$, this allows at most four choices of $i$ and two choices of $i+j$, hence at most eight points. This proves that each of the three coordinates $i,j,i+j$ has span at most four.

## 3. The remaining shapes

Translate the minima of $i$ and $j$ to zero and put $c=\min(i+j)$. The sites are contained in

$$
0\le i,j\le4,\qquad c\le i+j\le c+4.
$$

Here $0\le c\le4$ since some site has $i=0$. For $c=0,1,2,3,4$ the region has respectively $15,18,19,18,15$ lattice points, by summing the sizes of the diagonals. Reflection $(i,j)\mapsto(4-i,4-j)$ exchanges $c$ and $4-c$. Only two cases remain. For each of the three coordinate directions, all edges between the opposite boundary lines are far. At least one line of each pair must contain at most one occupied site to avoid a far $K_{2,2}$.

* **$c=1$.** Each opposite pair has one side of four lattice points and one of two. With just two omissions the four-point side always retains at least two sites. Each two-point side must therefore lose a point. These short sides lie on $i=4$, $j=4$ and $i+j=1$ and are pairwise disjoint. This needs at least three omissions.
* **$c=2$.** The six sides have three lattice points each. Each opposite pair requires at least two omissions on one side, giving at least six incidences of omitted points with sides. There are only three omitted points and each belongs to at most two sides. Equality forces all three omissions to be corners, with each side losing either zero or two corners. Thus consecutive corners must have the same omission status around the whole hexagon. Exactly three omitted corners are impossible.

Both cases contradict the assumed diameter. This proves the lower bound.
