# Extremal degree-eight maps for the consecutive-seed octic

Let
\[
 h(X)=X^8-32X^6+160X^4-256X^2+128,
 \qquad G(X)=X^4-8X^2+8.
\]
Work with a rational map \(\phi:\mathbf P^1\to\mathbf P^1\) of degree eight defined over \(\mathbf Q\), sending the eight roots of \(h\) to \(0\). Denote by \(S\) the distinct points above \(0,1,\infty\), and by \(C\) the sum of ramification indices minus one at all points outside \(S\).

**Proposition.** The finite part of \(S\) has at least thirteen points. The minimum occurs for
\[
 \phi(X)=-h(X)/X^8
 \quad\text{and}\quad
 \phi(X)=h(X)/(2G(X)^2).
\]
These are the only maps in this normalization with \(C=3\). The additional example \(h(X)/X^8=T_8(1/X)\) also has thirteen finite support points, with \(C=4\) and infinity above 1. Its level-one numerator factors as \(X^8-h(X)=32(X^2-1)(X^2-2)^2\), with the omitted homogeneous degree at infinity.

Riemann–Hurwitz gives \(|S|=8+2+C\). The eight zeros are all real and simple. Their complement in the real projective circle consists of eight open intervals. An interval contains a pole or, by Rolle's theorem, a nonzero critical point. The latter is either a critical point above 1 or a point counted by \(C\). For the interval through infinity, a real projective coordinate can be chosen that is regular near infinity, and the same continuous differentiable argument applies when the interval has no pole. There are \(2+C\) support points outside the zeros and at most \(C\) distinct further critical points. Thus \(C\ge3\). If \(C\ge4\), the finite part has at least \(8+2+4-1=13\) points.

Assume \(C=3\). The covering count is an equality. Each of the eight intervals contains exactly one witness, all five support points above \(1,\infty\) are distinct real witnesses, and all three further critical points are distinct and in separate intervals. Every 1-point is therefore critical and sits alone in a pole-free interval whose endpoint values are both zero. Its multiplicity is even. Otherwise \(\phi-1\) changes sign at the point, and continuity forces a second 1-point before one of the endpoints. Every pole also has even order. An odd-order pole goes to \(+\infty\) on one side and hence forces a 1-point in its own zero-gap. The same argument excludes an even pole tending to \(+\infty\). These assertions include projective poles or 1-points at infinity, by using their real local coordinate.

Write \(\phi=A/B\) with coprime degree-eight homogeneous rational binary forms. Put \(h_h(X,Z)=Z^8h(X/Z)\). Then \(A=\kappa h_h\) for \(\kappa\ne0\). Since all projective multiplicities of \(B\) and \(B-A\) are even, these forms are \(\beta D^2\) and \(\gamma E^2\), with nonzero scalars in \(\mathbf Q\) and degree-four rational binary forms \(D,E\). Factoring after multiplication by \(\beta\) gives
\[
  \beta\kappa h_h=(\beta D+\sqrt{\beta\gamma}\,E)
                        (\beta D-\sqrt{\beta\gamma}\,E).
\]
Each homogeneous factor has degree four and its value at \((1,0)\) is nonzero, since \(h_h(1,0)=1\). Hence neither is constant in the affine chart. The squareclass \(\beta\gamma\) is nontrivial by rational irreducibility. The factorization can occur only in the unique quadratic subfield \(\mathbf Q(\sqrt2)\) of the cyclic splitting field \(\mathbf Q(\zeta_{32})^+\). Indeed, a quadratic field with trivial intersection with the splitting field leaves the original transitive Galois action unchanged. In the actual quadratic subfield the two quartic factors are irreducible and, up to scale, are
\[
 P+8\sqrt{2}\,R,\quad P-8\sqrt{2}\,R,
 \qquad
 P=X^4-16X^2Z^2+16Z^4,\quad R=Z^2(X^2-Z^2).
\]
The displayed factorization follows by squaring. Its irreducibility follows since a root of \(h\) generates the degree-eight cyclic field and has degree four over its quadratic subfield.

Write one of the scalar multipliers as \(x+y\sqrt2\) with \(x,y\in\mathbf Q\). By taking its rational and irrational parts, the forms \(D,E\) are proportional to \(xP+16yR\) and \(yP+8xR\), respectively, with the appropriate simultaneous sign change of the \(R\)-terms if the first factor is \(P-8\sqrt2 R\). If either \(x\) or \(y\) vanishes, the two forms are \(P,R\) up to scalars. The latter have four and three distinct projective roots, respectively, including infinity for \(R\), which would exceed the support count of five. Thus \(x,y\ne0\), and both forms have nonzero leading \(X^4\) coefficient. In particular infinity is outside \(S\), proving the finite-support lower bound also when \(C=3\).

For the classification, normalize the two pencil forms as \(P+t_1R\) and \(P+t_2R\), where \(t_1t_2=128\). For finite \(t\), the dehomogenized form is \(X^4-(16-t)X^2+(16-t)\). It has a single distinct root when \(t=16\), two when \(t=12\), and four otherwise. The total five forces \(t_1,t_2\) to be \(16,8\) in some order. The forms are \(X^4\) and \(G_h(X,Z)\). Since \(h=2G^2-X^8\), matching rational scalars yields exactly the two maps in the proposition. They are interchanged by the target transformation \(u\mapsto u/(u-1)\) fixing zero. Their infinity values are \(-1\) and \(1/2\), respectively. Both indeed have \(|S|=13\) and \(C=3\).

As a consequence, the degree-count barrier from a repeated octic factor extends to a normalized saving \(\lambda\le8\). A fixed rational map of degree \(n\) gives a size-based quality lower guarantee at most \(n/(s_{\rm fin}-\lambda)\), where \(s_{\rm fin}\) is its number of finite support points and \(\lambda\) is the amount saved from the octic root factor in the degree count. For \(n=8\) use \(s_{\rm fin}\ge13\); for \(8<n<16\) use \(s_{\rm fin}\ge n+1+C\) and \(C\ge(16-n)/2\); for \(n\ge16\) use \(s_{\rm fin}\ge n+1\). When \(1<\lambda\le8\), each is at most \(16/(17-\lambda)\), attained as a degree-based guarantee by \(T_8(1/X)^2\). This barrier concerns the fixed map and degree count with that one specified saving.

## Extension to higher dyadic degree

Let \(d=2^s\ge8\), \(m=d/2\), and \(G(X,Z)=X^mT_m(Z/X)\). The degree-\(d\) dyadic atom is \(F=2G^2-X^{2m}\). Its \(d\) roots are all real and generate the cyclic splitting field \(\mathbf Q(\zeta_{4d})^+\). A map of degree \(d\) carrying these roots to zero has \(C\ge(d-2)/2\) by the same real-circle argument. Equality budgets exactly \(m+1\) nonzero support points. The pole and level-one binary forms must be rational scalar multiples of squares by the preceding equality argument, now applied to all \(d\) real gaps. The unique quadratic factorization field is again \(\mathbf Q(\sqrt2)\), and a factorization over it is
\[
 F=2(G-X^m/\sqrt2)(G+X^m/\sqrt2).
\]
Each degree-\(m\) factor is irreducible over the quadratic field. Multiplication by \(x+y\sqrt2\) and comparison of rational and irrational parts shows that when \(x,y\ne0\) the two square-root forms are \(G-aX^m\) and \(G-bX^m\), up to scalars, with \(ab=1/2\). If one coefficient vanishes, the two forms are \(G\) and \(X^m\).

Each finite pencil form has \(m\) distinct roots unless its parameter is \(1\) or \(-1\), by the Chebyshev critical values. At those two parameters the respective numbers of distinct roots are \(m/2+1\) and \(m/2\). At most one of \(a,b\) is exceptional. Hence the finite pairs would contribute at least \(3m/2>m+1\) points, a contradiction. Thus the same two maps are the only maps with minimal \(C\), replacing \(h,G_4,X^8\) by \(F,G,X^d\), and their values at infinity are again \(-1,1/2\). Every degree-\(d\) map therefore has at least \(3d/2+1\) finite support points. Together with the general Rolle bound at \(d<n<2d\), this extends the degree-count barrier \(2d/(2d+1-\lambda)\) to all \(1<\lambda\le d+1\) in these dyadic degrees.
