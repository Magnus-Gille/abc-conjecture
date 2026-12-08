# Small-prime contributions in the two-generator (2,3,5) family

2026-11-29. The parameters are those of the [positive endpoint construction](../handoff-2026-11-29/positive-235.md).
Take \(u=5^n\), \(v=7^m\), \(x=144u^5\), and \(y=v^5\), with \(u/v\)
in the fixed compact positive interval used there. Let \(Q,H,K\) be
the displayed forms in \(x,y\), and put
\[
F=|QHK|,\qquad M=(12uvQ)^5,\qquad N=\max(3,n,m),\qquad B=\max(u,v).
\]
On the interval, \(F\asymp M\asymp B^{60}\), and \(\log M\asymp N\).
Reduction at \(2,3,5\) gives \(Q,H,K\) congruent to
\(-y^2,y^4,y^6\), respectively. At \(7\) they reduce to \(x^2,x^4,x^6\).
Therefore \(\gcd(F,210)=1\) and \(\operatorname{rad}(RTZ)=210\operatorname{rad}(F)\).
In particular,
\[
\log\frac M{\operatorname{rad}(RTZ)}
=\sum_\ell (v_\ell(F)-1)_+\log\ell+O(1).
\]

## A growing range contributes only a subpower saving

Uniformly in these parameter pairs and in \(Y\ge2\),
\[
\sum_{\ell\le Y}(v_\ell(F)-1)_+\log\ell
\ll Y^2\log(2Y)\log N.
\]
Thus for \(Y=\sqrt N/(\log N\log\log N)\), the contribution is
\(O(N/(\log\log N)^2)=o(\log M)\) as \(N\to\infty\).

To see this, put \(r=x/y=144\cdot5^{5n}7^{-5m}\). At primes outside
\(2,3,5,7\), replacing \((x,y)\) by \((r,1)\) changes no valuations.
Factor the three resulting monic polynomials into fixed monic irreducible
factors over \(\mathbb Z\). Their constant terms are units, so all their
roots are algebraic units. Exclude for now the finitely many primes
dividing the discriminants of those irreducibles. If \(\ell\mid f(r)\)
for one such factor, Hensel lifting gives a simple root \(\gamma\) in
\(\mathbb Q_\ell\) congruent to \(r\) modulo \(\ell\). Dividing by the
linear factor leaves a unit at \(r\) by simplicity. Hence
\[
v_\ell(f(r))=v_\ell(r-\gamma)=v_\ell(5^{5n}7^{-5m}(144/\gamma)-1).
\]

Apply the bound stated on p. 337 of Yu's paper as a consequence of his
Theorem 1. The three bases \(5,7,144/\gamma\) are local units and the
expression is nonzero on the chosen positive interval. The exponents
\(5n,-5m,1\) have size at most \(5N\). Use \(\mathbb Q(\gamma)\) if
\(\ell\equiv3\bmod4\), or adjoin \(i\) if \(\ell\equiv1\bmod4\).
In the second case \(i\in\mathbb Q_\ell\) under either choice of root.
The chosen prime in either field has ramification index and residue
degree both one, and condition (1.2) holds. Degrees and base heights
are uniformly bounded because the roots come from fixed polynomials.
The explicit factor \(\ell/(\log\ell)^2\) times the three height factors
\(O((\log\ell)^3)\) gives \(v_\ell(f(r))\ll\ell\log\ell\log N\).
For each excluded discriminant prime outside \(2,3,5,7\), use a fixed
splitting field containing \(i\), factor into linear terms there, and
apply the same theorem to each term. The bases are still local units.
The ramification and residue degrees are then fixed constants, so the
contribution of those primes is \(O(\log N)\). The primes dividing
\(210\) contribute zero. [Yu, pp. 337–339](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf#page=1)

Now \(\sum_{\ell\le Y}\ell(\log\ell)^2\ll Y^2\log(2Y)\) by the
Chebyshev bound for \(\sum_{\ell\le Y}\log\ell\). Multiplying by
\(\log N\) proves the claimed estimate. For the single prime \(11\),
the corresponding logarithmic saving is \(O(\log N)=O(\log\log M)\),
regardless of how the exponents in the lifting construction are chosen.

## A square-divisor target for the remaining range

Let \(D_{>Y}=\prod_{\ell>Y}\ell^{\lfloor v_\ell(F)/2\rfloor}\). For
every nonnegative integer \(v\),
\(\lfloor v/2\rfloor\le(v-1)_+\le2\lfloor v/2\rfloor\).
With the growing cutoff above, a fixed-power radical saving on an
infinite subsequence is therefore equivalent, up to the value of the
positive exponent, to \(D_{>Y}\ge B^\delta\) on an infinite subsequence.
The three form values \(Q,H,K\) are pairwise coprime on this family by
primitivity of \((R,T,Z)\). Equivalently, one of the forms must have a
square divisor \(d^2\) with all primes of \(d\) above \(Y\) and
\(d\ge B^{\delta/3}\) infinitely often. The estimate above gives no
bound at that scale on the square divisors supported above \(Y\).
