# A half-dimensional sieve for the companions of a single central lift

Working note, 3 December 2026. Let $X<c\le2X$ be odd and $p\asymp X^2$ satisfy $p^2\mid h(c)$ for $h(c)=c^8-32c^6+160c^4-256c^2+128$. Orient the root $c$ as $\sec(\pi/16)$ at its split place. For $j=3,5,7$ let $y_j$ be the signed least absolute representative of the corresponding conjugate $\sec(j\pi/16)$ modulo $p^2$. The known exact cubics give nonzero integers
\[
 k_j=F_j(c,y_j)/p^2,\quad
 F_3=c^3+(3c^2-4)y,\quad
 F_5=c^3-4c^2y+cy^2-4c+4y,\quad
 F_7=c^3+4c^2y+cy^2-8c-8y.
\]
Write $s_j$ for the signed squarefree part of $k_j$. The following upper bounds allow arbitrary central prime/input ratios in a fixed compact interval. [Root labels, nonvanishing and verified identities](abc_hensel_companion_separation.md)

Fix any subset $J\subseteq\{3,5,7\}$ and $A>0$. Uniformly for prescribed signed squarefree integers $0<|s_j|\le (\log X)^A$, the number of inputs with such a lift and the specified squareclasses is
\[
             \ll_A X(\log X)^{-|J|/2+o(1)}.                       \tag{1}
\]
The same bound counts pairs since each input supports only boundedly many central primes. Thus a family of $O((\log X)^{|J|/2-\epsilon})$ prescribed squareclass tuples costs $o(X)$.

In particular, off $o(X)$ inputs, every actual lift has
\[
 |y_3|\gg_\epsilon p(\log X)^{1/2-\epsilon},
 \qquad |y_5|,|y_7|\gg_\epsilon p^{3/4}(\log X)^{1/4-\epsilon}.
                                                               \tag{2}
\]
For the first inequality $|k_3|\ll 1+|y_3|/p$. For the others $|k_j|\ll 1+|y_j|^2/p^{3/2}$ when $|y_j|\ge c$, and the numerator is even smaller when $|y_j|<c$. Apply (1) to the possible signed squarefree parts of all nonzero integers in that range. The earlier pointwise root separations remain available, including stronger bounds for at least one of the other companions. Here the control concerns *labelled* representatives and excludes thin sets of squareclasses even when the integers themselves are large. This is a restriction on a central hit, not a bound for unrestricted hits.

## Local obstruction

Put
\[
 A_3(T)=3T^2-4,\quad A_5(T)=3T^4-4T^2+4,\quad A_7(T)=3T^4-8T^2+16.
\]
At an odd $q\mid A_3(c)$ outside a fixed finite set, $c$ is a unit. The identity $c^3\equiv s_3 z^2\pmod q$, with $z$ incorporating $p$, forces $(s_3c/q)=+1$. For the other two labels the exact identities are
\[
 (cy_5-2c^2+2)^2=A_5(c)+cs_5 z_5^2,\qquad
 (cy_7+2c^2-4)^2=A_7(c)+cs_7 z_7^2,
\]
where $z_j^2=p^2 k_j/s_j$. If $q\parallel A_j(c)$ and $q\nmid 2s_jc$, the right side cannot be a square when $(s_jc/q)=-1$. If $q\mid z_j$, its valuation is exactly one, and otherwise its reduction is a nonsquare. This use of *exactly one* avoids making any coprimality assumption on the unknown square part of $k_j$.

Write $\rho_F(q)$ for the number of roots of a polynomial over $\mathbf F_q$. Exclude primes dividing $2\prod_{j\in J}s_j$ and a fixed integer clearing all leading coefficients, discriminants and pairwise resultants of the $A_j$. At any remaining prime the forbidden classes for different $j$ are disjoint. Let $B_{j,s}$ be the polynomial obtained by clearing denominators in $A_j(Z^2/s)$. The number of roots of $A_j$ with $(s c/q)=-1$ is exactly $b_{j,s}(q)=\rho_{A_j}(q)-\rho_{B_{j,s}}(q)/2$. Each gives $q-1$ forbidden lifts modulo $q^2$. The local density is therefore
\[
   g(q)=\frac{q-1}{q^2}\sum_{j\in J}b_{j,s_j}(q).
\]

## Uniformity of the sieve dimension

The three $A_j$ are irreducible. For the quartics the quadratic polynomial in $T^2$ is irreducible with negative discriminant. Its root has rational norm $4/3$ or $16/3$, excluding a square in that quadratic field. For a root $\alpha_j$ of $A_j$ the norms to $\mathbf Q$ are $-4/3,4/3,16/3$ respectively. Multiplication by any nonzero rational $s$ changes this norm by a rational square. Thus $s\alpha_j$ cannot be a square in $\mathbf Q(\alpha_j)$. Adjoining its square root doubles the degree, proving irreducibility of $B_{j,s}$. All varying fields have degree at most eight and discriminant $O((2+|s|)^{O(1)})$ by using their bounded-degree integral polynomial models, after scaling the root by a fixed integer or a fixed power of $s$.

For a fixed $A_j$, the prime ideal theorem or Mertens' estimate for its fixed root field gives $\sum_{q\le z}\rho_{A_j}(q)/q=\log\log z+O(1)$. For the varying polynomial $B=B_{j,s}$ an *upper* bound is sufficient. Put $K=\mathbf Q(\sqrt{s\alpha_j})$, $\sigma=1+1/\log z$. Outside primes dividing the denominator, leading coefficient or discriminant of the integral model, $\rho_B(q)$ is the number of degree-one prime ideals above $q$. Positivity of the Euler product and $\sum_{q\le z}(q^{-1}-q^{-\sigma})=O(1)$ imply
\[
 \sum_{\substack{q\le z\\q\text{ good}}}\rho_B(q)/q\le \log\zeta_K(\sigma)+O(1).
\]
Rademacher's convexity inequality at this real argument with $\eta=\min(1/2,1/\log(3+|D_K|))$ gives
$\log\zeta_K(\sigma)\le\log\log z+O(1+\log\log(3+|D_K|))$, provided $\sigma\le1+\eta$. Our choice $z=X^\gamma$ with fixed $\gamma>0$ meets this eventually. The sum of reciprocals of the omitted prime divisors of the varying integral-model discriminants is $o(\log\log X)$ uniformly because their product is of polynomial size in $\log X$. For example, split at $\log\log X$ and apply the elementary prime harmonic estimate below the split and the bound on the number of remaining prime factors above it. Hence $\sum_{q\le z} g(q)\ge (|J|/2-o(1))\log\log X$ uniformly. [Rademacher, Theorem 4](https://doi.org/10.1007/BF01162949) · [Statement of the convexity bound](https://archimede.pages.math.cnrs.fr/tme-emt-wiki/Art18.html)

Apply the Selberg upper-bound sieve to the odd-input progression with support $d\le R=X^{1/16}$. CRT bounds the remainder for each intersection by $d C^{\omega(d)}$, since there are $O(q)$ forbidden classes modulo $q^2$. Thus the total quadratic sieve error is $O(R^{4+o(1)})$. The denominator truncated at $R$ retains at least half the full Euler product if $\gamma$ is a sufficiently small fixed constant. Indeed its normalized independent inclusion probabilities are $g(q)$, and $\sum_{q\le z}g(q)\log q\ll\log z<\tfrac12\log R$. This proves (1). [Self-contained Selberg weight and truncation details in the preceding project note](abc_hensel_odd_prime_support.md)

There is an elementary alternative giving exponent $1/4$ for the $j=3$ sieve with no varying field bound. For each $q\equiv11\bmod12$ there are two opposite roots of $3T^2-4$ with opposite quadratic characters. At least one is forbidden for every $s_3$ coprime to $q$. The full half-dimensional result uses the other split primes too.

[Lean certificate for the two square completions](CentralTangentIdentities.lean). It verifies the polynomial identities over commutative rings; the field and sieve estimates above are separate.
 The [local check](abc_central_companion_sieve_check.py) independently verifies irreducibility of the three auxiliary polynomials and replays 2,553 finite sign-count identities at good primes up to 700.
