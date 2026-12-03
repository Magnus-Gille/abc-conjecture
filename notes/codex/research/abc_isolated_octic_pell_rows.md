# An infinite family of consecutive inputs without central prime squares

Take the actual octic of the consecutive-seed family,
\[
h(c)=c^8-32c^6+160c^4-256c^2+128=g(c^2).
\]
For the positive Pell inputs
\[
 c_n+y_n\sqrt2=(3+2\sqrt2)^n
 \qquad(n\ge1),
\]
every prime with $p^2\mid h(c_n)$ satisfies, with an effective fixed constant,
\[
 p\ll c_n^2(\log c_n)^{-1/25600}.                             \tag{1}
\]
In particular the individual first square in *any* fixed band $a c_n^2\le p\le b c_n^2$ is absent at all sufficiently large $n$. There is no assumption on slope, the number of other prime factors, or the squarefree kernel. This is an exponential sequence of odd inputs, with only $O(1)$ indices per geometric seed interval. It does not supply a density bound over all consecutive inputs.

## Explicit rational factorization

If $c^2=1+2y^2$, put
\[
 F_\pm(y)=(2y^2+1)^2\pm8y(2y^2-1).
\]
Expanding gives $h(c)=F_+(y)F_-(y)$. The factors are coprime for every integer $y$. Both are odd. An odd common prime would divide $16y(2y^2-1)$ and $(2y^2+1)^2$. If it divides $y$ the latter is one modulo the prime. Otherwise $2y^2=1$ makes the latter four. Both polynomials are separable: $g(u)$ has four distinct roots, $g(1)=1$, so $g(1+2y^2)$ has eight distinct geometric roots. Each $F_\pm(y)$ is positive and of order $c^4$ for large $c$.

For an elementary finiteness argument, $p\ge a c^2$ and $p^2\mid h(c)$ imply $F_\pm(y)=m p^2$ for some bounded positive integer $m$. Each fixed twist is a nonsingular genus-one quartic with finitely many integral points by Siegel. This proves eventual exclusion for every fixed $a>0$.

For the effective statement apply Bérczes–Evertse–Győry, Theorem 2.2, over $\mathbf Q$ with only the archimedean place to $F_\pm(y)=m p^2$. The polynomial has degree 4 with fixed coefficients. The theorem's $\hat h$ is at most $\log \max(C,m)$, with fixed $C$. Its explicit exponential factor is $\exp(50\cdot4^4\hat h)$ and all other factors are fixed. Hence $\log y\ll\max(C,m)^{12800}$. Since $c\asymp y$, this gives $m\gg(\log c)^{1/12800}$ for all sufficiently large $c$ and then (1). The same proof applies to **any integer** $b$ with $b^2$ dividing either one of the quartic factors, with $p$ replaced by $|b|$. A general composite $b$ dividing the square base of the product may draw factors from both quartics. [Bérczes, Evertse and Győry, Theorem 2.2](https://arxiv.org/pdf/1301.7168#page=4)

There is a stronger estimate for almost all *Pell indices*. If $0\le\kappa<1/2$, the number of $n\le N$ with a prime $p\ge c_n^2 n^{-\kappa}$ and $p^2\mid h(c_n)$ is at most $N^{2\kappa+o(1)}$. Such a prime supplies $F_\pm(y_n)=d z^2$, with squarefree $d$ dividing $|F_\pm(y_n)|/p^2\ll N^{2\kappa}$. For one sign and fixed $d$ the standard integral twist estimate is $O(C_0 C_1^{\omega(d)})$, independently of $N$. Apply Evertse–Silverman, Theorem 1(b), to $d F_\pm(y)=(d z)^2$ over $\mathbf Q$ with $S$ containing the primes dividing $2d\,\mathrm{disc}(F_\pm)$ and the infinite place. The splitting field and root set of the scaled polynomial are fixed. The $y_n$ are positive and distinct, so summing the twist bounds proves the estimate. At $\kappa=0$ the elementary finiteness proof already gives $O(1)$. [Evertse–Silverman, Theorem 1(b)](https://ir.cwi.nl/pub/1788/1788D.pdf#page=2)

## Which integral diagonal conics give this decomposition?

For an integer $r$ and positive squarefree integer $D$, the polynomial $g(r+D Y^2)$ is reducible over $\mathbf Q$ only for $r=1$, $D=1$ or $2$. This classifies a source of simplifications on $c^2=r+D y^2$. For $r=D=1$ the only positive integral $c$ is one.

Indeed $g(u)=u^4-32u^3+160u^2-256u+128$ is the minimal polynomial of $\xi=\sec^2(\pi/16)$ in $L=\mathbf Q(\zeta_{16})^+$. For a root $w$ of $w^2=(\xi-r)/D$, the field $\mathbf Q(w)$ contains $\xi$. Thus $g(r+D Y^2)$ has full degree eight over $\mathbf Q$ unless $(\xi-r)/D$ is a square in $L$. In that case $g(r)=N_{L/\mathbf Q}(\xi-r)$ is a rational square and hence an integer square. For $v=r^2-16r-48$ the exact identity
\[
                  v^2-g(r)=1792r+2176
\]
shows that $g(r)$ falls strictly between the two successive squares bordering $v^2$ on the appropriate side when $|r|\ge2000$. In that range $v>0$ and $0<|1792r+2176|<2v-1$. An exact integer-square test for $-1999\le r\le1999$ gives just $(r,\sqrt{g(r)})=(1,1),(2,4)$.

The conjugates of $\xi-2$ take both signs in the totally real field $L$. At $r=1$ one has $\xi-1=\tan^2(\pi/16)$ with $\tan(\pi/16)\in L$: the identity $\tan(\pi/16)=-i(\zeta_{16}-1)/(\zeta_{16}+1)$ expresses it as a real element of $\mathbf Q(\zeta_{16})$. Thus reducibility at $r=1$ holds exactly when $D$ is a square in $L$. The real cyclic quartic field contains just the one quadratic subfield $\mathbf Q(\sqrt2)$, proving the classification.

## Higher fixed layers on the same Pell rows

For $j\ge3$ let $H_j(c)=c^{2^j}T_{2^j}(1/c)$, with ordinary Chebyshev $T$. Write $z=1+i\sqrt2 y$, so that $|z|=c$ on the Pell conic. The polynomial $H_j(c)$ equals $\operatorname{Re}(z^{2^j})$. If $B(y)=\operatorname{Im}(z^{2^{j-1}})/\sqrt2\in\mathbf Z[y]$, its two integral factors are
\[
 (1+2y^2)^{2^{j-2}}+2B(y),\qquad (1+2y^2)^{2^{j-2}}-2B(y).
\]
They are coprime. An odd prime common to them must divide $1+2y^2$ and $B$. In the quadratic algebra over its residue field, $z\bar z=0$, $z+\bar z=2$, so exactly one of the two coordinates of $z$ is zero and the other equals two in the split algebra. This makes its imaginary coefficient nonzero. The factors are odd and have degree $e=2^{j-1}$, since $B$ has degree at most $e-1$. They are separable by the distinct simple Chebyshev roots and $H_j(1)=1$, as in the quartic case. Consequently for every *fixed* $j\ge3$ all repeated primes satisfy
\[
  p\ll_j c^{2^{j-2}} (\log c)^{-1/(100 e^4)}.
\]
The proof is the same integral twist estimate as above. The prime scale and the constants depend on depth. This statement concerns the varying Pell seeds, not the successive layers of one input.

[Elementary identity and square tests](abc_isolated_octic_pell_rows.py)

The Pell residue orbit and the oriented quartic kernel sieve give a further logarithmic improvement at the $n^{-1/2}$ almost-all-index endpoint. [Reachable roots on the Pell sequence](abc_isolated_octic_pell_orbit.md)
