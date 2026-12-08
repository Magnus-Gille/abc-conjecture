# A lower bound for Pastén’s small derivations at exponent \(1/4\)

For every fixed \(B>0\), there are infinitely many primitive positive triples \(a+b=c\), with \(a,b>1\), for which every nondegenerate Pastén derivation satisfies

\[
\|\psi\|>B c^{1/4}.
\]

The triples have the form \(p^2+Kq^2=r\), where \(p,q,r\) are primes and \(K=4^m\) is fixed for a given \(B\). In particular, the inequality in Pastén’s Small Derivatives Conjecture fails if its exponent is required to be \(1/4\). The construction gives an unbounded factor above \(c^{1/4}\) along a sequence. It gives no fixed power above \(1/4\).

We use the convention \(d_\psi(n)=\sum_{\ell\mid n}v_\ell(n)(n/\ell)\psi(\ell)\), with integer prime values and supremum norm. A derivation is additive on the triple if \(d_\psi(a)+d_\psi(b)=d_\psi(c)\). Nondegeneracy means \(ad_\psi(b)-bd_\psi(a)\ne0\). [Pastén, §2 and Conjecture 3.9](https://arxiv.org/abs/2106.16165).

## A prime-producing family

Fix \(K=4^m\), \(m\ge1\). For \(Y\to\infty\) with \(K\) fixed, let \(\mathcal P_K(Y)\) be the ordered pairs \(p,q\in[Y,2Y]\) for which \(p,q,r=p^2+Kq^2\) are prime. Then

\[
\#\mathcal P_K(Y)\ge c_*\frac{Y^2}{(\log Y)^3}
\tag{1}
\]

for an absolute \(c_*>0\) once \(Y\) is sufficiently large in terms of \(K\). Indeed, choose a single smooth weight \(W\ge0\), \(W\le1\), supported in \((1,2)^2\) with positive integral. Green and Sawhney’s Theorem 1.1 applies since \(K\equiv4\bmod 6\). It gives a weighted von Mangoldt count with main term \(\kappa_KY^2\int W\) and error \(o_K(Y^2)\). Its local factor formula gives \(\kappa_K=\kappa_4>0\) for these \(K\). At each odd prime the symbols \((-K\mid \ell)\) and \((-4\mid\ell)\) are equal, and the factors at 2 also agree. [Green and Sawhney, Theorem 1.1](https://arxiv.org/html/2410.04189v3#Thmtheorem1).

For completeness, terms with either of the first two arguments a proper prime power contribute at most \(O_K(Y^{3/2}(\log Y)^4)=o(Y^2)\). There are \(O_K(Y\log Y)\) proper prime powers at most \((4+4K)Y^2\). Each prime power \(\ell^e\) has at most \(4(e+1)\) ordered signed representations by \(x^2+y^2\), from unique factorization in \(\mathbb Z[i]\). This bounds its representations by \(p^2+Kq^2=p^2+(2^mq)^2\) too. With the von Mangoldt weights, all such output prime powers contribute \(O_K(Y(\log Y)^5)=o(Y^2)\). For prime inputs the three weights are at most \(C(\log Y)^3\) with \(C\) absolute once \(Y\ge K\). These estimates prove (1) with \(c_*\) independent of \(K\). The size at which (1) starts may depend on \(K\).

## The integer lines from small derivatives

For \(Y>2\), a pair counted in (1) has distinct odd primes \(p,q\), since equality would make \(r\) composite. Also \(r>p,q\). Thus the triple is primitive. Suppose it has a nondegenerate derivation of norm at most \(T=O_{K,B}(\sqrt Y)\). Additivity is

\[
2p\psi(p)+2Kq\psi(q)+mKq^2\psi(2)=\psi(r).
\tag{2}
\]

The other terms have total absolute value \(O(KYT)\). If \(\psi(2)\ne0\), its term has absolute value at least \(mKY^2\). Thus \(\psi(2)=0\) for all sufficiently large \(Y\) in terms of \(K,B\). Now \(w=\psi(r)/2\) is an integer. The two terms \(p\psi(p)\) and \(Kq\psi(q)\) must be nonzero and have opposite signs. In the case both vanish, additivity and \(\psi(2)=0\) give degeneracy. In the case just one vanishes, or both have the same sign, their sum has absolute value at least \(Y>T/2\). Negating the derivation if needed, put \(u=\psi(p)>0\) and \(v=-\psi(q)>0\). Then

\[
up-Kvq=w,\qquad |w|\le T/2,\qquad 1\le u,v\le T.
\tag{3}
\]

Write \(d=\gcd(u,Kv)\), \(a=u/d\), \(b=Kv/d\), and \(h=w/d\). Thus \(\gcd(a,b)=1\), \(h\) is an integer, and \(ap-bq=h\). The case \(h=0\) cannot occur. The prime \(p\) would divide \(b\), whereas both \(a,b=O(T/d)=o(Y)\), by (3) and \(p,q\in[Y,2Y]\). More explicitly, (3) shows \(Kv\asymp u\) with absolute constants, since \(T=o(Y)\). So \(a\asymp b\), \(\max(a,b)\ll T/d\), and \(0<|h|\le T/d\). Finally,

\[
K_d\mid b,\qquad K_d=K/\gcd(K,d),
\tag{4}
\]

since \(K\mid db\). Both \(K\) and \(K_d\) are powers of 2.

## Uniform sieve bound on a line

Consider coprime positive \(a,b\) with \(\max(a,b)\asymp J\), and an integer \(h\ne0\). The solutions to \(ap-bq=h\) are \(p=p_0+bj\), \(q=q_0+aj\) with \(j\in\mathbb Z\). The constraints \(p,q\in[Y,2Y]\) place \(j\) in an interval of length \(O(Y/J)\). Put

\[
D=2ab|h|(b^2+Ka^2),\qquad F(n)=\prod_{\ell\mid n}\left(1+\frac{C_0}{\ell}\right),
\]

where a sufficiently large numerical \(C_0\) is fixed once below. The number of solutions on this line with \(p,q,p^2+Kq^2\) prime is

\[
\ll \frac{Y}{J(\log Y)^3}F(D),
\tag{5}
\]

with absolute implied constant in the range \(1\le J\ll T\), once \(Y\) is sufficiently large in terms of \(K,B\).

To verify (5), sieve only at primes \(\ell\nmid D\). The two linear forms in \(j\) have nonzero leading coefficients and distinct roots there. They cannot share a root because then \(h=ap-bq\) would vanish modulo \(\ell\). The quadratic \(p^2+Kq^2\) has nonzero leading coefficient \(b^2+Ka^2\) and discriminant \(-4Kh^2\). Because \(K\) is an even square and \(\ell\nmid D\), its root count is \(1+\chi_{-4}(\ell)\). Its roots are distinct from the roots of the linear forms. For instance, if \(p=0\) and \(p^2+Kq^2=0\) then \(q=0\), again impossible. The product therefore vanishes on exactly \(\rho(\ell)=3+\chi_{-4}(\ell)\) classes at every sieving prime. These counts obey \(0<\rho(\ell)<\ell\) even at 3 and 5. Any prime where a polynomial can reduce identically to zero is omitted with the other primes dividing \(D\). Omission only increases the sieve count.

Here is a direct uniform Selberg upper bound. Pad the interval in \(j\) to a length \(L\asymp Y/J\), and put \(z=L^{1/4}\). The three target primes all exceed \(z\). For squarefree \(f\) composed of good primes at most \(z\), use \(g(f)=\rho(f)/f\) with multiplicative \(\rho\). The number for which \(f\) divides the polynomial product is \(Lg(f)+O(\rho(f))\), by CRT and residue class counting. All finitely many sums below range over squarefree products of the good primes at most \(z\), with the specified upper bound on the product. Define

\[
H(f)=\prod_{\ell\mid f}\frac{g(\ell)}{1-g(\ell)},\qquad G(z)=\sum_{f\le z}H(f).
\]

The Selberg weights have \(\lambda_1=1\), \(|\lambda_e|\le1\), support \(e\le z\), and satisfy

\[
\sum_{e,f\le z}\lambda_e\lambda_f g([e,f])=1/G(z).
\]

For clarity, this follows by setting \(y_u=\sum_{u\mid e}\lambda_e g(e)\). The quadratic form is \(\sum_u y_u^2/H(u)\), since \(g([e,f])=g(e)g(f)/g((e,f))\) and \(1/g(k)=\sum_{u\mid k}1/H(u)\). Choose \(y_u=\mu(u)H(u)/G(z)\) for \(u\le z\), zero otherwise, and invert over multiples to obtain the weights. This gives \(\lambda_1=1\). In the expression for \(|\lambda_e|\), the numerator is \(\sum_{v\mid e}H(v)\sum_{j\le z/e,(j,e)=1}H(j)\), which is at most \(G(z)\) since all products \(vj\) are distinct and at most \(z\). Squaring the weighted sieve sum gives the bound

\[
\frac{L}{G(z)}+O\!\left(\sum_{f\le z^2}3^{\omega(f)}\rho(f)\right)
=\frac{L}{G(z)}+O(L^{1/2+o(1)}),
\]

uniformly, using \(\rho(f)\le4^{\omega(f)}\) and \(12^{\omega(f)}\ll_\epsilon f^\epsilon\) for each fixed \(\epsilon>0\).

To bound \(G(z)\) from below, take a small absolute \(\delta>0\) and use only the good primes at most \(z^\delta\). Under the probability measure on squarefree products of those primes with weights proportional to \(H(f)\), individual primes are included independently with probability \(\rho(\ell)/\ell\). The expectation of \(\log f\) is at most \(4\sum_{\ell\le z^\delta}(\log\ell)/\ell\ll\delta\log z\). With \(\delta\) small enough, at least half of the weight has \(f\le z\). Therefore

\[
G(z)\ge \frac12\prod_{\substack{\ell\le z^\delta\\\ell\nmid D}}\left(1-\frac{3+\chi_{-4}(\ell)}{\ell}\right)^{-1}
\gg\frac{(\log L)^3}{F(D)}.
\]

The last estimate is Mertens’ theorem and the bounded partial sums of \(\sum_\ell\chi_{-4}(\ell)/\ell\). Omitted odd primes cost at most \(1+C_0/\ell\) each, with an absolute \(C_0\), since the root density is \(3+\chi_{-4}(\ell)\) at the retained odd primes. The prime 2 never enters the product. The implied constants are absolute. For \(J\ll T=O_{K,B}(\sqrt Y)\), we have \(\log L\gg\log Y\) with an absolute coefficient once \(Y\) is large in terms of \(K,B\), and the error is absorbed into \(L/(\log L)^3\). This proves (5).

## Averaging the omitted-prime factor

For any fixed integer \(s\ge1\), expand

\[
F(n)^s=\sum_{e\mid n}g_s(e),\qquad g_s(e)\le C_s^{\omega(e)}/e\quad(e\text{ squarefree}),
\]

with \(g_s(e)=0\) otherwise. This gives bounded mean for \(F(n)^s\) on \(1\le n\le Z\), since \(\sum_e C_s^{\omega(e)}/e^2\) converges. The same uniform bound holds for \(F(K_d n)^s\) because \(K_d\) is a power of 2 and \(F(K_d n)\le F(2)F(n)\).

We also need the quadratic mean. For \(J\ge K^2\), fix any power of 2 denoted \(k\le K\). On the rectangle \(1\le a\le2J\), \(b=kb_0\) with \(1\le b_0\le2J/k\), we have

\[
\sum_{a,b_0}F(k^2b_0^2+Ka^2)^s\ll_s J^2/k,
\tag{6}
\]

with constant independent of \(K,k,J\). The factor from 2 is bounded by \(F(2)^s\), so expand using odd squarefree divisors \(e\). For \(e\le J/k\), the number of roots modulo \(e\) of \(k^2b_0^2+Ka^2=0\) is at most \(2^{\omega(e)}e\), because modulo each odd prime and for each \(a\) there are at most two possible \(b_0\), using invertibility of \(k\). CRT and the rectangle count bound the number of pairs by \(O((J^2/k)2^{\omega(e)}/e)\). The weighted sum over \(e\le J/k\) is therefore \(O_s(J^2/k)\). For larger \(e\), for each value \(n=k^2b_0^2+Ka^2\ll KJ^2\ll J^{5/2}\), Rankin's trick gives

\[
\sum_{\substack{e\mid n\\e>J/k}}g_s(e)
\le (J/k)^{-1/2}\prod_{\ell\mid n}(1+C_s/\sqrt\ell)
\le J^{-1/4}\exp(O_s(\sqrt{\log J})).
\]

Indeed, \(J/k\ge\sqrt J\), and the sum of the reciprocal square roots of distinct prime divisors of \(n\) is \(O(\sqrt{\log J})\) by numbering them in increasing order and using \(\omega(n)=O(\log J)\). The last display is bounded uniformly, which proves (6). No coprimality constraint on \(a,b\) was needed for this upper bound.

For a dyadic range \(J\le\max(a,b)<2J\), with \(J\ge K^2\) and \(k\mid b\), let \(h\) range over \(0<|h|\le Z\). By submultiplicativity and Hölder with exponent four, (6) and the one-dimensional estimates give

\[
\sum_{a,b,h}F(2ab|h|(b^2+Ka^2))\ll J^2 Z/k.
\tag{7}
\]

To see the uniformity, enlarge to the rectangle \(a\le2J\), \(b=kb_0\le2J\), \(0<|h|\le Z\), and multiply the four fourth-moment bounds for \(F(a),F(b),F(|h|),F(b^2+Ka^2)\). Each is \(O(J^2Z/k)\). For \(Z<1\) the sum is empty.

## Completing the count

For each gcd \(d\) from (3), apply (5) and (7) with \(k=K_d\), \(Z=T/d\), and dyadic \(J\ll T/d\) with \(J\ge K^2\). The total for that \(d\) is

\[
\ll\frac{Y}{(\log Y)^3}\frac{(T/d)^2}{K_d},
\]

since the sum of the dyadic \(J\) up to \(O(T/d)\) is \(O(T/d)\). The sum over positive \(d\) introduces the factor

\[
\sum_{d\ge1}\frac1{d^2K_d}
=\frac1K\sum_{d\ge1}\frac{\gcd(K,d)}{d^2}\ll\frac1K.
\]

For the last inequality write \(d=2^j d_0\) with \(d_0\) odd, and bound the \(j\)-sum by \(\sum_{j\ge0}2^{-j}\). For dyadic \(J<K^2\), forget \(d\) and count each primitive line once. There are \(O_K(1)\) possible directions, and (5) together with the bounded mean of \(F(|h|)\) gives \(O_K(YT/(\log Y)^3)\). This is lower order as \(Y\to\infty\) for \(T=O_{K,B}(\sqrt Y)\). Combining the two ranges, the number of pairs with a nondegenerate derivation of norm at most \(T\) is bounded by

\[
C_*\frac{YT^2}{K(\log Y)^3}+o_{K,B}\!\left(\frac{Y^2}{(\log Y)^3}\right),
\tag{8}
\]

where \(C_*\) is absolute. Any multiplicity from the derivative coefficients or primitive lines increases this upper bound and has no effect on its use.

Take \(T=B(5K)^{1/4}\sqrt Y\). Then \(T\ge B r^{1/4}\) on this box. First choose a fixed \(K=4^m\) sufficiently large that \(C_*B^2\sqrt5/\sqrt K<c_*/2\). Then let \(Y\) be large in terms of \(B,K\). By (1) and (8), a positive fraction of the prime pairs remain. Disjoint increasing boxes give the asserted infinitude.

## A shorter argument and its limitation

For \(K=4\) one can count the bad pairs without the line sieve. For each \(1\le u\le T\), there are \(O(u)\) comparable choices of \(v\). For each such choice and each prime \(q\in[Y,2Y]\), the inequality in (3) allows \(O(1+T/u)\) integers \(p\). The prime number theorem gives \(O(YT^2/\log Y)\) bad pairs. Comparing with (1) yields norm \(\gg c^{1/4}/\log c\) infinitely often and excludes every fixed exponent below \(1/4\). The simpler count loses two logarithms relative to the pair density at \(T\asymp\sqrt Y\). Merely taking a large fixed \(K\) cannot absorb that loss as \(Y\to\infty\). The uniform line sieve above recovers all three prime densities and gives the endpoint.
