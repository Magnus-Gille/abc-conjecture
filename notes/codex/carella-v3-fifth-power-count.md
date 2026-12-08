# Low-radical integers just above fifth powers

2026-11-29. Follow-up to the [Carella v3 audit](carella-v3-audit.md).
Here `rad(n)` is the product of the distinct primes dividing `n`.

## An upper bound that uses the windows

Let \(R=R(P)\ge1\). Count pairs of integers \((p,c)\) with
\[
P\le p\le 2P,\qquad p^5<c\le p^5+p^3,\qquad
\gcd(p,c)=1,\qquad \operatorname{rad}(c)\le R.
\]
Their number is at most
\[
\bigl(P^{7/10}+R P^{-1/10000}\bigr)P^{o(1)}.
\]
The \(o(1)\) is uniform in \(R\). With Carella's cutoffs,
\(R=P^{5/7+o(1)}\) works uniformly on the dyadic prime range. The bound
then becomes \(P^{5/7-1/10000+o(1)}\). Infinitude of hits still requires
an argument beyond this bound.

### Counting supports

Uniformly in \(S\ge1\), the number of \(m\le C P^5\) with
\(\operatorname{rad}(m)\le S\) is at most \(S P^{o(1)}\), for each
fixed \(C\). The integer radical determines the support. The product
of \(k\) distinct primes is at least \((k+1)!\), so its size forces
\(k=O(\log P/\log\log P)\). For a fixed support the positive exponent
vector has sum at most \(M=\lfloor\log(CP^5)/\log 2\rfloor\), giving
at most \(\binom{M}{k}\) vectors. For \(k\ge1\), this is at most
\((eM/k)^k=P^{o(1)}\) uniformly in the stated range of \(k\).
The empty support has one vector. This proves the count.

Because \((p+1)^5>p^5+p^3\), each \(c\) belongs to at most one window.
The support count therefore handles \(\operatorname{rad}(c)\le P^{7/10}\)
with at most \(P^{7/10+o(1)}\) pairs.

### Selecting a block of equal prime exponents

Write \(c=\prod_{j\ge1} C_j^j\), where \(C_j\) is the product of primes
occurring to exponent exactly \(j\) in \(c\). The \(C_j\) are squarefree
and pairwise coprime. Since each \(\log C_j\ge0\),
\[
\log\operatorname{rad}(c)
\le \frac{\log c}{14}
   +\sum_{j=1}^{13}(1-j/14)\log C_j.
\]
The positive weights sum to \(13/2\). Since \(\log c\le5\log P+O(1)\),
when \(\operatorname{rad}(c)>P^{7/10}\) at least one \(j\le13\) satisfies
\(\log C_j\ge (24/455)\log P-O(1)\). Select a dyadic interval
\((T,2T]\) containing \(t=C_j\). For large \(P\) we have \(T\ge P^{1/20}\).
For each \((j,T)\), write \(c=m t^j\). Since
\(\operatorname{rad}(c)=t\operatorname{rad}(m)\), the support count gives
at most \((R/T)P^{o(1)}\) choices of \(m\). If \(R<T\), no such choice
occurs.

### Counting near-integer roots for a fixed cofactor

For a cofactor \(m\) admitting a hit in \((T,2T]\), the function
\(f(t)=m^{1/5}t^{j/5}\) is \(\asymp P\) throughout the interval.
At every hit the mean value theorem gives
\(0<f(t)-p\le 1/(5p)\le 1/(5P)\).

If \(5\mid j\), put \(d=t^{j/5}\). The fractions \(p/d\) are reduced
because \(d\mid c\), and each lies strictly below \(m^{1/5}\) within
\(1/(5Pd)\). Two distinct such fractions are spaced by at least
\(1/(d_1d_2)\). Their difference would be at most
\(1/(5P\min(d_1,d_2))\), contradicting \(d_i\le f(t_i)\le 2P+1<5P\).
Each reduced fraction determines its denominator and hence \(t\), so
there is at most one hit.

If \(5\nmid j\), let \(k=22\), \(H=\lfloor P^{1/20}\rfloor\), and
\(\mathrm e(u)=\exp(2\pi i u)\). For \(1\le h<H\), the \(k\)-th
derivative of \(hf\) has constant sign and magnitude
\(\asymp hP/T^k\) on \([T,2T]\). Translate the interval to \([0,T]\)
and reverse the phase sign if needed. Heath-Brown's Theorem 1, with
\(\epsilon=10^{-6}\) and \(\lambda\asymp hP/T^k\), gives
\[
\frac1T\left|\sum_{T<t\le2T}\mathrm e(hf(t))\right|
\ll T^\epsilon\left(
  \lambda^{1/(k(k-1))}+T^{-1/(k(k-1))}
  +T^{-2/(k(k-1))}\lambda^{-2/(k^2(k-1))}\right).
\]
The first two terms in parentheses are \(O(P^{-1/9240})\), using
\(T\ge P^{1/20}\) and \(h\le P^{1/20}\). The last term is
\(O((hP)^{-2/(22^2\cdot21)})\) after cancellation of the powers of
\(T\). With \(T\ll P^5\), the entire bound is \(O(P^{-1/10000})\).
[Heath-Brown, Theorem 1](https://arxiv.org/pdf/1601.04493v3#page=3)

The nonnegative Fejér kernel
\(K_H(u)=H^{-1}|\sum_{r=0}^{H-1}\mathrm e(ru)|^2\) is
\(\gg H\) at distance at most \(1/(5P)\) from an integer. Its expansion
has constant coefficient one and coefficients of magnitude at most one
at frequencies \(0<|h|<H\). Thus the number of hits is
\(\ll T/H+T P^{-1/10000}\ll T P^{-1/10000}\).
The same estimate holds in the rational-spacing case since
\(T\ge P^{1/20}\). Multiply by the cofactor bound and sum over
\(j\le13\) and \(O(\log P)\) dyadic intervals. This proves the upper
bound.

## Why the global candidate exponent alone cannot improve

Use the Carella cutoffs at \(X\), writing \(L=\log\log X\),
\(y=X^{1/(7L)}\), and \(k=\lfloor L+3\sqrt L\rfloor-1\).
For every \(k\)-element subset of the odd primes at most \(y\), take
its product \(m\). Since \(m\le y^k<X\) for large \(X\), there is a
unique integer \(v\ge1\) with \(X<2^v m\le2X\). The resulting integers
have different odd parts and satisfy the two Carella cutoffs. If
\(M=\pi(y)-1\), the prime number theorem gives
\(\log M=\log y-O(\log\log y)\), so
\(\log\binom{M}{k}\ge k\log(M/k)=(1/7+o(1))\log X\).
The global exponent \(1/7\) is attained up to \(o(1)\), even inside
\((X,2X]\). The upper bound for the fifth-power windows uses their
locations to gain the extra power of \(P\).
