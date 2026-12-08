# Character moments for a divisor of one coordinate

Let \(a+b=c\le X\) be primitive. Work in an anatomic box, writing the coordinates as products of positive integers raised to specified exponents. The exponents are fixed before \(X\) grows. The other fixed coefficients can be included in the congruences below. One can use the finite truncation of Bernert, Browning, Lichtman and Teräväinen with arbitrarily small losses in the exponents. Their method gives a convenient way to sum over boxes. [BBLT, Propositions 2.1 and 3.1](https://arxiv.org/pdf/2410.12234v2)

Fix selected whole factors on the third side. Let \(X^s\) bound the number of choices and write \(q\) for the product of their prescribed powers, with \(q\asymp X^z\). On the first two sides choose separate factor ranges of lengths and magnitudes \(M_i\asymp X^{h_i}\), with positive exponents \(e_i\). Put \(H=\sum_i h_i\). Relations between the factors, including squarefreeness and coprimality, may be dropped after restricting each variable to be a unit modulo \(q\). All primitive solutions have this latter property. With factors on two sides given, their sum determines the third coordinate. In the exact prime-exponent factorization this gives at most one third coordinate and one set of its layers. In a truncation with boundedly many factors the divisor bound allows \(X^{o(1)}\) choices. The argument also works with a difference after permutation of the coordinates.

For integers \(r_i\ge1\) with \(\sum_i(2r_i)^{-1}\le1\), the number of triples in this box is at most \(X^{D+o(1)}\), where

\[
D=s+H-\sum_i \min\{h_i/2,z/(2r_i)\}.
\]

One may fix any other factor first, adding its cost and omitting its saving. For the proof use \(a\equiv-b\pmod q\). Character orthogonality over the units expresses its indicator as a normalized sum. For each variable the character sum is \(S_M(\chi^{\pm e})=\sum_{n\sim M}\chi^{\pm e}(n)\) with the ordinary zero extension off the units. For fixed \(r,e\),

\[
\frac1{\varphi(q)}\sum_{\chi\bmod q}|S_M(\chi^e)|^{2r}
\ll_{r,e,\epsilon} X^\epsilon M^r(1+M^r/q).
\]

Indeed the power map on characters has kernel \(\ll_e e^{\omega(q)+1}\) by the unit-group structure modulo prime powers, hence size \(X^{o(1)}\). For ordinary characters the moment counts two products of \(r\) factors congruent modulo \(q\). For each first product there are \(O_r(1+M^r/q)\) possible integer values of the second, each with \(X^{o(1)}\) ordered factorizations. Hölder's inequality proves the assertion. For \(q=1\) use the direct count.

### A bound independent of the layer lengths

Let \(\kappa=2\sqrt2-2\). The same counting problem has

\[
 D\le s+H-\kappa\min(H/2,z).
\]

If some \(h_i\ge z\), isolate its power congruence after fixing the other factors. Each unit has \(q^{o(1)}\) possible \(e_i\)-th roots modulo \(q\), and its interval contains \(O(1+M_i/q)\) representatives per residue. This saves \(z\). Otherwise use log convexity of normalized character-sum norms in the reciprocal exponent \(t\). The ideal saving for a variable of size exponent \(h\) is \(\min(h/2,zt)\), with a corner at \(t_*=h/(2z)\). Interpolate the proved savings at \(t=1/(2j)\), and include the trivial bound at zero. If \(u=z/h\in[j,j+1]\), interpolation at \(t_*\) saves the fraction

\[
 1-\frac{(u-j)(j+1-u)}{u}\ \ge\ 2\sqrt2-2
\]

of the ideal saving. The maximum fractional loss occurs for \(j=1,u=\sqrt2\), since at fixed \(u-j\) it decreases as \(j\) grows. At the other reciprocal exponents the ratio is at least as good. Assign each variable weight \(t_i=h_i/(2z)\), scaling all weights down proportionally when their sum exceeds one. Hölder gives the bound. For \(z\ge H\) one can get the full factor \(1\) in place of \(\kappa\) by taking \(r_i=\lfloor z/h_i\rfloor\), with zero-size variables absorbed. Then \(\sum_i(2r_i)^{-1}\le H/z\le1\).

### A box with all prime factors allowed

Put \(T=X^{1/15}\). Suppose the first and third sides each have exponent-one, three and four factors of sizes \(T,T^2,T^2\), respectively. The middle side has exponent-two, three and five factors of sizes \(T^2,T^2,T\). This is an exact feasible point at \(D=3/5\) for several earlier inequalities when the logarithmic radical budget tends to one. Fix only the exponent-four factor \(v\asymp T^2\) on the third side. Modulo \(v^4\asymp T^8\), the first two sides supply six factors with product of box lengths \(\asymp T^{10}\). Each individual length has cube \(O(T^6)\). Taking the six sixth moments bounds the number per \(v\) by \(T^{5+o(1)}\). Summing gives \(T^{7+o(1)}=X^{7/15+o(1)}\). The estimate holds for arbitrary prime factors in those layers. A bound on this particular box leaves the maximum over all boxes undetermined.
