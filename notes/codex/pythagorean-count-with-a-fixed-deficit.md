# A fixed-deficit saving for primitive Pythagorean ABC triples

For \(0<\delta<1\), let \(N_\delta(H)\) count primitive positive Pythagorean triples \(x^2+y^2=z^2\), \(H/2<z^2\le H\), with \(\operatorname{rad}(xyz)\le H^{1-\delta}\). For \(\delta>1/6\) set
\[
\eta=\min\left(\frac1{100},\frac{\delta-1/6}{3}\right).
\]
Then
\[
N_\delta(H)\ll_{\delta,\epsilon}
H^{\min(1/4-\eta,(1-\delta)/3)+\epsilon}.
\]
For any \(\delta\), the exponent \((1-\delta)/3\) follows just from radical enumeration. The strict gain for \(\delta>1/6\) uses repeated primes on all five parameter factors.

Use the primitive parametrization \(x,y=2mn,m^2-n^2\), \(z=m^2+n^2\). The four linear factors \(m,n,m-n,m+n\) and \(z\) are pairwise coprime, since \(m,n\) are coprime of opposite parity. Their product has the same radical as \(xyz\). Let \(A\) be the dyadic size of the smaller squared leg, and put \(\alpha=\log_H A\). In limiting log coordinates at most one linear factor is short, of log size \(\alpha/2-1/4\); all other linear factors have log size \(1/4\), and the hypotenuse has log size \(1/2\). The parameter region lies in an origin-based rectangle of area \(O(\sqrt A)\), after an integral shear when \(m-n\) is short.

For each factor write \(r_i\) for its log radical, \(l_i\) for its log radical excess, \(d_i\) for the log product of its repeated primes, and \(s_i\) for the log of the largest integer whose square divides it. A prime of log weight \(w\) and exponent \(e\ge2\) contributes \(w,(e-1)w,\lfloor e/2\rfloor w\) to \(d_i,l_i,s_i\), respectively. Bin these integers dyadically, along with \(A\) and the five factor sizes. There are \((1+\log H)^{O(1)}\) choices. A hypothesized failure of the claimed bound yields limiting masses and a box count exponent \(D\) at least the claimed threshold.

## Three counting inputs

1. Fixing the radical of the hypotenuse fixes its value in \(H^{o(1)}\) ways by exponent assignment. The divisor bound in the Gaussian integers then gives \(H^{o(1)}\) representations. Fixing the radicals of any two distinct linear factors likewise fixes \(m,n\) in \(H^{o(1)}\) ways. Hence \(D\le r_z\) and \(D\le r_i+r_j\) for any two linear indices. Summing over dyadic radical boxes gives \(D\le(r_z+\sum r_i)/3\le(1-\delta)/3\), since two least linear masses sum to at most half of their total.
2. For any selected repeated primes on any of the five factors, let \(d,l\) be their combined log radical and full radical excess. Fix their radical integer, assign the primes to the factors and specify their full valuations. For any fixed radical these assignments cost \(H^{o(1)}\) by the usual stars-and-bars bound. Their full powers define homogeneous congruences, at most two at a hypotenuse prime, and CRT gives primitive lattices of determinant \(H^{d+l+o(1)}\). The rectangle bound and the sum over radicals give \(D\le\max(d,\alpha/2-l)\). This also bounds a class in which each triple merely admits a selection with uniform upper bound on \(d\) and lower bound on \(l\): enumerate all allowed selections and use \(1+H^{\alpha/2-l}/d_{\rm int}\), summed over the candidate radical integers \(d_{\rm int}\).
3. For each group consisting of one linear factor and the hypotenuse, or three distinct linear factors, let \(s_g\) sum the square-divisor masses. The mixed Gaussian conic and the three-linear conic in the squarefree-kernel note both give \(D\le\max(3/4-2s_g,1/2-s_g)\). The linear cases are symmetric: any three distinct linear forms have a fixed nondegenerate linear dependence. The mixed argument works for every linear form by taking its fixed real linear combination of the Gaussian coordinates; this changes the determinant and gcd-of-minors bounds by at most fixed factors. A short linear factor can only lower the bound. [Browning–Heath-Brown, Corollary 2](https://arxiv.org/abs/math/0404456)

## Quantitative contradiction

Write \(v=1/4-\eta\) and \(\kappa=(1/4-\delta)_+\). Suppose \(D\ge v\). The radical count forces \(r_z\ge v\), every distinct pair of linear radical masses to sum to at least \(v\), and
\[
r_z+\sum_i r_i\le3/4+\kappa,
\qquad r_i\ge(4v-3/4-\kappa)/2=1/8-2\eta-\kappa/2.
\]
For the last estimate, bound each of the other three linear masses below by \(v-r_i\). The combined radical mass of any mixed group is at most \(3/8+\kappa+3\eta/2\), by subtracting the other three linear masses. The combined radical mass of any three-linear group is at most \(3/8+(3/2)\kappa+3\eta\), by subtracting \(r_z\) and the omitted linear mass. Each group's log height is at least \(1/4+\alpha/2\). Its excess therefore exceeds \(\alpha/2-v\) by at least \(1/8-(3/2)\kappa-4\eta>0\).

Applying the CRT and conic rows to each group gives
\[
1/4-\eta\le d_g\le s_g\le1/4+\eta.
\]
Summing the four three-linear inequalities shows that the average linear \(d_i\) is within \(\eta/3\) of \(1/12\). Subtracting the individual three-linear sums then gives \(|d_i-1/12|\le7\eta/3\). Choosing a linear \(d_i\) at most its average in the mixed lower bound gives \(d_z\ge1/6-4\eta/3\). A disjoint mixed group and three-linear group give \(d_{\rm tot}\le1/2+2\eta\) and \(s_{\rm tot}-d_{\rm tot}\le4\eta\).

Call an atom efficient if its exponent is at least three, and let \(u\) be the total weight of efficient atoms. Each efficient atom has weight at most \(1/12+7\eta/3\). If its exponent is at least four its weight is at most \(s_{\rm tot}-d_{\rm tot}\le4\eta\). An exponent-three atom in a linear is bounded by its \(d_i\). One on the hypotenuse is bounded by \(l_z-d_z\le(1/4+\eta)-(1/6-4\eta/3)\). The total excess beyond one unit per repeated radical prime is
\[
E=\sum_{e\ge3}(e-2)w=l_{\rm tot}-d_{\rm tot}
 \ge\alpha/2-1/4-\kappa-2\eta.
\]

* If \(u\ge33/250\), greedily select efficient atoms to reach weight \(33/250\). The selected weight is at most \(33/250+1/12+7\eta/3< v\) for \(\eta\le1/100\). Its excess is at least \(66/250>\alpha/2-v\).
* If \(u<33/250\), take all efficient atoms. If needed add linear exponent-two atoms to reach weight \(9/100\). There are enough, since the total linear repeated weight is at least \(4v/3\). On topping up, the final weight is at most \(9/100+1/12+7\eta/3 < v\). Otherwise it remains below \(33/250<v\). Its excess is \(E+d\), which is strictly above \(\alpha/2-v\) because \(d\ge9/100>\kappa+3\eta\) and \(\kappa+3\eta\le1/12\).

Both cases contradict the full-power CRT row, with uniform positive slack at fixed \(\delta\). Dyadic constants and limiting inequalities therefore cause no issue.

The proof gives a strict counting gain for \(\delta>1/6\). It gives no finiteness at a fixed \(\delta<1\), as its upper exponent stays positive.

There is an explicit limiting obstruction to deriving a strict gain for \(\delta\le1/12\) from just these three families of inequalities. In the balanced profile give each linear factor one repeated prime of log weight \(1/12\), with exponent three on exactly one linear and exponent two on the other three. Give the hypotenuse two exponent-two primes of the same weight. Fill all remaining size with exponent-one primes. The total excess is \(7/12\), so the radical has weight \(11/12\). The least two-linear radical mass is \(1/4\), and every mixed or three-linear square mass is \(1/4\). Any repeated-prime selection of radical weight less than \(1/4\) has at most two atoms and excess at most \(1/4\). This is a feasible set of size and exponent data. It gives no assertion of actual Pythagorean triples realizing them.

## Fixed-deficit gain above one eighth and a remaining norm profile

For primitive \(x^2+y^2=z^2\), \(H/2<z^2\le H\), with radical at most \(H^{1-\delta}\), let \(\delta>1/8\) and set
\[
\eta=\min(1/100,(\delta-1/8)/3),\qquad v=1/4-\eta.
\]
Then the count is \(O_{\delta,\epsilon}(H^{\min(v,(1-\delta)/3)+\epsilon})\), uniformly in the smaller squared leg. This improves the previous threshold \(\delta>1/6\). The refinement needs only the established radical, CRT and mixed/ternary conic bounds in the earlier proof. The new norm estimate eliminates the earlier profile with a cubic linear factor. A separate profile with the cube on the hypotenuse survives straightforward application of that estimate.

## Improvement over the earlier threshold

Use \(m,n,m-n,m+n,z=m^2+n^2\) and the log height \(\alpha\) of the smaller squared leg. For each factor let \(r_i\) be its radical mass, \(l_i\) its excess, \(d_i\) its repeated-prime radical mass, and \(s_i\) its maximal square-divisor-root mass. Normalize log coordinates by \(\log H\) and pass to a limiting dyadic box. Let \(D\) be its count exponent. The bounds are:

- \(D\le r_z\) and \(D\le r_i+r_j\) for each two distinct linears, by fixing their radical labels. In particular \(D\le(1-\delta)/3\).
- For any selection of full repeated prime powers from any factors, at combined radical mass \(d\) and excess \(l\), the primitive CRT lattice bound is \(D\le\max(d,\alpha/2-l)\).
- For each mixed group consisting of \(z\) and one linear, or any three-line group, the conic bound is \(D\le\max(3/4-2s_g,1/2-s_g)\).

Suppose \(D\ge v\) and put \(\kappa=(1/4-\delta)_+\). The total radical mass is at most \(3/4+\kappa\). Any three of the four linears have radical mass sum at least \(3v/2\), by adding their pair inequalities. Therefore every mixed group has radical mass at most \(3/4+\kappa-3v/2\). Now choose just **one** triple-line group, by omitting a linear of largest radical mass. The omitted linear has radical mass at least \(v/2\), and \(r_z\ge v\), so the same upper bound holds for the chosen triple. Each of these five groups has log size at least \(1/4+\alpha/2\), since at most one linear is short and its log size is \(\alpha/2-1/4\). Thus its excess exceeds \(\alpha/2-v\) by at least \(1/8-\kappa-5\eta/2>0\).

The CRT and conic inequalities give \(v\le d_g\le s_g\le1/4+\eta\) for these five groups. All four mixed inequalities show that the linear \(d_i\) differ pairwise by at most \(2\eta\). The one triple pins the average of its three \(d_i\) to \(1/12\) within \(\eta/3\). It follows that every linear \(d_i\) is within \(7\eta/3\) of \(1/12\). A mixed group with one of those three \(d_i\) no larger than their average gives \(d_z\ge1/6-4\eta/3\). The chosen triple and its disjoint mixed complement give \(d_{\rm tot}\le1/2+2\eta\), \(s_{\rm tot}-d_{\rm tot}\le4\eta\).

Call an atom efficient if it is a prime with exponent \(e\ge3\), with radical mass \(w=\log_H p\). Such an atom has mass at most \(1/12+7\eta/3\): for \(e\ge4\), its weight occurs in \(s_{\rm tot}-d_{\rm tot}\le4\eta\); for \(e=3\) on a linear, use \(d_i\); for \(e=3\) on the hypotenuse, use \(l_z-d_z\le1/12+7\eta/3\). The total excess beyond one per repeated prime is
\[
E=\sum_{e\ge3}(e-2)w=l_{\rm tot}-d_{\rm tot}
\ge \alpha/2-1/4-\kappa-2\eta .
\]
If the efficient atoms have total weight at least \(33/250\), greedily take efficient atoms to reach that value. The selected weight is at most \(33/250+1/12+7\eta/3<v\). Their excess is at least \(66/250>\alpha/2-v\), contradicting the CRT row.

Otherwise take all efficient atoms and add exponent-two linear atoms as needed to reach weight \(13/100\). There is enough weight because the linear repeated mass alone is at least \(4(1/12-7\eta/3)\ge0.24\). Each added atom has weight at most \(1/12+7\eta/3\), so the final weight is at most \(\max(33/250,13/100+1/12+7\eta/3)<v\). The excess is exactly \(E+d\), which is greater than \(\alpha/2-v\) since \(d\ge13/100>\kappa+3\eta\) and \(\kappa+3\eta\le1/8\). Again the CRT bound contradicts \(D\ge v\). All final margins are strict at fixed \(\delta\); the proof is uniform under dyadic binning.

## A surviving profile with the hypotenuse cubic

For balanced \(\alpha=1\), give each of the four linears one exponent-two prime of weight \(1/12\) and squarefree residual weight \(1/12\). Give the hypotenuse one exponent-three prime of weight \(1/12\), one exponent-two prime of weight \(1/12\), and squarefree residual weight \(1/12\). All these primes have disjoint support in the profile. The linear radical weights are each \(1/6\); the hypotenuse radical weight equals \(1/4\); hence the total radical weight is \(11/12\). All mixed and three-line square-divisor totals equal \(1/4\). Any CRT selection of repeated radical weight below \(1/4\) uses at most two atoms and has excess at most \(1/4\).

No linear has a positive cubic, fourth, or sixth root layer, so the norm row on three distinct linears gives no strict gain. On the hypotenuse equation \(m^2+n^2=W q^3\), the cubic root weight is \(1/12\) and the residual \(W\) has radical weight \(1/6\). The norm row with unit square coefficients, even using radical rather than size to count \(W\), gives exactly \(1/4\). The other identity \((m+n)^2+(m-n)^2=2z\) gives the same result. These are limiting size and valuation constraints, not a construction of a Pythagorean sequence. They show why straightforward insertion of those norm rows does not give a strict improvement for every positive \(\delta\), and leave open more coordinated norm estimates on several parameter conditions at once.
