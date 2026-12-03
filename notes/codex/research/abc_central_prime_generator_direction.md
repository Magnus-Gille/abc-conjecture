# Single central square factors in a fixed prime-generator direction

Research note, 3 December 2026. Put $h(c)=c^8-32c^6+160c^4-256c^2+128$ and fix $0<a<b$. We count odd inputs $X<c\le2X$ and rational primes $aX^2\le p\le bX^2$ with $p^2\mid h(c)$. This requires only one prime square on the input. The angular coordinate below belongs to the generator of the prime ideal over $p$ in $K=\mathbb Q(\sqrt2)$. It is different from the quadratic chart for the scalar ratio $p/c^2$. No restriction on that ratio beyond the original shell bounds is needed. [Previous quadratic chart](abc_middle_quadratic_charts.md)

Write
\[
 f(c)=c^4+(-16+8\sqrt2)c^2+16-8\sqrt2,
 \qquad h(c)=f(c)\bar f(c).
\]
Fix a $\mathbb Z$-basis $(\xi,\lambda)$ of $\mathbb Z[\sqrt2]$. Every primitive rational direction is represented by some such $\xi$. Apart from finitely many primes, exactly one prime ideal $\mathfrak p\mid p$ satisfies $\mathfrak p^2\mid f(c)$ at each incidence. Indeed the two factors have difference $16\sqrt2(c^2-1)$ and at $c^2=1$ the rational part of $f$ equals $1$. A root of $h$ at a large prime splits completely in its cyclic octic splitting field, so the two primes above $p$ are distinct. The ring of integers of $K$ is norm-Euclidean. A generator of $\mathfrak p$ has the form $\pi=\xi R+\lambda S$, $R,S\in\mathbb Z$. The strip asks whether such a generator exists with $|S|\le C X^\eta$. For $\eta<1$, $|R|\asymp X$ follows from $|N\pi|=p\asymp X^2$ and $N\xi\ne0$. At $S=0$, $p=|N\xi| R^2$ gives no large primes. Constants can depend on the fixed basis, shell and width constants.

**Proposition (subject to the cited affine determinant theorem).** For $0\le\eta\le1/5$ the number of these incidences is
\[
 O_\epsilon\bigl(X^{\eta+2\sqrt{\eta/(1+\eta)}+\epsilon}\bigr).
\]
A fixed nonzero offset $S$ in particular gives $O_\epsilon(X^\epsilon)$. Width $X^{0.19}$ gives a power saving. This controls a shrinking set of directions. No estimate for its complement follows. The application and auxiliary curve argument here are handwritten. [OpenAI, affine counting theorem 3.1, pinned source](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/build/sections/03-affine-counting.tex)

## Integral coordinates

Let $\rho=-\lambda/\xi$, $\sigma=\bar\rho$, $q(t)=(t-\rho)(t-\sigma)$ and $t=R/S$. The two roots are distinct because the basis is rationally independent. For a fixed even $m=2k\ge2$ construct a rational polynomial
\[
 F_m(c,t)=\sum_{j=0}^{m-1} q(t)^j U_j(c,t),\qquad \deg_t U_j\le1.
\]
First take $U_0$ to have values $f(c)^k$ and $\bar f(c)^k$ at $\rho,\sigma$. For $j=1,\ldots,m-1$, let $b_j(c)$ denote the coefficient of $z^j$ in the partial sum at $t=\rho+z$. At $\rho$ prescribe $U_j$ to be the remainder of $-b_j(c)/q'(\rho)^j$ modulo $f(c)^{\lceil(m-j)/2\rceil}$, using monic division in $c$. Give $U_j$ the conjugate value at $\sigma$ and interpolate linearly. This makes the Taylor coefficient of order $l<m$ at $\rho$ divisible by $f^{\lceil(m-l)/2\rceil}$, and at $\sigma$ by the conjugate power. All coefficients are rational in the full polynomial, which is even in $c$.

At the ideal $\mathfrak p$, after excluding the fixed primes of the basis and of the construction, $v(t-\rho)\ge1$ and $v(f(c))\ge2$. Here $p\nmid S$ since $|S|<p$. Each Taylor term of order $l<m$ has valuation at least $l+2\lceil(m-l)/2\rceil\ge m$. The tail satisfies the same bound. Choose a fixed positive integer $L_m$ clearing the coefficients of $F_m$. Since $\deg_t F_m\le2m-1$, $L_m S^{2m}F_m(c,R/S)$ is an integer and is divisible by $p^m$. Thus an integral graph coordinate is
\[
 Y_m=\frac{L_m S^{2m}F_m(c,R/S)}{(N\pi)^m}
     =\frac{L_m}{(N\xi)^m}\frac{F_m(c,t)}{q(t)^m}.
\]

The $c^{2m}$ coefficient of $U_0$ is one. Write $O_m(c)$ for its coefficient of $t$. This has degree $2m-2$ with leading coefficient $16 k\sqrt2/(\rho-\sigma)$, since the monic quartics differ first in degree two. In particular
\[
 U_1(c,t)=-O_m(c)\,(2t-\rho-\sigma)/(\rho-\sigma)^2.
\]
For $j=1$ no reduction changes that formula because the modulus has degree $2m$. In general, monic remainder and even parity give $\deg_c U_j\le 2m-2j$ for odd $j\ge1$ and $\deg_c U_j\le 2m-2j-2$ for even $j\ge2$. Consequently $\deg_{c,t}F_m\le2m+1$. In the strip, $|q(t)|\asymp (X/|S|)^2$. A term $c^i t^j/q(t)^m$ costs $O(X^{i+j-2m}|S|^{2m-j})$. The powers of $t$ are below $2m$, so the bound $|Y_m|\ll X^{W_m}$, $W_m=1+2m\eta$, is uniform in $S$.

## Poles on every relevant curve

Fix $S\ne0$. In the graph on $q(R/S)\ne0$, adjoining $Y_m,Y_{m+2}$ does not change the function field of any plane curve. Work on the normalized projective curve of an absolutely irreducible plane curve defined over $\mathbb Q$, with both $c,t$ nonconstant. We claim one of the two graph coordinates has total pole degree at least $2m$.

* At a pole of $c$ with $t$ finite, the monic term $c^{2m}$ dominates the numerator. Division by $q(t)^m$ does not lower its pole order. At a finite point with $t=\rho$, $f(c)\ne0$, the numerator is nonzero, giving pole order $m e$ with $e=\operatorname{ord}(t-\rho)$. Its conjugate over $t=\sigma$ gives at least $2m$ in total.
* At a finite point $t=\rho$, $c=\theta$ a root of $f$, put $C=\operatorname{ord}(c-\theta)$ and $e=\operatorname{ord}(t-\rho)$. If $C<2e$, simplicity of the root gives the zeroth Taylor term order $k C$. Every higher term has strictly greater order by the preceding Taylor divisibilities, including the tail of order $m$ and higher. Thus $Y_m$ has pole order $me-kC\ge m/2$. The eight distinct conjugates of $\theta$ are roots of the irreducible octic, hence there are eight distinct conjugate pole points on this rationally defined curve. The same applies with the two quadratic conjugates exchanged.
* At infinity in $t$, write $R_0>0$ for its pole order. If $c$ has pole order $C>R_0$, the two largest candidate terms in $F_m$ are $c^{2m}$ and $b_k c^{2m-2}t^3$ with $b_k=-32k\sqrt2/(\rho-\sigma)^3\ne0$. All other terms are strictly below their maximum. For odd $j\ge3$ use the bound $(2m-2j)C+(2j+1)R_0$ and $C>R_0$. For even $j\ge2$ the bound is smaller still. The two displayed terms can tie only at $2C=3R_0$. Simultaneous cancellation for $m$ and $m+2$ at that branch would require two different values of the leading ratio $c^2/t^3$, since $b_k$ is nonzero and proportional to $k$. At one of these indices the pole of $Y$ has order at least $2m(C-R_0)\ge2m$.

If none of these alternatives occurs, $c$ has no finite pole in $t$ and its poles at infinity have order at most the corresponding pole orders of $t$. The monic minimal polynomial of $c$ over $\mathbb Q(t)$ therefore takes the form $G(U,t)=U^d+\sum_{i=1}^d a_i(t)U^{d-i}$ with $a_i\in\mathbb Q[t]$, $\deg a_i\le i$. This follows by the valuation bounds on the elementary symmetric polynomials of all branches. At $t=\rho$ every branch is finite and satisfies $c=\theta+O((t-\rho)^2)$ for some root of $f$. As $f$ is irreducible of degree four over $K$ (the octic is irreducible over $\mathbb Q$ and factors into these two quartics there), the monic specialization is $G(U,\rho)=f(U)^{d/4}$, in particular $4\mid d$. Taking elementary symmetric polynomials in the Puiseux branches gives $a_i'(\rho)=0$ for each $i$, and likewise at $\sigma$. The polynomial $a_2$ has degree at most two and is therefore constant. But its values must be $(d/4)(-16+8\sqrt2)$ and $(d/4)(-16-8\sqrt2)$, which differ. This contradiction proves the claim.

## Affine determinant estimate

For each offset the surface in $c,R,Y_m,Y_{m+2}$ is an open graph over the plane with bounded closure degree for fixed $m$, uniformly in $S$. Use weights $(1,1,W_m,W_{m+2})$ in scale $X$. Its projection to $c,R,Y_m$ is an irreducible hypersurface of weighted degree at least $2m+W_m$ from the $R^{2m}Y_m$ term: denominator and numerator are relatively prime, since the latter equals a nonzero polynomial in $c$ at both roots of $q$. The weighted hypersurface Hilbert estimate gives
\[
 \delta_2\le\sqrt{\frac{W_m}{2m+W_m}}.
\]
The pole degree bound gives $\delta_1\le W_{m+2}/(2m)$. Indeed for the chosen coordinate the degree of the function field over the rational function field in that coordinate equals its pole degree. Independent coordinate monomials over the latter field, multiplied by successive powers of the chosen coordinate, give the weighted Hilbert lower bound. The lower-order errors are uniform in $S$ by the bounded degrees. Cases of constant $c$ or $R$ cost $O(1)$ arithmetic observations each. For fixed $c$, the central prime factors of $h(c)$ are bounded in number, and $N(\xi R+\lambda S)=\pm p$ gives at most four choices of $R$ per prime. Fixed $R$ determines $p$ and each of the at most eight simple roots modulo $p^2$ has at most one representative in the shell. These observations also justify the arithmetic exception for zero-dimensional or special components in Theorem 3.1.

The theorem now supplies exponent $\delta_2+\max(\delta_2,\delta_1)+\epsilon$ per offset, uniformly in the changing coefficients. As even $m$ increases the two parameters tend to $\sqrt{\eta/(1+\eta)}$ and $\eta$ respectively. Throughout the claimed range, the former dominates the latter. Choose one even $m$ depending on the prescribed epsilon before taking $X$ large. Summing over the $O(X^\eta)$ offsets proves the proposition. Constants in all box bounds can be absorbed into an arbitrarily small exponent.

## A finite subfamily

Fix $S\ne0$, a real algebraic $\alpha$, and $\gamma>0$. There are finitely many of the above pairs with $|c-\alpha R|\le C X^{1-\gamma}$ over all dyadic shells. To see this, write $z=c/t$. Here $|t|\asymp X$ and $z=S\alpha+O(X^{-\gamma})$. On bounded $z$, substitution $c=tz$ gives $Y_m=t L_m(z)+O(1)$ uniformly, for a rational polynomial $L_m$ of degree exactly $2m-2$. Its highest coefficient comes from $b_k c^{2m-2}t^3$. All other terms of total degree $2m+1$ have lower $c$-degree. Thus the $L_m$ have distinct degrees and are linearly independent. In the rational span of all $Y_m$, require the leading polynomial to vanish to order $J$ at $S\alpha$ with $J\gamma>1$. These finitely many rational-linear constraints have finite codimension because $\alpha$ is algebraic. Each function in that subspace then takes only finitely many rational values on the putative hits, by fixed denominator and the uniform expansion. A nonzero such function is nonconstant on the plane by independence of its leading polynomial. Its finitely many levels lie on fixed curves. Infinitely many hits would give a single geometrically irreducible rationally defined component containing infinitely many hits. Intersections of distinct conjugate components are finite. On that component every constrained function is constant since its values lie in a finite set. The full span there would be finite-dimensional by finite codimension and hence would have uniformly bounded pole divisors, contrary to the preceding pole lemma. Constant $c$ or $R$ cannot give an infinite family with both $c,R$ growing proportionally. This finiteness argument gives no effective cutoff.

The companion script constructs $m=2,4,6,8$ in two distinct integral bases, verifies all required Taylor remainders and leading coefficients, and checks divisibility of the scaled numerators at four actual lifts for each of $p=31,97,127$. All 96 lift checks passed. [SymPy reproduction script](abc_central_prime_generator_direction.py)
