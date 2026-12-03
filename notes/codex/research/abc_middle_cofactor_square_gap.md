# A large square with cofactor close to a square

Working proof, 3 December 2026, for the octic $h(c)=c^8-32c^6+160c^4-256c^2+128$ on odd $X<c\le2X$. Let $p$ be a prime in $[aX^2,bX^2]$ for fixed $0<a<b$, and write $h(c)=m p^2$. The results concern inequalities on the **raw** cofactor $m$. No hypothesis on its squarefree part is used.

* For each fixed positive integer $q$ and each $\epsilon>0$, there are at most $O_{a,b,q,\epsilon}(X^\epsilon)$ inputs for which $|q^2m-s^2|\le qX$ for some integer $s$.
* For fixed $q$ the wider window $|q^2m-s^2|\le qX^{8/7}$ has $O_{a,b,q}(X^{0.9999})$ inputs.
* For any $1\le q\le X^{2/21}$ simultaneously, the union of the windows $|q^2m-s^2|\le qX$ has $O_{a,b}(X^{0.994})$ inputs.
* For fixed $q$, shrinking the linear window to $q c^{1-\epsilon}$ leaves only finitely many central hits. This is a pointwise statement without an explicit cutoff.

These are applications of the weighted affine determinant theorem to this sparse part of the central band. They leave the predominant range of possible cofactor gaps open. A cofactor of size comparable to $X^4$ normally lies between squares spaced by order $X^2$. [Weighted affine counting, Theorem 3.1](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/build/sections/03-affine-counting.tex) · [Independent construction of the high integral coordinates for the prime-to-input ratio](abc_middle_quadratic_charts.md)

## Two integral coordinates

Let $U=c^2$, $T=U^2-16U-48$, $D=1792U+2176$ and take $s\ge0$. The identity $T^2-h=D$ gives, for $j=qT-sp$,
$$
 |j|\ll_{a,b} q/X^2 + |q^2m-s^2|/q,\qquad
 \ell=(q^2D-j^2)/p=2sj-(q^2m-s^2)p\in\mathbb Z .
$$
For $|j|\ll X^\kappa$ and $q\le X^\tau$, $\kappa\ge1$, this gives $|\ell|\ll X^\lambda$, $\lambda=\max(2\tau,2\kappa-2)$. The case $\ell=0$ is impossible for all $c,q$: $D=128(14c^2+17)$ has 2-adic valuation seven, whereas $q^2D=j^2$ would have even valuation.

Set
$$
 A=-33024,\quad B=-3211264,\quad C=-87015424,\qquad
 R_q(J)=J^4+Aq^2J^2+Bq^3J+Cq^4 .
$$
Direct expansion gives $R_1(T)=h(c)(U^4-32U^3+160U^2+3328U-28544)$. Consequently $p^2\mid R_q(qT)$. Expansion at $j$, using $qT=j+sp$, gives $p\mid R_q(j)$ and
$$
 2j R_q(j)/p+\ell R'_q(j)\equiv0 \pmod p.
$$
Write $L=2Cq$ and $H_q(J)=-BJ^3+4CqJ^2-ABq^2J+(2AC-B^2)q^3$. The identity $2JH_q=L R'_q-2B R_q$ removes $J$ from the leading coefficient. Put $k=q^2m-s^2$, so $\ell=2sj-kp$. The Taylor congruence and $p\mid R_q(j)$ directly give
$$
 L R_q+\ell H_q p=L(R_q+spR'_q)-2BspR_q-kH_q p^2\equiv0\bmod p^2 .
$$
Thus $z_2=L R_q(j)/p^2+\ell H_q(j)/p$ is integral. This identity also holds for a composite square base, including one sharing a factor with $q$. [Lean proof of both divisibilities and the norm and carry identities](MiddleSquareCofactor.lean)

Below $t=L/p$, $d=R_q(j)t$ and $v=R_q(j)t^2+\ell H_q(j)t=Lz_2$ are both integral. The algebraic signs in these two congruences matter.

## Fixed $q$ and arbitrarily high integral coordinates

Fix an even integer $n\ge2$. Begin with $v^{n/2}$ as a polynomial in $t$, and for each $l=n-1,\ldots,1$ divide its current coefficient of $t^l$ by the **monic** $R_q^{\lceil l/2\rceil}$ as a polynomial in $j$. Subtract the quotient times $v^{\lfloor l/2\rfloor} d^{\,l\bmod 2}$. The resulting polynomial $F_n(j,t)=\sum_{l=1}^n f_l(j)t^l$ is integral at every observed point, $f_n=R_q^{n/2}$, and $\deg_j f_l\le 4\lceil l/2\rceil-1$ for $l<n$. This construction works over $\mathbb Z[\ell,j]$. Each $f_l$ is divisible by $\ell^{n-l}$ with quotient independent of $\ell$: it has that homogeneous dependence in the initial power, and each subtraction preserves it term by term. For fixed $q$, $\lambda=2\kappa-2$, so the three coordinates $(c,j,z)$ with $z=F_n(j,L/p)$ have weights
$$
 1,\quad \kappa,\quad V=\kappa+n(2\kappa-2)
$$
respectively. This remains true for $\kappa=1$ including all admissible fixed multiplicative constants.

For each $\ell\ne0$, set $P(c,j)=(q^2D(c)-j^2)/\ell$. The points lie on the graph closure
$$
 P^n z=\sum_{l=1}^n f_l(j)L^l P^{n-l}.
$$
It is absolutely irreducible. Indeed $P$ is a nondegenerate affine conic equation up to a constant and $\gcd(P,R_q(j))=1$. The defining polynomial is primitive and linear in $z$. Its highest weighted part has weight at least $V+2n\kappa$ because of the monomial $zj^{2n}$. Thus the surface Hilbert coefficient allows
$$
  \delta_2=\sqrt{\kappa V/(V+2n\kappa)}.
$$
For clarity, quotient by the leading monomial for a weighted term order. Subtracting the count of monomials shifted by this monomial from the full monomial count yields the quadratic Hilbert coefficient equal to its weight divided by $2\kappa V$. This leading coefficient and its $O(T)$ remainder are uniform for the fixed rational weights and degrees. One can equivalently count the disjoint coordinate slabs complementary to the leading monomial.

## Why the high coordinates cut every curve

Use both $z_n=F_n(j,L/P)$ and $z_{n+2}=F_{n+2}(j,L/P)$ as coordinates. Projection to the first graph preserves its function field on $P\ne0$, so adding the second coordinate preserves the surface Hilbert lower bound. On every geometrically irreducible $\mathbb Q$-defined curve meeting the observations, either the projection to $(c,j)$ is a point (at most one observed tuple), or some one of these two functions has pole divisor of degree at least $n/2$. Here is the full curve argument. It needs only an unbounded lower bound in $n$ at linear width.

Write $f(c,j)=0$ for the irreducible plane image, of degree $e$. Its function field agrees with that of the curve on the open graph. If $f$ passes through either point at infinity of the smooth conic $P=0$, a branch there has $j$ of pole order $r>0$ and $P$ of signed pole order $s<2r$. Indeed $c$ and $j$ have equal pole order and the top quadratic terms of $P$ cancel. The top term of $F_n$ has pole order $n(2r-s)$. The $t^{n-1}$ coefficient is exactly $(n/2)\ell R_q^{n/2-1}H_q$, of degree $2n-1$ and nonzero leading term, since it is of degree less than the first monic divisor. Its pole order is $n(2r-s)+(s-r)$. The bounds $\deg f_l\le2l+1$ make all earlier terms smaller than the larger of these two orders. The only possible tie is $s=r$; its leading ratio is $n$ times the same nonzero constant on this branch, so it cannot cancel for both $n$ and $n+2$. This supplies a pole of order at least $n$.

Suppose now that all intersections of $f=0$ and $P=0$ are finite. The image is not the conic itself since $P\ne0$ on observed points. At a finite zero of $P$, if $R_q(j)\ne0$ the top term immediately gives a pole of order at least $n$. If $d$ or $v$ is singular, $v$ has a pole of strictly greater order than $d$ (take pole order zero for a regular function). In fact if $d$ has a pole, $v=(L/P)(d+\ell H_q)$ has a larger one. Then the initial $v^{n/2}$ dominates all subtractions of smaller powers of $v$, and $j$ is regular, so its pole order in $F_n$ is at least $n/2$.

It remains to exclude the possibility that $d,v$ are regular at every such branch. The intersections then satisfy $R_q(j)=0$. On $P=0$ the exact identity
$$
 R_q(j)=1792^2 q^3(qT(c)-j)
$$
shows that these are the eight distinct pairs with $h(c)=0$ and $j=qT(c)$. They form one Galois orbit (the octic is irreducible); neither coordinate vanishes. All eight on $f$ have the same intersection multiplicity $k$ since $f$ is defined over $\mathbb Q$. Bézout gives $e=4k$. On the smooth projective conic, the degree-$4k$ sections $f$ and $R_q^k$ have the same zero divisor: the eight zeros of $R_q$ on the conic are simple. Hence
$$
 f=b_0R_q^k+P g,\qquad b_0\ne0,\quad\deg g\le4k-2.
$$
This follows by homogenizing with the ordinary plane degree, restricting, then dividing by the conic equation.

At a base point $(c_0,j_0)$ the two coordinates $(j,P)$ form local parameters in the plane because $c_0\ne0$. At each curve branch there, regularity of $v$ forces
$$
 j=j_0+\gamma P+O(P^2),\qquad
 \gamma=-\ell H_q(j_0)/(L R'_q(j_0))=-\ell/(2j_0).
$$
Here the estimate is in the local valuation, and remains valid for ramified Puiseux branches. In the completed plane ring, write $f$ as a unit times the product of its $k$ local Puiseux factors in $j-j_0$. At $P=0$ this is $b_0 R_q(j)^k$. The coefficient of $P$ is divisible by $(j-j_0)^{k-1}$. Upon division by $R_q(j)^{k-1}$ its value at $j_0$ is $-k b_0\gamma R'_q(j_0)=k b_0\ell H_q(j_0)/L$. Differentiating the unit contributes only a multiple of $(j-j_0)^k$. Since $f=b_0 R_q^k+P g$, this coefficient is precisely the restriction of $g$ to the conic.

Thus $g/R_q^{k-1}$ is regular on the entire affine conic and takes the displayed values at all eight base points. At either point at infinity its pole order is at most $(4k-2)-4(k-1)=2$. It is consequently the restriction of a quadratic polynomial in $c,j$: on this conic the space with these two pole bounds is the degree-two plane system modulo the conic, of dimension five. Compare the points with $c_0$ and $-c_0$ over each of the four roots $j_0$ of $R_q$. The even part of the quadratic must still give the same four values. Since $c^2$ is affine in $j^2$ on the conic, this part is a polynomial of degree at most two in $j$. It cannot agree with the cubic $k b_0\ell H_q/L$ at four distinct roots. The coefficient of $j^3$ is nonzero. This contradiction proves the assertion for every projected degree, uniformly in its coefficients.

A pole of order $N$ implies that the function-field degree over that coordinate is at least $N$. Choose $N$ affine coordinate monomials independent over that field, of ordinary degrees at most $N-1$: the spans increase strictly until they generate the full extension. Their products with successive powers of the pole coordinate establish the uniform curve Hilbert alternative of Theorem 3.1 with $\delta_1=2V_{n+2}/n$. For the wider and moving charts one can improve this to $V_{n+2}/n$: the remaining case of order only $n/2$ had $P=0,R_q=0$, and its eight conjugate points all contribute to the pole divisor of the same $F_n$. In the infinity case one point already has order $n$ for one of the two coordinates.

## Uniform exponents

**Growing $q$ up to $X^{2/21}$.** Each reduced coefficient $f_l$ is homogeneous in $(j,q)$ of degree $n+l$ after its factor $\ell^{n-l}$ is removed. In the initial expression this follows from $\deg R_q=4$ and $\deg H_q=3$. In the monic division for $g_l=v^{\lfloor l/2\rfloor}d^{\,l\bmod 2}$, every drop of one in $t$-degree drops that total degree by one and contributes one further $\ell$. Division by a homogeneous monic polynomial preserves the grading in its quotient and remainder. Let $\tau\ge0$, $\kappa\ge1$, $\kappa\ge\tau$, $\lambda=\max(2\tau,2\kappa-2)$ and $\beta=\lambda+\tau$. Since $t=O(X^{\tau-2})$, for $l<n$ and $\deg_j f_l\le2l+1$ the evaluation weight is at most
$$
 \lambda(n-l)+(n+l)\tau +(2l+1)(\kappa-\tau)+l(\tau-2)
 =\beta n+\kappa-\tau+(2\kappa-2-\lambda)l .
$$
The top term has weight at most $(2\kappa-2+\tau)n$. Hence we may use $V_n=\beta n+\kappa-\tau$ in the surface and curve bounds. At fixed $q$ and $\kappa=1$, $V_n=1$, $\delta_2=1/\sqrt{1+2n}$ and $\delta_1\le 2/n$, giving $O(X^\epsilon)$ by taking $n$ large before $X$ varies. In general use $\delta_2=\sqrt{\kappa V_n/(V_n+2n\kappa)}$ and $\delta_1=V_{n+2}/n$. Summing over $q,\ell$ costs $X^\beta$. For $\kappa=1,\tau=2/21$ the limit of the full exponent is $2/7+1/\sqrt2$. At $n=10000$ it is below $0.992920$, so the number of inputs with $|q^2m-s^2|\le qX$ for **any** $q\le X^{2/21}$ is $O(X^{0.994})$. All degree bounds are fixed before $X$ varies. For fixed $q$ and $\kappa=8/7$, the limit is $2/7+2\sqrt{8/63}$ and $n=10000$ gives an exponent below $0.998538$. [Symbolic and rational-arithmetic checks](abc_middle_cofactor_gap_check.py)

**Pointwise exclusion at sublinear width.** For each fixed $a,b,q,\epsilon>0$ (with $q$ integral), only finitely many central hits satisfy $|q^2m-s^2|\le q c^{1-\epsilon}$. It suffices to take $0<\epsilon<1$. For these inputs $|j|\ll c^{1-\epsilon}$, so $\ell$ ranges over a fixed finite set excluding zero at sufficiently large $c$. Fix $\ell$. For $l$ larger than a fixed $l_0(\epsilon)$ the $t^l$ term of every fixed $F_n$ tends to zero, since its magnitude is bounded by $O_n(c^{(2l+1)(1-\epsilon)-2l})$. The same applies to the top term for sufficiently large $n$. Simultaneously cancel the polynomials $f_l(j)$ for all $1\le l\le l_0$ in a nonzero rational combination of the infinitely many even-order $F_n$ (each such coefficient space has dimension $\le2l+2$). The resulting function is nonzero by its highest $t$-degree and remains nonzero after $t=L/P(c,j)$, since $j,P(c,j)$ are algebraically independent. Clearing constant denominators gives an integer tending to zero. The relevant $(c,j,p)$ therefore lie on finitely many fixed curves.

For completeness, on any such curve include $c,p$ and $w=h(c)/p^2$ as affine coordinates before taking the normalization. The intersection with $p\ne0$ has dimension at most one. Non-rational components contribute finitely many rational points via their conjugate intersections. If infinitely many integral points had $c\to\infty$ and $a'c^2\le p\le b'c^2$, Siegel's theorem would force genus zero with at most two geometric points at infinity. Two rational punctures give only finitely many integral points: on the rational normalization choose a coordinate with its simple zero and pole at these punctures. Both it and its reciprocal are integral over the affine coordinate ring, and hence have bounded denominators on rational integral inputs by their fixed monic equations. The remaining possibilities are one puncture or two conjugate punctures. For either, at each puncture $c,p$ have poles of respective orders $r,2r$: the ratio of pole orders follows on a branch approached by the unbounded real points, and conjugation preserves the orders. All zeros of $p$ are then finite. At each zero of order $e$, separability of $h$ and regularity of $w$ imply $\operatorname{ord}(dc)\ge 2e-1\ge e$. On the genus-zero completion the total zero order of $dc$ is $r-1$ (one puncture) or $2r$ (two). The finite zeros of $p$ have total order $2r$ or $4r$, a contradiction. This finiteness proof does not compute the last possible input. [Siegel's theorem, Das–Turchet, Theorem 3.8](https://www.researchgate.net/publication/314582586_Invitation_to_integral_and_rational_points_on_curves_and_surfaces)

The adjacent verifier checks the octic and Bezout identities symbolically, the readout recurrence up to degree ten in small specializations, homogeneity at symbolic $q$ in degree four and the displayed large-degree exponents with rational outward rounding. It does not prove the determinant theorem, Siegel's theorem, or the general normalization arguments.
