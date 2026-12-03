# Simultaneous approximation of both conjugates of a central prime generator

Research note, 3 December 2026. Take the octic $h(c)=c^8-32c^6+160c^4-256c^2+128$ and the quartic $f(c)=c^4+(-16+8\sqrt2)c^2+16-8\sqrt2$ over $K=\mathbb Q(\sqrt2)$, so $h=f\bar f$. At a central hit $p^2\mid h(c)$ with $X<c\le2X$ and $aX^2\le p\le bX^2$, take the oriented prime generator $\pi\in\mathbb Z[\sqrt2]$ for which $\pi^2\mid f(c)$ and $|N\pi|=p$. For all sufficiently large $p$ such a generator exists by the factorization, absence of common roots modulo odd primes and principality in $K$. Write $\|v\|_\infty=\max(|v|,|\bar v|)$ for the maximum over the two embeddings. Fix any nonzero $\mu\in K$. [Generator construction and the single-direction count](abc_central_prime_generator_direction.md)

**Exclusion.** For every $\epsilon>0$ only finitely many of the above pairs admit a generator satisfying $\|c-\mu\pi\|_\infty\le C c^{1/2-\epsilon}$. The proof uses integrality and algebraic curves. For $\mu=1$ there is also a finite certificate at a lower exponent. For every $c\ge2^{21}$,
\[
 \|c-\pi\|_\infty> c^{3/7}/32.
\]
This last numerical implication holds even without a prescribed central band. [Executable PARI certificate](abc_central_generator_contact.gp)

**Count through and above square-root width.** Fix a basis $(\xi,\lambda)$ of $\mathbb Z[\sqrt2]$, choose fixed integers $A,B,D$ with $AB\ne0$, and put $\mu=A/(B\xi)$, $\pi=\xi R+\lambda S$, $k=Bc-A R-D S$. The condition $\|c-\mu\pi\|_\infty\ll X^\kappa$ is equivalent, up to fixed constants, to $|S|,|k|\ll X^\kappa$. Indeed, if $\rho=-\lambda/\xi$, then $B(c-\mu\pi)=k+(D+A\rho)S$ and $D+A\rho$ is irrational. Any prescribed $\mu\in K^\times$ is covered by choosing the basis direction $\xi$ to be a primitive integral rational multiple of $1/\mu$. For $1/2\le\kappa\le0.63$ the number of incidences in this box is
\[
 O_\epsilon\!\left(X^{(\kappa-1/2)^{2/3}+2\sqrt{\kappa-1/2}+\epsilon}\right).
\]
At width $X^{1/2}$ this gives $O_\epsilon(X^\epsilon)$. At width $X^{0.63}$ the exponent before epsilon is about $0.978$. The counting argument uses OpenAI's weighted affine determinant theorem. Both assertions restrict the location of two conjugate real coordinates. They leave the unrestricted central single-prime problem open. [Theorem 3.1, pinned source](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/build/sections/03-affine-counting.tex)

## Integral functions over the quadratic field

Write $w=\mu\pi$, $x=c-w$ and $t=1/w$. The two functions
\[
 d=f(x)t,\qquad s=f(x)t^2+f'(x)t
\]
have fixed denominators in $\mathcal O_K$ on all observations. In fact $f(c)=f(x+w)$ is divisible by $\pi^2$ in $\mathcal O_K$. Taylor expansion and $w=\mu\pi$ give the assertion at the designated prime. At other primes not dividing the fixed fractional ideal of $\mu$, $w$ is a unit. The valuations at the remaining, finitely many, fixed primes are bounded below independently of the observations once the finitely many possible $p$ there are set aside. The polynomial $f$ is monic, separable and irreducible over $K$.

For even $m=2j$ start with $s^j$. For $l=m-1,\ldots,1$ divide the current $t^l$ coefficient by $f(x)^{\lceil l/2\rceil}$, monically in $x$, and subtract the quotient times $g_l=s^{\lfloor l/2\rfloor}d^{l\bmod 2}$. The polynomial $g_l$ has precisely $t$-degree $l$ with that leading divisor. The resulting $H_m=\sum_{l=1}^m f_{m,l}(x)t^l$ has fixed denominators at the observations and
\[
 f_{m,m}=f^{m/2},\qquad f_{m,m-1}=(m/2) f'f^{m/2-1},\qquad
 \deg f_{m,l}\le 2l+1\ (l<m\text{ odd}),\quad
 \deg f_{m,l}\le2l-1\ (l<m\text{ even}).
\]
The second coefficient has degree $2m-1$, below the reduction threshold. This algebraic construction also occurs in the rational scalar chart. Here its two conjugate evaluations are integral and $x,w$ are independent coordinates over $K$. [Original triangular construction](abc_middle_quadratic_charts.md)

## Pole lemma

On any complex irreducible curve in the $(x,w)$-plane meeting $w\ne0$, at least one of $H_m,H_{m+2}$ has a pole of order $\ge m/2$. In particular pole orders are unbounded with $m$. In the following sharper alternatives we specify the branch itself.

At a finite point with $w=0$ where $s$ has a pole, $d$ has strictly smaller pole order: if $d$ has a pole then $s=(d+f')/w$ has larger pole order, and if $d$ is regular the assertion holds as well. The top $s^{m/2}$ then dominates every lower $g_l$ times a regular polynomial in $x$. Its pole order is $(m/2)$ times that of $s$. If $f(x)\ne0$ this is at least $m$. If $f(x)=0$, it is at least $m/2$.

At a pole of $x$ of order $r>0$, write $P$ for the signed pole order of $w$ so that a zero of $w$ has $P<0$. Suppose $P<2r$. Then the two leading candidates among the terms of $H_m$ have pole orders $m(2r-P)$ and $(m-1)(2r-P)+r$. Lower even terms are strictly below the first, lower odd terms strictly below the second. They can tie only at $P=r$. At a tie, leading cancellation requires $w/x=-1/(2m)$ at the level of leading terms, since the next coefficient begins $2m x^{2m-1}$. This cannot happen for both consecutive even indices. One of the two pole orders is therefore at least $m$.

If neither kind of branch exists, $w$ cannot be constant since a nonconstant $x$ then has a pole of the second kind. View the curve over $\mathbb C(w)$. The coordinate $x$ has no finite pole in $w$ and has pole order at most half that of $w$ at infinity. Its monic minimal polynomial is $G(U,w)=U^e+\sum_{i=1}^e a_i(w)U^{e-i}$ with $a_i\in\mathbb C[w]$, $\deg a_i\le\lfloor i/2\rfloor$, by elementary symmetric functions in all branches. In particular $a_1$ is constant. At every branch over $w=0$, $s$ is regular, hence $f(x+w)=O(w^2)$ by Taylor expansion. The roots of $f$ are simple, so each Puiseux branch satisfies $x=\theta-w+O(w^2)$, for some root $\theta$ of $f$. Consequently $a_1'(0)=e$, contradicting constancy. This covers constant $x$ as well. The curve $w=0$ is outside the graph.

## Finiteness below square-root width

Fix $0\le\kappa<1/2$, and suppose infinitely many pairs satisfy both archimedean inequalities $|x|,|\bar x|\ll c^\kappa$. Then $|w|,|\bar w|\asymp c$. In the infinite-dimensional $K$-span of the $H_m$, impose that every coefficient of $t^l$ vanishes for $l\le L$. These are finitely many linear equations since the coefficient degrees are at most $2l+1$ for every $m$. The span is infinite-dimensional because $H_m$ has exact $t$-degree $m$. Choose $L$ with $\kappa-(1-2\kappa)(L+1)<0$. Each fixed function in the resulting finite-codimension subspace then tends to zero at both embeddings, since every remaining term is $O(c^{\kappa-(1-2\kappa)l})$. It has a fixed denominator in $\mathcal O_K$. The norm of a nonzero algebraic integer has magnitude at least one. Thus each function vanishes at all sufficiently large observations.

Choose one nonzero constrained function and clear its $w$ denominator. Infinitely many points would lie on a single irreducible component of its zero locus meeting $w\ne0$. Indeed the pairs give distinct points $(x,w)$ since $c=x+w$ and $p=|N(w/\mu)|$. Every constrained function vanishes on that component by infinitely many common zeros. All the $H_m$ would then restrict to a finite-dimensional space of rational functions with bounded pole divisors, contrary to the lemma. This proof supplies finiteness for every fixed gap below $1/2$.

## A numerical exclusion for the identity direction

Here $\mu=1$. Both $d$ and $s$ are algebraic integers by their Taylor identities. Seek polynomials $G(x,t)$ in the subring $\mathcal O_K[x,d,s]$ with support in $x^i t^l$, $1\le l\le4$, $3i\le7l$. There are 26 monomials. Descending in $l$, require a zero remainder modulo $f^{\lceil l/2\rceil}$ for each coefficient, subtracting its polynomial quotient times $g_l$ as above. These give 24 linear equations over $K$. Rank is 24. PARI finds a basis for its two-dimensional kernel with coefficients in $\mathcal O_K$. Monic division proves membership in the integral subring. The script constructs the matrix and checks the integral coefficients and factorization exactly.

Let $c\ge2^{21}$ and $\|x\|_\infty\le c^{3/7}/32$. At each embedding $|t|\le2/c$. For every monomial at these sizes its absolute value is bounded by $2^l 32^{-i}2^{9i-21l}$, because $3i/7-l\le0$. Summing these bounds times $|a|+2|b|$ for each coefficient $a+b\sqrt2$ bounds the two kernel forms by $0.188$ and $0.528$ at both embeddings. Both algebraic integers must vanish. With their harmless factors $t$ removed, their resultant in $t$, up to a nonzero constant in $K$, is
\[
 f(x)^8\,(x-(6-3\sqrt2))(x+(6-3\sqrt2)).
\]
The first factor has no root in $K$. At the two exceptional values $Nf(x)=-2032=-2^4\cdot127$. Since $\pi\mid f(c)$ and $x=c-\pi$, $p\mid Nf(x)$, inconsistent with $p=|N\pi|\ge c^2/4$. This proves the numerical exclusion stated above. [Exact executable calculation](abc_central_generator_contact.gp)

## Counting by using both embeddings over a common $c$

Write $w'=\bar\mu\bar\pi$, $x'=c-w'$. Both $|w|,|w'|\asymp X$, $|x|,|x'|\ll X^\kappa$. For $1/2\le\kappa<1$ the coefficient estimates give
\[
 |H_m|,|\bar H_m|\ll X^{W_m},\qquad W_m=(2\kappa-1)(m-1)+\kappa.
\]
A lower odd term costs at most $(2\kappa-1)l+\kappa$ in exponent, the maximum being $l=m-1$. The top term costs $(2\kappa-1)m\le W_m$. Use as three rational integral source coordinates $c$ of weight 1 and the two components of a fixed integer multiple of $x$ of weight $\kappa$. The other two chosen pairs are the rational components of $H_m,H_{m+2}$, scaled by a fixed integer to ensure integrality. Over $\mathbb C$ the two coordinates $x,x'$ are an invertible linear change in their pair. The two conjugate functions $H_m(x,1/w)$ and $\bar H_m(x',1/w')$ are likewise linear combinations of the two rational components with the same weight. In the complex weighted Hilbert filtration these combinations count exactly like original linear coordinates of the same or greater weight. The closure of the graph has dimension three and bounded degree. Its points on $ww'\ne0$ are determined by $c,x,x'$.

We use a simple multivariate field-degree Hilbert bound. If coordinate polynomials $Z_1,\ldots,Z_h$ of filtered weights $w_1,\ldots,w_h$ are algebraically independent, and the coordinate field has degree $D$ over $\mathbb C(Z_1,\ldots,Z_h)$, then $\delta_h\le(w_1\cdots w_h/D)^{1/h}$. Choose $D$ independent restricted monomials of ordinary degree at most $D-1$ over that field by successively taking spans through each degree. A stabilized span is stable under every generator and contains 1. Multiply these $D$ monomials by all products $\prod Z_i^{a_i}$ of admissible weighted degree and count the lattice points in the weighted simplex. For fixed source and subvariety degree all relevant finite field degrees are bounded by Bézout, so the lower-order $O(T^{h-1})$ in the affine Hilbert bound is uniform. A fixed lower bound for $D$ may also be used.

Over $\mathbb C(c)$ the variables $x,x'$ are independent. In the single variable $x$, the rational function $H_m(x,1/(c-x))$ has degree exactly $2m$. It has a pole of order $m$ at $x=c$ because $f(c)\ne0$ generically. At $x=\infty$ the leading terms are $x^{2m}(c-x)^{-m}$ and $2m x^{2m-1}(c-x)^{-(m-1)}$. Their coefficient at $x^m$ is $1-2m\ne0$, and all lower terms have strictly smaller degree. There are no other poles. The conjugate function on the independent variable $x'$ has degree $2m$ as well. The product map on the two projective lines therefore has degree $(2m)^2$ over $\mathbb C(c)$ (equivalently, compose the two independent one-variable extensions). The coordinates $c,H_m,\bar H_m$ have weights $1,W_m,W_m$ and give
\[
 \delta_3\le (W_m/(2m))^{2/3}.
\]

Let $A$ be a rationally defined irreducible surface on the graph closure carrying observations. If the projection to $(x,w)$ dominates its plane, then its further graph with $H_m$ has primitive equation $w^m H_m=P(x,w)$ where $P(x,0)=f(x)^{m/2}$ is not identically zero. This equation has weighted degree at least $m+W_m$ from the monomial multiplying $H_m$. Here $x$ has weight $\kappa$ and $w=c-x$ has weight at most one. The weighted hypersurface Hilbert estimate gives $\delta_2\le\sqrt{\kappa W_m/(m+W_m)}$. The conjugate plane projection gives the same bound if it dominates. If both plane images have dimension at most one, their product contains the image of the whole graph surface. The two pairs together recover $c,x,x'$, so both images must be curves and their product equals the closure of the surface image by dimension. The identity $x+w=x'+w'$ on their product forces $c$ constant. Each fixed input has $O(1)$ eligible primes by size and $O(1)$ eligible generators per prime since the two embeddings have absolute sizes comparable to $X$ and the unit group has discrete logarithms. These surfaces satisfy the arithmetic exception in Theorem 3.1.

On an absolutely irreducible rationally defined curve, at least one plane projection $(x,w)$ or its conjugate has nonconstant image, since together they recover all source coordinates. Apply the pole lemma to that image. All branches give a pole of order at least $m$ for one of the two indices, except possibly over a finite $w=0$, $f(x)=0$. In the latter case its order is at least $m/2$. The image curve is defined over $K$ because the source curve is rationally defined and the plane projection is defined over $K$. All four conjugate quartic roots over $K$ therefore furnish four distinct points carrying poles of the same order in the same function. The total pole degree is at least $2m$ there. Pullback to the source curve can only increase the pole degree. Thus $\delta_1\le W_{m+2}/m$. Components outside the open carry no observed points. The resulting bounds are uniform in the degree-bounded varieties required by Theorem 3.1.

Put $v=2\kappa-1$. The limiting upper bounds on $\delta_1,\delta_2,\delta_3$ as even $m$ grows are $v$, $\sqrt{v/2}$ and $(v/2)^{2/3}$, respectively. For $0\le v\le1/2$ the second is greatest. Therefore the sum of running maxima has limiting upper bound $2\sqrt{v/2}+(v/2)^{2/3}$. Fix one sufficiently large $m$ for the desired epsilon before letting $X$ grow. This proves the claimed count without a summation over offsets. The affine counting theorem is the only external determinant estimate used. No formal verification or priority claim is made for this specialization.
