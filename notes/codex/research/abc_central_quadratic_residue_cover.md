# A bounded-degree cover for small representatives of the quadratic residue

Research note, 3 December 2026. Fix $0<a<b$, $C>0$ and odd $X<c\le2X$. Let $aX^2\le p\le bX^2$ be prime with $p^2\mid h(c)$ for $h(c)=c^8-32c^6+160c^4-256c^2+128$. Write $K=\mathbb Q(\sqrt2)$,
\[
 T=c^2-8+4\sqrt2,\qquad D=80-56\sqrt2,\qquad f(c)=T^2-D,
 \qquad h(c)=f(c)\bar f(c).
\]
Take the oriented prime ideal $\mathfrak p$ of $K$ with $\mathfrak p^2\mid f(c)$. The condition below depends only on the class of $T$ in $\mathcal O_K/\mathfrak p$. The choice of a generator does not affect it. Denote the largest absolute real embedding by $\|\cdot\|_\infty$. The count concerns central hits admitting some $j\in\mathcal O_K$ with
\[
 j\equiv T\pmod{\mathfrak p},\qquad \|j\|_\infty\le C X^{1/2+\eta}.
\]
For $\eta=0$ only finitely many of these hits occur over all dyadic shells. For $0\le\eta<7/40$ their number per shell is
\[
 O_\epsilon\!\left(X^{1/4+4\eta+2(3\eta-1/2)_++\epsilon}\right).
\]
For example $\eta=1/6$ gives exponent $11/12+\epsilon$ at width $X^{2/3}$. This deduction counts a single prime-square incidence and uses the existing moving-curve and fixed-curve results. It requires no prescribed prime-generator direction and carries no formalization or priority claim. [Uniform moving-curve bound](abc_unrestricted_moving_curves.md) · [Single fixed-curve finiteness lemma](abc_middle_cyclotomic_geometry.md)

Choose a generator $\pi$ of $\mathfrak p$ such that both real embedding magnitudes are comparable to $X$, using the units of $K$ and $|N\pi|=p\asymp X^2$. Introduce the algebraic integers
\[
 s=(T-j)/\pi,\qquad q=(j^2-D)/\pi,\qquad L=(2Ds+qj)/\pi .
\]
For $q$, use $j^2\equiv T^2\equiv D\bmod\pi$. For $L$, expand $T^2-D=(j+\pi s)^2-D$ and divide by $\pi$ to see $q+2sj\equiv0\bmod\pi$. Multiply by $j$ and use $j^2\equiv D$. Moreover $q\ne0$, for $N(D)=128$ is not a rational square. Both embedding sizes of $s$ are $O(X)$, $\|q\|_\infty\ll X^{2\eta}$ and $\|L\|_\infty\ll 1+X^{3\eta-1/2}$. These bounds follow directly from the three formulas and $\eta<1/2$. Lattice counting in the two embeddings therefore gives at most $O(X^{4\eta+2(3\eta-1/2)_+})$ possible pairs $(q,L)$. In particular both coefficients range over fixed finite sets at $\eta=0$.

For fixed $q,L$, eliminate $s,\pi$ using $T=j+\pi s$, $2Ds=L\pi-qj$, $q\pi=j^2-D$. This gives the exact equation
\[
 2Dq^2T=L(j^2-D)^2-q^2j^3+3Dq^2j.
\]
Its right-hand side is a polynomial of degree four if $L\ne0$ and degree three otherwise. Simultaneously impose its conjugate on an independent variable $j'$ and set
\[
 P=\frac{(j^2-D)((j')^2-\bar D)}{q\bar q}.
\]
The observed sign choices give $p=\pm P$. Over $\mathbb C(c)$ both $j,j'$ satisfy nonzero polynomials of degree at most four, with nonzero constant leading coefficients independent of $c$. Hence the joint system maps to a set of dimension at most one in $(c,P)$. More explicitly, its fibers over $c$ have at most 16 points, so vertical surface components cannot occur either. The degrees of its closure and projection are absolutely bounded by Bézout. The system descends to $\mathbb Q$ by writing $j=u+v\sqrt2$, $j'=u-v\sqrt2$ and taking the rational components of the two equations. The signed projected curves thus have bounded degree independent of their changing coefficients.

The uniform bound for an arbitrary bounded-degree moving plane curve gives $O_\epsilon(X^{1/4+\epsilon})$ central first-power incidences on each projected curve. It applies a fortiori to the square incidences here. Summing over $(q,L)$ proves the displayed estimate. For $\eta=0$ the projections are finitely many fixed curves across all $X$. The prior single-curve finiteness lemma for central square incidences applies to each. In particular every sufficiently large hit has $\min_{j\equiv T\bmod\mathfrak p}\|j\|_\infty /\sqrt c\to\infty$ in the sense that any fixed bound admits only finitely many hits. Balanced lattice reduction alone gives representatives of size $O(X)$, leaving a gap between the covered and universal widths.

The standard-library replay verifies exact divisions defining $q,L$ and the elimination identity at all eight oriented prime-square roots for each of $p=31,97,127$. These 24 checks exercise the algebra. Their seed sizes are unrestricted. [Arithmetic replay](abc_central_quadratic_residue_cover.py)

The replay includes an exact least-representative routine. For $\pi=a+b\sqrt2$ first round the two integral-basis coordinates of $T/\pi$ to the nearest integers. Its residual $j_0$ satisfies $\|j_0\|_\infty\le (1+\sqrt2)\|\pi\|_\infty/2$. Consequently any better quotient $s$ has $\|s-T/\pi\|_\infty\le (1+\sqrt2)\|\pi\|_\infty^2/(2p)$. Enumerate both coordinates about the rounded center through integer radius $\lfloor 2(|a|+2|b|)^2/p\rfloor+2$. This includes every possible minimizer and is a constant-size search for a uniformly balanced generator. The objective at $j=u+v\sqrt2$ is $|u|+\sqrt2|v|$, compared by exact integer squares in the script.

Allowing a multiplier on the residue removes the smallness condition but adds free parameters. The lattice of $(m,j)\in\mathcal O_K^2$ with $j\equiv mT\bmod\mathfrak p$ has index $p$, hence covolume $O(p)$ in its four-dimensional real embedding. Minkowski gives a nonzero vector with both $\|m\|_\infty,\|j\|_\infty\ll X^{1/2}$. Here $m\ne0$, since any nonzero $j\in\mathfrak p$ has $|Nj|\ge p$. The new $q=(j^2-Dm^2)/\pi$ is bounded, but $m$ now has $O(X)$ possibilities and the old bound on $L$ also changes. Thus this guaranteed approximation does not extend the preceding power saving to the whole shell.

On the existing factored shell $X=2^{18}$, $X<c\le2X$, $X^2\le p<4X^2$, the separate ledger replay reconstructed the oriented residue of $\sqrt2\bmod p$ for all 7,113 first-power pairs. It enumerates every possible $j=u+v\sqrt2$ within a given bound using $u+vr\equiv T\bmod p$ and the exact inequality $|u|+\sqrt2|v|\le H$. Zero pairs passed at $H=512=\sqrt X$, and three passed at $H=4096=X^{2/3}$, with $(c,p)=(271351,152755089953),(303823,90712742657),(330693,101872534817)$. Exact evaluation showed all three had $p\parallel h(c)$. This verifies the implementation on the ledger and gives no count for lifts outside the residue window. [Full shell replay](abc_central_quadratic_residue_ledger.py)
