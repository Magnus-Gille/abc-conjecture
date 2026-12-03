# The three coefficient bounds for a quadratic relation at a central square

Fix an odd $c$ with $M=h(c)>0$ and a prime $p\mid M$. Work with integer polynomials $R$ of degree less than eight, identified with their eight coefficients, and use height $\|R\|_\infty$. The congruence
\[
 R_0(c)+p R_1(c)+p^2 R_2(c)\equiv0\pmod M                         \tag{1}
\]
includes every exact relation quadratic in $p$, after reducing its three coefficient polynomials modulo the monic $h$. A common factor $h$ in an exact relation can first be cancelled since $h(c)\ne0$. Let $\Lambda\subseteq\mathbf Z^{24}$ be the lattice in (1). Its index is $M$ by the constant coordinate of $R_0$.

### Successive projections

Set $d_0=p$, $d_1=\gcd(p,M/p)$ and $d_2=M/(p d_1)$. Write $L(d)=\{R:d\mid R(c)\}$, an eight-dimensional lattice of index $d$.

* The projection of $\Lambda$ on its first block is exactly $L(d_0)$. Given any $R_0$ in this lattice, the other two blocks can be chosen, using constants.
* On the sublattice $R_0=0$ the projection on $R_1$ is exactly $L(d_1)$, by dividing (1) by $p$ and solving the linear congruence for $R_2(c)$.
* The pure last block, with $R_0=R_1=0$, is exactly $L(d_2)$.

These equalities hold also at valuations higher than two. In particular the three indices are $(p,p,M/p^2)$ at a true square and $(p,1,M/p)$ at a false first divisor. The cubic-free or isolated condition plays no role.

For every $d\mid M$ and nonzero $R\in L(d)$,
\[
  d\mid \operatorname{Res}(h,R)\ne0,\qquad
  {d^{1/8}}/{K}\le \|R\|_\infty ,
  \quad K=\sum_{i=0}^7 7^i.
\]
The divisibility follows by the integral Bézout identity for the resultant, nonvanishing by irreducibility, and the bound by taking the product over the eight conjugates of absolute value below seven. In the other direction, pigeonholing the $(\lfloor d^{1/8}\rfloor+1)^8>d$ evaluation vectors with coordinates between zero and $\lfloor d^{1/8}\rfloor$ produces a nonzero such $R$ of height at most $d^{1/8}$. This gives a two-sided estimate for the shortest vector in each projected lattice, independent of $c,p$.

### A sharp joint scale for congruences

At a true square every nonzero vector in (1) has at least one of the conditions
\[
  \|R_0\|_\infty\ge p^{1/8}/K,\qquad
  \|R_1\|_\infty\ge p^{1/8}/K,\qquad
  \|R_2\|_\infty\ge (M/p^2)^{1/8}/K.
\]
Indeed apply the norm bound to its first nonzero block. In a central band these three heights are of orders $X^{1/4},X^{1/4},X^{1/2}$. The final block thus admits twice the exponent of the first two. The [small-curve resultant proof](abc_central_singular_cover_test.md) gives the consequence for exact equations of fixed degree and bounded height.

The product of the three block volumes is exactly $d_0d_1d_2=M$. Scale each of the eight coordinates in block $i$ by $d_i^{-1/8}$. The scaled lattice has determinant one and shortest sup norm at least $1/K$, at a false or a true first divisor when using its appropriate three indices. Minkowski's second theorem on the unit cube bounds the product of its 24 successive minima above by one. Thus all 24 minima are at most $K^{23}$. In particular there are 24 independent congruences in the corresponding block boxes enlarged by this fixed constant. Even the elementary pigeonhole argument on a coefficient box of volume just above $M$ already produces one nonzero congruence. This shows why eliminating *all* small quadratic relations runs into a sharp product-of-heights boundary at a central hit. Existence of a congruence at the enlarged scale need not give an exact low-height curve through $(c,p)$.

The pure last block distinguishes the two cases with a gap in exponent. On a central first pair, write $\lambda$ for the least coefficient height of a nonzero $R$ of degree at most seven with $M\mid p^2R(c)$. Then $\lambda\asymp X^{1/2}$ at a true hit, and $\lambda\asymp X^{3/4}$ at a false one. The constants are uniform on the fixed band. This is equivalent to a divisibility test. It gives a characterization of the cofactor lattice whose natural size would have to be estimated on the varying pairs; it supplies no distribution theorem for those lattices.

### Degree five suffices to discriminate the pure cofactor block

With the polynomial degree capped at $r\ge1$, let $\lambda_r(d)$ denote the least height in $L(d)$ at that cap. Elementary size estimates give
\[
  \min\{c,\ d/((r+1)c^r)\}\le\lambda_r(d)\le
     \min\{c,\ \lfloor d^{1/(r+1)}\rfloor\}.
\]
If $R(c)\ne0$ it is a nonzero multiple of $d$. If $R(c)=0$, remove the highest common monomial power of the input variable; the remaining nonzero constant coefficient is a multiple of $c$. The two upper bounds come from the polynomial $t-c$ and pigeonholing the $r+1$ coefficients. At $d=d_2$ in a central band, degrees $r\le3$ have least height comparable to $X$ in both cases. At $r=4$ the true case has height $O(X^{4/5})$ and the false one still has height comparable to $X$. At $r=5$ the separation is $O(X^{2/3})$ versus $\asymp X$. These last bounds use only the size of the congruence modulus and the integral evaluation point. They supply a precise target for detecting the central cofactor by a short relation; counting how often it occurs is still the original arithmetic problem.

[Three integer divisibility steps checked in Lean 4.34.1](CentralCofactorFlag.lean). The file checks the implications after the congruence quotient has been supplied; the resultant, geometry of numbers and asymptotic statements are proved on paper above.
