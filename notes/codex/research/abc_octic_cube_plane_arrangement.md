# A plane incidence refinement for simple prime factors

3 December 2026. In the vertical-linear case of the mixed Hilbert note, one stronger coefficient gives the cubic divisor bound $Q_3=o_{\rm prob}(c^{1.601})$, hence $S_1/c^{0.089}\to\infty$ in probability for the product of primes occurring exactly once in the octic. Here $o_{\rm prob}$ means that for each fixed positive bound on the ratio, the proportion exceeding it tends to zero. The exceptional set at either cubical endpoint in the following table admits a power saving. The incidence argument was independently checked. This refinement requires no matroid computations.

Use the notation of the mixed note in the case $r=j-1\ge3$ and $Z$ an affine $r$-plane with no two conjugate coordinate functions proportional. Its homogeneous forms $A_1,\ldots,A_8$ span a space of dimension $s\ge r$, because the $A_i$ and the additional homogenizing coordinate span $r+1$ dimensions. These forms give eight distinct points in their dual projective span. The field $K=\mathbb Q(\zeta_{32})^+$ has cyclic Galois group of order eight, which permutes the conjugate coordinates transitively. The original affine component and the linear left-coordinate change are rational in the integral basis, so passing to homogeneous left forms carries their dependence relations equivariantly. In particular the collections of collinear subsets of these eight dual points are invariant under a transitive permutation group.

There are no five collinear points. Any two subsets of five of the eight have two common points, so the Galois translates of the line through five would all be the same line. Its union of translates contains all eight points by transitivity, contradicting $s\ge3$. For the number $b$ of lines through four points, every point lies on the same number $t$ of four-point lines and $4b=8t$. Counting pairs gives $6b\le28$, hence $t\le2$. If $t=2$, eight distinct points would be pairwise intersections of four such lines, which have at most six intersections. Therefore $b\le2$.

Cut the left projective $r$-plane by a general projective plane $P$. The restriction preserves all independent triples of coordinate forms. Indeed each such triple is independent on at least one plane and therefore on a general one, with only finitely many triples to consider. Thus the eight lines $A_i|_P=0$ have no intersection of multiplicity five or more and at most two of multiplicity four. They are distinct. If $s_x$ is the multiplicity at each intersection $x$, then
$$
 \sum_x {s_x\choose2}=28,\qquad
 \sum_x(s_x-1)\ \ge\ {2\over3}\sum_x{s_x\choose2}-b\ \ge\ 50/3 .
$$
The second bound uses the elementary cases $s_x=2,3,4$. Consequently the integral sum on its left is at least 17.

The first reciprocal map of the mixed note, before cubing, has projective coordinates $\prod_{j\ne i}A_j|_P$, eight septics. At a point where $s_x$ branches meet, their common multiplicity is $s_x-1$. After blowing up that point, the leading products for the indices of branches through it restrict to products of all but one of the distinct tangent line equations. These products have no common zero on the exceptional line, so there is no further base point. The map on the blown-up plane is birational onto its surface image, by coordinatewise inversion and the original linear embedding on the torus. Its degree therefore equals the self-intersection of $7H-\sum_x(s_x-1)E_x$, namely
$$
 49-\sum_x(s_x-1)^2=\sum_x(s_x-1)-7\ \ge\ 10 .
$$
In fact the lower bound is 13. If $b=2$, the two sets of four are disjoint by $t=1$. Every other line contains at most one point of each of those two sets, so there are no other triple lines, and the degree is 15. If $b=0$, transitivity makes the number of triple lines a multiple of eight, since three times their count is divisible by eight. It is at most $\lfloor28/3\rfloor=9$, hence at most eight, giving degree at least $28-8-7=13$. Only the bound 10 is used in the arithmetic certificate.

Thus the mixed Hilbert argument may replace $e_2\ge 6k^2$ by $e_2\ge10k^2$ for every $r\ge3$. The graph retains the left block and the $k$-th-power pullback multiplies by exactly $k^2$. All other coefficients and branches are identical to the mixed note. For $k=3$, `abc_octic_cube_plane_arrangement_check.py` reproduces the following directed rational bounds, using `abc_octic_square_cubic_surface_check.py` for integer-root enclosures.

| Cube interval for $\log_X q$ | Cell width | Largest exponent |
|---|---:|---:|
| 1.601–1.603 | 0.0001 | 0.99997714 |
| 1.603–1.610 | 0.001 | 0.99988858 |
| 1.610–1.630 | 0.001 | 0.99859384 |

Together with the mixed note, all $q\ge C X^{1.601}$ with $q^3\mid h(c)$ cost $O_C(X^{0.99999})$ inputs on the shell, for fixed $C>0$. In particular the cube-free part divided by $c^{3.197}$ grows in probability. Combining with $Q_2=o_{\rm prob}(c^{3.155})$ and $|h|\le S_1 Q_2^2 Q_3$ proves the stated simple-prime exponent $8-2(3.155)-1.601=0.089$. The less numerically tight bound $Q_3=o_{\rm prob}(c^{1.61})$ uses only the last row and gives simple-prime exponent $0.08$.
