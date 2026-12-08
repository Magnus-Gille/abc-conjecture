# Two moving repeated primes in a fixed-deficit abc triple

Fix \(0<\delta<1\). The number of primitive positive triples \(a+b=c\le X\) with
\[
\operatorname{rad}(abc)\le c^{1-\delta}
\]
and with at most two primes dividing \(abc\) to exponent at least two is
\[
O_{\delta,\varepsilon}\!\left(X^{\frac7{13}(1-\delta)+\varepsilon}\right).
\tag{1}
\]
There is no fixed support restriction and the exponents may vary. The bound combines a continued-fraction gap and a coefficient-uniform determinant estimate. An effective finiteness subfamily and an exact moving-place obstruction are given below.

## Normal form and rational reconstruction

Order \(a\le b\). If \(b\) were squarefree, then \(R=\operatorname{rad}(abc)\ge b\ge c/2\), incompatible with a fixed deficit at large \(c\). If \(c\) were squarefree then \(R\ge c\). Thus both repeated primes are used, one each on \(b,c\). Write
\[
a=A,\quad b=Bp^m,\quad c=Cq^n,\qquad A+Bp^m=Cq^n,\qquad m,n\ge2.
\tag{2}
\]
The five factors \(A,B,C,p,q\) are pairwise coprime and \(A,B,C\) are squarefree. In particular \(R=ABCpq\) exactly. Write \(U=p^m\), \(V=q^n\). Since \(BU\ge CV/2\), the deficit gives
\[
A C^{1+\delta}\le \frac{2U}{pq V^\delta},\qquad
0<\frac VU-\frac BC=\frac A{UC}\le\frac{2}{pqV^\delta C^{2+\delta}}.
\tag{3}
\]
For large enough \(V\), \(B/C\) is a continued-fraction convergent of \(V/U\). The following determinant argument also covers small \(V\) and needs no convention about terminating fractions. Two such fractions \(B/C,B'/C'\) with \(C'\ge C\) have nonzero determinant unless they coincide, in which case both reduced pairs coincide. Their difference has size at least \(1/(CC')\), and as both approximate from one side it is at most \(2/(pqV^\delta C^{2+\delta})\). Thus
\[
 C'\ge (pqV^\delta/2)\, C^{1+\delta}\ge V^\delta C.
\]
Also \(C>U/V\), so (3) implies \(U^\delta<2V/(pq)\) if \(U>V\). In either case \(C\le V^{1/\delta}\) follows from (3). Hence for fixed \(p,q,m,n\) there are at most \(1+\lfloor\delta^{-2}\rfloor\) coefficient triples over all heights. This bound is separate from fixed-prime-support Subspace Theorem bounds, which already give an all-height cardinality estimate when the pair \(p,q\) is fixed but its exponents vary. [Evertse, Theorem 2.1](https://arxiv.org/pdf/1008.2268).

## Counting in a height box

Consider \(c\asymp X\), and fix dyadic sizes for \(A,B,C,p,q\) and exact \(m,n\). Write the logarithms of those sizes to base \(X\) as \(\alpha,\beta,\gamma,u,v\). All constraints in this section allow an additive \(O(1/\log X)\), as the actual values differ from the dyadic sizes by bounded factors. In particular
\[
\beta+mu=1+O(1/\log X),\qquad
\gamma+nv=1+O(1/\log X),\qquad
G+s\le1-\delta+O(1/\log X)
\]
with \(G=\alpha+\beta+\gamma\) and \(s=u+v\). The first two equalities here are deduced from the actual values in the box. When \(m,n\) vary, replacing \(p,q\) by dyadic endpoints costs \(O((m+n)/\log X)\) in those equalities. We use the equalities only for bounded \(m,n\). The last inequality holds with the given \(O(1/\log X)\) for all exponents. Rational reconstruction (3) counts \(O_\delta(X^s)\) points in each box.

A second uniform count fixes \(B,C,q\) and solves for \(p\) within the gap \(0<Cq^n-Bp^m\ll A\), or fixes \(B,C,p\) and solves for \(q\). In the first case, any pair of allowed \(p\)'s would be at distance \(O(Ap/c)\ll X^{-\delta}\), by the mean value theorem and \(Ap\le R\). The same bound holds in the second case with \(Aq\le R\). Here \(A,p,q\) in the big-O bounds may be replaced by their dyadic sizes up to absolute constants. For large enough \(X\), each choice leaves at most one root, and then determines \(A\). The count is therefore
\[
O\bigl(X^{\beta+\gamma+\min(u,v)}\bigr).
\tag{4}
\]
Combining this with \(X^s\), and using \(\min(u,v)\le 1/\max(m,n)+O(1/\log X)\), gives exponent at most \((1-\delta+1/\max(m,n))/2\). To see the bound on the smaller prime weight without using the bounded-exponent equalities, use \(p^m,q^n\ll X\) at their actual values. This handles \(\max(m,n)\ge13/(1-\delta)\) within (1).

For the remaining \(m,n\) there are only finitely many pairs, in terms of \(\delta\). Fix \(A,B,C\) in the box. The coefficient-uniform rectangular determinant estimate gives
\[
\#\{(p,q):Cq^n-Bp^m=A\}
 \ll_{m,n,\varepsilon} X^{\min(u/n,v/m)+\varepsilon}.
\tag{5}
\]
Here is a direct proof. Write \(p=P t\), \(q=Q f(t)\) with \(P=X^u\), \(Q=X^v\), and \(t\in[1,2]\). Then
\[
f(t)=\left(\frac{A+BP^m t^m}{CQ^n}\right)^{1/n}.
\]
The ratios \(BP^m/(CQ^n)\) are bounded above and below by positive constants depending only on \(m,n\), as \(b,c\asymp X\) in this nonempty box. The ratio \(A/(CQ^n)\) is bounded above and tends to zero with \(X\). Thus \(f\) and every fixed number of its derivatives are uniformly bounded on \([1,2]\). The analogous graph solved for \(p\) is uniformly smooth as well, because the small subtractive term is \(O_{m,n}(X^{-\delta})\).

Take \(k n\) monomials \(p^i q^j\), \(0\le i<k,\ 0\le j<n\), with \(k\) fixed large in terms of \(m,n,\varepsilon\). After taking out the factors \(P^iQ^j\), divide the determinant of the monomial columns by the Vandermonde factor in the normalized parameters. The divided differences are uniformly bounded by the derivative bounds. Thus over an interval of length \(L\) this integer determinant is
\[
O_{m,n,k}\bigl(
P^{nk(k-1)/2}Q^{kn(n-1)/2}
 L^{nk(nk-1)/2}\bigr).
\]
The exponent of \(P\) divided by the exponent of \(L\) is at most \(1/n\), and the corresponding ratio for \(Q\) is \(O_n(1/k)\). Taking \(L\asymp X^{-u/n-\varepsilon}\) with large enough fixed \(k\) makes the determinant less than one. Hence all points on this interval lie on a nonzero auxiliary polynomial of degree in \(q\) less than \(n\), of total degree bounded in terms of \(m,n,\varepsilon\). The defining curve is absolutely irreducible because \(A+Bp^m\) has simple roots. For example the corresponding polynomial in \(q\) is Eisenstein over the DVR of \(\mathbb C(p)\) at any of those roots. Bézout gives \(O_{m,n,\varepsilon}(1)\) intersections per interval. Covering \([1,2]\) and then swapping \(p,q\) proves (5). Compare the general [rectangular affine estimate in Browning–Heath-Brown](https://arxiv.org/abs/math/0506497).

Combining the fixed-coefficient count and rational reconstruction gives the exponent
\[
\min\bigl(s,G+\min(u/n,v/m)\bigr)
 \le\min\bigl(s,1-\delta-s+s/(m+n)\bigr)+O(1/\log X).
\]
The maximum over \(s\ge0\) is \((1-\delta)(m+n)/(2(m+n)-1)\), bounded by \((7/13)(1-\delta)\) for \(m+n\ge7\).

The remaining small pairs are as follows, up to swapping the labels of the two high coordinates.

- For \((2,3)\), the constraints give \(u+2v\ge1+\delta+\alpha\) and \(v\le1/3+O(1/\log X)\), so \(s\ge2/3+\delta+\alpha+O(1/\log X)\). Formula (5) has fiber exponent at most \(v/2\le1/6+O(1/\log X)\). Thus \(G+v/2\le1/2-2\delta-\alpha+O(1/\log X)\), within (1).
- For \((2,2)\) or \((2,4)\), fixed \(A,B,C\) gives the norm equation \((C Q_0)^2-BC P_0^2=AC\), where \(P_0=p^{m/2},Q_0=q^{n/2}\). If \(BC>1\), the number of integral ideals of norm \(AC\) in this quadratic field is at most \(\tau(AC)^2\). Generators over a fixed ideal with positive first embedding \(CQ_0+P_0\sqrt{BC}\le2X\) differ by units. The fundamental positive unit has size bounded below by an absolute constant \(>1\), so at most \(O(\log X)\) powers occur for each ideal. A generator determines the positive \(P_0,Q_0\). If \(BC=1\), direct factorization bounds the number by \(\tau(A)\). Thus the fixed-coefficient fiber is \(O_\varepsilon(X^\varepsilon)\).
- For \((3,3)\), the binary cubic \(Cq^3-Bp^3\) has three distinct linear factors over its splitting field, whose degree is at most six. The uniform Thue bound gives \(O(C_0^{1+\omega(A)})=O_\varepsilon(X^\varepsilon)\) solutions with \(A,B,C\) fixed, for an absolute \(C_0\). The same argument covers any common bounded exponent divisor \(k\ge3\) by using roots \(p^{m/k},q^{n/k}\) and a constant depending on \(k\). [Evertse–Győry, Theorem 6 and §4](https://ir.cwi.nl/pub/1828/1828D.pdf).

The \(X^\varepsilon\) fibers yield \(\min(s,G)\le(1-\delta)/2\), and powers of \(\log X\) cover all dyads and exponent choices. Summing height dyads proves (1). If \(\gcd(m,n)>1\), the improved exponent \((1-\delta)/2\) applies across the entire subfamily: even-even uses the norm count directly, bounded common divisor at least three uses Thue, and if the common divisor is at least \(4/(1-\delta)\), then \(s\le1/m+1/n+O(1/\log X)\) suffices without the fiber bound.

## Effective restrictions and instances of finiteness

Put \(h=\log c\) and \(H_0=\max(1,\log B,\log C)\). The archimedean logarithm estimate applied to \(b/c=(B/C)p^m q^{-n}\), grouping the cofactor quotient as one rational generator, gives
\[
\delta h+\log(BCpq)\le \log(c/A)
 \ll (\log p)(\log q) H_0\log(2h).
\tag{6}
\]
The height of \(B/C\) is \(\max(\log B,\log C)\), and when it equals 1 that generator is omitted. Thus for fixed \(\theta_1,\theta_2,\rho\ge0\) with \(\theta_1+\theta_2+\rho<1\), there are effectively finitely many hits satisfying \(\log p\ll h^{\theta_1}\), \(\log q\ll h^{\theta_2}\) and \(H_0\ll h^\rho\), with fixed constants in these assumptions. Both repeated primes and all cofactor supports may vary. [Pastén, Theorem 2.1](https://arxiv.org/html/2312.03566#S2.SS1), [Matveev's effective general bound](https://doi.org/10.1070/im2000v064n06ABEH000314).

When \(B=C=1\), the weighted two-logarithm estimate makes the logarithmic factor in (6) a constant times \(\log^2(2+h/(\log p\log q))\). Indeed the weight parameter is \(O(m/\log q+n/\log p)=O(h/(\log p\log q))\). Thus if \(\log p\log q=o(h)\), the upper bound is \(o(h)\) and no fixed deficit occurs eventually. This counts both bases as moving. [Laurent, Corollary 1](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/133/4/82485/linear-forms-in-two-logarithms-and-interpolation-determinants-ii).

There are also exact unit cases with a cyclotomic bound. If \(A=C=1\), so \(b=q^n-1\), and \(p\) is odd, let \(d=\operatorname{ord}_p(q)\mid n\). Then the entire \(p\)-part of \(q^d-1\) divides \(\Phi_d(q)\), and LTE contributes at most \(v_p(n/d)\) beyond it. The identity \(\log \Phi_d(q)=\phi(d)\log q+O(1)\) is uniform in \(q,d\) by the absolutely convergent expansion of the Möbius product. Since \(\phi(d)\le\phi(n)\) for \(d\mid n\), one has
\[
\log R\ge(n+1-\phi(n))\log q-O(\log(2n)).
\]
Thus \(\phi(n)/n\to0\) forces \(\log R\ge(1-o(1))h\). If \(p=2\), LTE instead gives \(2^m\le(q+1)n\), hence \(R\gg c/n\gg c/\log c\). If \(A=B=1\), so \(c=1+p^m\), the parallel argument at an odd \(q\) uses \(d=\operatorname{ord}_q(p)\mid2m\) with \(d\nmid m\), giving \(\log R\ge(m+1-\phi(2m))\log p-O(\log(2m))\). It likewise handles \(\phi(2m)/m\to0\), and the LTE bound at \(q=2\) is stronger. These statements use the exact assumption of no third repeated prime.

## Why moving-target and local interpolation arguments stop

For the primitive vector \((a,c)\), the usual two-dimensional Subspace Theorem formulation gains depth \(\log(c/a)\) at the real place, \(m\log p\) at \(p\), and \(n\log q\) at \(q\). Their sum is
\[
\log\frac{bc^2}{ABC}\ge (2+\delta)h+\log(pq)-\log 2.
\]
If a fixed set \(S\) of places omits either repeated prime, this depth sum with \(S\) is at most \(2h+O_S(1)\): real depth and the single retained repeated depth are each at most \(h\), and every other finite contribution in \(S\) has exponent one. Thus simply varying the linear forms at fixed places gives no strict inequality to use. Moving forms on the coefficient point \((A,B,C)\) require terms such as \(p^m,q^n\), whose heights are at least \(\delta h-O(1)\), since \(B,C\le R\) and \(b,c\asymp c\). This fails the small-coefficient hypothesis, and the additive identity itself gives a linear relation over the field generated by those moving forms. [Vojta, Theorem 7.6](https://library.slmath.org/books/Book37/files/vojta.pdf).

At any fixed 2-adic precision one can even interpolate an actual triple by an infinite family of the opposite archimedean size. For any \(N\ge2\), take \(K\) divisible by \(30\cdot2^N\) and use
\[
(2+31 Kt)+25(1+2Kt)=27(1+3Kt).
\]
These triples are primitive because \(3(1+2Kt)-2(1+3Kt)=1\), and the cofactors avoid 3 and 5. The three cofactor forms are simultaneously squarefree for a positive density of positive integers \(t\): at primes outside \(K\) and the slopes, at most three residue classes modulo the prime square are excluded, and at the fixed primes no local square obstruction occurs. The large prime-square tail contributes \(O(T/Y+\sqrt T)\) up to \(t\le T\) for primes above \(Y\), by summing the root counts in the three linear forms. Thus each precision neighborhood of \(2+25=27\) contains infinitely many triples with precisely the same repeated prime powers, but with radical asymptotic to a positive constant times \(t^3\) and \(c\) linear in \(t\). The polynomial abc theorem applies to a polynomial identity on a fixed parameter curve. Local analytic interpolation of exponents and coefficients does not provide such a parameter curve with simultaneous control of the real height and the radical.

Even the pure case \(B=C=1\) and exponents \(\{2,3\}\) contains the question of excluding prime-base Hall gaps that are squarefree:
\[
0<|q^3-p^2|\ll c^{1/6-\delta}.
\]
This explains a remaining unconditional finiteness barrier. The bound (1) controls their number along with the wider two-repeat family. [Elkies on Hall gaps](https://arxiv.org/abs/math/0005139).

