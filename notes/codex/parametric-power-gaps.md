# Power gaps for binary forms on rational parameters

Fix positive integers \(m,n\ge2\), \(d\ge1\) and relatively prime homogeneous integral forms \(P,Y\) of degrees \(nd,md\). Put \(G=P^m-Y^n\). For a finite set of rational primes \(S\), let \(|z|_{S'}\) denote the positive part of a nonzero integer prime to \(S\), including its full valuations there. For primitive \((u,v)\in\mathbb Z^2\) of height \(H=\max(|u|,|v|)\) with \((PYG)(u,v)\ne0\), and each \(\epsilon>0\),
\[
 |(PYG)(u,v)|_{S'}\gg H^{mnd-\epsilon},\qquad
 |G(u,v)|_{S'}\gg H^{(mn-m-n)d-\epsilon}.
\]
The constants may depend on the forms, the prime set and \(\epsilon\). Specializing to \((m,n)=(5,7)\) gives \(|P^5-Y^7|\gg |P|^{23/7-\epsilon}\), ruling out infinitely many unbounded positive hits \(0<Y^7-P^5\le P^3\) on any such fixed rational parametrization. The parameter may have a varying denominator.

## Ramification and rational approximation

Write \(K=(m+n)d\). The Jacobian \(W=P_UY_V-P_VY_U\) is a nonzero binary form of degree \(K-2\). Indeed after dehomogenizing, Euler's formula identifies it up to a nonzero constant with \(mYP'-nPY'\), which would vanish identically only if \(P^m/Y^n\) were constant. At a root of \(P\) or \(Y\) of order \(e\), the other form is nonzero, and \(W\) vanishes to order at least \(e-1\). At a root of \(G\) both are nonzero, and the derivative of \(P^m/Y^n\) gives the same bound. Changing the projective chart handles infinity. Thus each geometric root of \(F=PYG\) of multiplicity \(e\) costs at least \(e-1\) in the degree of \(W\).

If the maximal multiplicity \(E>K/2\), it occurs at a single root, which is rational by Galois invariance. Every other multiplicity is at most \(K-E\), since \((E-1)+(e-1)\le K-2\). This gives a stronger estimate than assigning the maximal multiplicity to all close approaches.

For each place in \(S\cup\{\infty\}\) take a closest geometric root in the local projective chordal distance and write \(\lambda_w\) for its nonnegative logarithmic proximity, changing normalizations by \(O(1)\) if necessary. Distinct fixed roots are locally separated. The simultaneous archimedean and nonarchimedean Roth theorem gives \(\sum_w\lambda_w\le(2+\eta)\log H+O(1)\) for each \(\eta>0\). There are only finitely many target assignments. For any single rational target the sum over the places assigned to it is at most \(\log H+O(1)\), by applying the product formula to its linear determinant with \((u,v)\). These estimates are also used in the proof of the classical squarefree binary-form bound. [Bugeaud, Evertse and Győry, Proposition 3.1 and proof](https://arxiv.org/pdf/1708.08290)

Factorization over each local algebraic closure and homogeneity give
\[
 \log |F(u,v)|_{S'}=\deg(F)\log H-\sum_w e_w\lambda_w+O(1).
\]
If all multiplicities are at most \(K/2\), the weighted sum is at most \((K+K\eta/2)\log H+O(1)\). Otherwise first charge each place weight \(K-E\), then charge up to \(2E-K\) extra at places assigned to the unique rational root. The total is at most \(((K-E)(2+\eta)+2E-K)\log H+O(1)\). Since \(\deg F=mnd+K\), both bounds prove the first inequality. Dividing by \(|PY|_{S'}\ll H^K\) proves the second.

## Where repeated primes could still enter

For relatively prime homogeneous forms \(A+B=C\) of common degree \(d\ge1\) defining a nonconstant map, let \(F_0\) be the primitive homogeneous product of the distinct irreducible factors of \(ABC\) over \(\mathbb Q\), and let \(r=\deg F_0\). Riemann–Hurwitz for \(A/C\) gives \(r\ge d+2\): the ramification above \(0,1,\infty\) contributes \(3d-r\) to the total \(2d-2\). Include in \(S\) the fixed primes dividing contents and the resultant of \(A,C\). Then the reduced output triple has height \(\ll H^d\), and its radical outside \(S\) equals that of \(F_0(u,v)\) outside \(S\). Proposition 3.1 cited above gives \(|F_0(u,v)|_{S'}\gg H^{r-2-\epsilon}\). In particular, writing \(c\) for the height of the reduced output, \(R\) for its radical and \(M=|F_0(u,v)|_{S'}\), we have
\[
 \log(c/R)\le\log(M/\operatorname{rad} M)-(r-d-2-\epsilon)\log H+O(1).
\]
Thus any fixed positive excess on such a family requires repeated prime factors of values of its squarefree polynomial at primes outside every prescribed finite set. The theorem leaves this moving-prime contribution uncontrolled.

## Uniform exceptions as the coefficients change

For \((m,n)=(5,7)\), let \(B\ge1\) bound the absolute coefficients of both forms. At heights \(H\ge(2B)^{C_d}\) each individual pair of forms has at most \(O_d(1)\) primitive inputs with \(0<|G(u,v)|\le |P(u,v)|^3\), uniformly in its coefficients. The upper bound counts all these heights together.

Choose one of the two affine charts so that \(t\), the input ratio, belongs to \([-1,1]\) and has denominator of absolute value \(H\). The dehomogenization of \(G\) has coefficients \(O_d(B^7)\). Its roots have absolute multiplicative heights at most \((2B)^{O_d(1)}\) by the factor height bound, and distinct finite roots are separated by \((2B)^{-O_d(1)}\) by the product formula in bounded degree. The hit forces \(|G(t,1)|\ll_d B^3 H^{-14d}\) in this chart. If the dehomogenization is constant this is impossible for large \(C_d\). Otherwise, take a closest root \(\alpha\) of multiplicity \(e\). All other roots have distance from \(t\) bounded below by half their separation from \(\alpha\), and the integer leading coefficient has magnitude at least one. Thus \(|t-\alpha|^e\le (2B)^{O_d(1)}H^{-14d}\), and we can absorb the coefficient factor by replacing \(-14d\) with \(-13d\). Conjugate separation excludes nonreal roots. A rational root has distance at least \((2B)^{-O_d(1)}/H\), which is incompatible since \(e\le12d-1\), after increasing \(C_d\). For an irrational root its conjugacy orbit and the Jacobian give \(e\le6d\). It follows that \(|t-\alpha|\le H^{-2-1/6}\). Quantitative Roth bounds the number of such rational inputs by a function only of \(d\) once \(H>\max(2,H(\alpha))\), a condition ensured by the same threshold. Sum over both charts, all roots, and both signs of a primitive representative. [Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/08-subspace.pdf)

There is a complementary elementary criterion with no exceptional inputs at sufficiently large heights along a moving sequence. Suppose \(d\) is fixed, \(B=H^{o(1)}\), and write \(G=c_0\prod_i f_i^{e_i}\) with distinct primitive rational irreducible binary forms of degrees \(r_i\). All factor coefficient sizes are \(H^{o(1)}\) and distinct projective roots have separation \(H^{-o(1)}\) in the relevant chart. At infinity every factor except the one containing a nearest root has value at least \(H^{r_i-o(1)}\) at \((u,v)\). The remaining factor has nonzero integral value. Therefore
\[
 |G(u,v)|\ge H^{35d-\max_i e_i r_i-o(1)}.
\]
A factor supported at the omitted point of the chart has its full homogeneous size and causes no loss. Thus \(\max_i e_i r_i\le14d-1\) suffices to exclude a hit. Since \(r_i(e_i-1)\le12d-2\), this holds in particular if all \(r_i\le2d+1\). This covers moving splitting fields and varying coefficients under the stated factorization constraint. Arbitrary hits have not been covered by maps satisfying these hypotheses.
