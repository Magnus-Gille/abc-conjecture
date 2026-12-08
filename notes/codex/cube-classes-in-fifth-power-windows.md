# Cube classes in a prime fifth-power window

Let \(A,B\) be coprime positive cube-free integers and let \(P\ge 32\). The number of primitive hits
\[
P\le p\le 2P,\qquad
c=A u^3=p^5+B w^3,\qquad
0<B w^3\le p^3,\qquad p\text{ prime},\quad u,w>0
\]
is at most
\[
 625\cdot 5^{3\omega(A)}
 \left|\operatorname{Cl}\!\left(\mathbb Q(\sqrt[3]{A^2B})\right)[5]\right|
 \tag{1}
\]
when \(A^2B\) is not a cube. Here primitive means \(\gcd(p,c)=1\). In the split case \(A=B=1\) there are no hits with \(p\ge 5\). The constants in (1) are independent of the field, the ideal representatives and its units.

In particular, imposing \(\operatorname{rad}(AB)\le X\) and summing (1) gives
\[
 \#\{(p,c)\}\ll_\varepsilon X^{19/10+\varepsilon}.
 \tag{2}
\]
This gives a power saving over the distinct-prime bound \(P^{10/21+o(1)}\) when \(X\le P^{100/399-\eta}\) for fixed \(\eta>0\). The same result applies to \(g=c-p^5=U z^3\) with \(U\) supported on a fixed finite prime set and with a growing squarefree support for the cube-free core \(A\) of \(c\). Indeed reduce the exponents of \(U\) modulo three, absorb the third powers into \(z\), and sum over the finitely many possible \(B\). For instance, \(z\) can be an arbitrary power of a moving prime. For each fixed pair \(A,B\), Darmon–Granville gives finiteness over all heights because \(1/3+1/3+1/5<1\). Inequality (1) is uniform as the coefficients vary with \(P\).

## The ideal over the prime fifth base

Primitivity gives pairwise coprimality of the three coordinates and hence \(\gcd(p,3ABuw)=1\) when \(P\ge32\). Write \(K=\mathbb Q(\theta)\), \(\theta^3=A^2B\), and \(\gamma=Au-w\theta\). The polynomial \(T^3-A^2B\) is irreducible unless \(A=B=1\). The signed norm is
\[
 N_{K/\mathbb Q}\gamma=A^3u^3-A^2Bw^3=A^2p^5.
\]
Since \(p\nmid 3AB\), it divides neither the discriminant of the order \(\mathbb Z[\theta]\) nor its index in \(\mathcal O_K\). In the factorization of \((p)\), only the factor belonging to the linear root \(Au/w\pmod p\) can divide \(\gamma\). That factor does occur, because the norm is divisible by \(p\), and gives a degree-one ideal \(\mathfrak p\) of norm \(p\). Its valuation in \((\gamma)\) is exactly five. Thus
\[
 (\gamma)=\mathfrak b\mathfrak p^5,\qquad N\mathfrak b=A^2 .
\]
There are at most \(5^{3\omega(A)}\) options for \(\mathfrak b\). Over a prime dividing \(A\) there are at most three prime ideals, and the valuation at each is bounded by \(2v_\ell(A)\le4\). This count permits \(\gcd(A,u)>1\).

Fix \(\mathfrak b\) and one class \(j=[\mathfrak p]\) solving \(j^5=[\mathfrak b]^{-1}\). There are at most \(\lvert\operatorname{Cl}(K)[5]\rvert\) such classes. Choose an integral representative \(I\) of \(j^{-1}\). For a hit let \((z)=I\mathfrak p\), so \(z\in I\), \(|N(z)|=N(I)p\), and \(\gamma/z^5\) generates the fixed fractional ideal \(\mathfrak b I^{-5}\). Fix representatives \(\rho\) for generators of this fractional ideal modulo fifth powers of units. The cubic field has one real and one complex place, so there are five possibilities. After absorbing a unit into \(z\), we have \(\gamma=\rho z^5\). No integrality or height bound on the fractional generator \(\rho\) is needed, and
\[
 |N(\rho)|=A^2/N(I)^5.
 \tag{3}
\]

## One hit in a dyad for each branch

List the three embeddings \(\sigma_j\) into \(\mathbb C\) so \(\sigma_j(\theta)=\theta\zeta_3^j\). Use
\[
 s=(B w^3/c)^{1/3}\in(0,P^{-2/3}],\qquad
 T=(Au)^{1/5}=A^{2/15}c^{1/15},\qquad f_j(s)=(1-s\zeta_3^j)^{1/5}
\]
with the binomial-series branch \(f_j(0)=1\). Then \(\sigma_j(\gamma)=T^5(1-s\zeta_3^j)\). Fix one fifth root \(\kappa_j\) of each \(\sigma_j(\rho)\). The ratios \(\kappa_j\sigma_j(z)/(T f_j(s))\) are fifth roots of unity, so further split into at most \(5^3\) possibilities. On one such branch, constants \(\lambda_j\) give normalized coordinates \(z_j^\ast=\lambda_j\sigma_j(z)=T f_j(s)\), with \(|\lambda_j|=|\sigma_j(\rho)|^{1/5}\).

For two hits on this branch let \(W\) be the product of the three raw minors
\[
 W=\prod_{0\le i<j\le 2}
 \bigl(\sigma_i(z_1)\sigma_j(z_2)-\sigma_j(z_1)\sigma_i(z_2)\bigr).
\]
In a normal closure \(L\) of \(K\), each minor belongs to \(\sigma_i(I)\sigma_j(I)\mathcal O_L\). Their product therefore belongs to \((N(I))^2\mathcal O_L\), using \(\prod_j\sigma_j(I)\mathcal O_L=N(I)\mathcal O_L\). This identity follows by taking the ideal norm from \(L\) to \(\mathbb Q\) of \(I\mathcal O_L\): each embedding of \(K\) occurs \([L:K]\) times in the product and equality of that power of two ideals implies equality. Galois permutes the three embeddings and sends \(W\) to \(W\) or \(-W\). If \(W\ne0\), the product formula for the norm of the nonzero algebraic integer \(W/N(I)^2\) yields \(|W|\ge N(I)^2\). The product \(W^\ast\) of the corresponding normalized minors then satisfies, by (3),
\[
 |W^\ast|=|N(\rho)|^{2/5}|W|\ge A^{4/5}.
 \tag{4}
\]

On the other hand, set \(\eta=P^{-2/3}\le1/10\). From \(|f_j(s)|\le(1+\eta)^{1/5}\) and
\(\lvert f'_j(s)\rvert\le(1-\eta)^{-4/5}/5\), differentiation in the second argument gives
\[
 |f_i(s_1)f_j(s_2)-f_j(s_1)f_i(s_2)|
 \le \frac25(1+\eta)^{1/5}(1-\eta)^{-4/5}|s_1-s_2|
 < \tfrac12 |s_1-s_2|.
\]
For the strict bound use the coarse factor \((2/5)(11/10)(10/9)=22/45\). Since \(c_i\le (1+P^{-2})p_i^5\), it follows that
\[
 |W^\ast|\le \tfrac18(T_1 T_2)^3 P^{-2}
 \le \tfrac12 A^{4/5}(1+P^{-2})^{2/5}< A^{4/5}.
\]
Contradiction to (4) forces one minor to vanish. Two conjugates of \(z_1/z_2\in K\) are then equal. As \(K\) has degree three, this ratio is rational. Its absolute norm is \(p_1/p_2\), so \(p_1=p_2\) by prime factorization and the ratio is \(\pm1\). The real normalized coordinate is positive for both hits, which gives ratio \(1\). Thus \(\gamma_1=\gamma_2\) and the hits agree. The factors for the fixed generators and root choices give \(5\cdot5^3=625\) in (1).

For \(A=B=1\), the factors \(u-w\) and \(u^2+uw+w^2\) have gcd dividing three, since \(\gcd(u,w)=1\). Their product is \(p^5\). At \(p\ge5\) the second factor is greater than one, so the first equals one. But \(u>p^{5/3}\) and \(w\le p\) make \(u-w>1\).

## Summing over the coefficients

Write the cube-free reduction of \(A^2B\) as \(a b^2\), with \(a,b\) squarefree and coprime. Then \(ab=\operatorname{rad}(AB)\). With \(\alpha^3=a b^2\), set \(\beta=\alpha^2/b\). The basis \(1,\alpha,\beta\) spans an order because \(\alpha^2=b\beta\), \(\alpha\beta=ab\), and \(\beta^2=a\alpha\). Its discriminant is \(-27(ab)^2\), by change of basis from \(1,\alpha,\alpha^2\). Hence \(D_K=|\operatorname{disc}(K)|\le27\operatorname{rad}(AB)^2\).

For each prime \(\ell\equiv2\bmod 3\) with \(\ell\nmid3AB\), the cube map on \(\mathbb F_\ell^\times\) is bijective. The cubic polynomial has a single linear factor, giving an unramified degree-one ideal of norm \(\ell\). It is not the extension of an ideal from \(\mathbb Q\), the only proper subfield. The primes used in this argument can be counted excluding only the ramified primes and 3, even if a different choice of pure cubic radicand is made. Indeed every rational prime \(\ell\ne3\) dividing \(ab\) is totally ramified: the valuation of any cube root of \(ab^2\), with \(v_\ell(\ell)=1\), is \(1/3\) or \(2/3\), forcing local ramification index three. Thus at most \(O(\log D_K)\) primes are excluded. The prime number theorem modulo three gives \(\gg_\xi D_K^\xi/\log(2D_K)\) eligible primes up to \(D_K^\xi\) for fixed \(\xi>0\) and large \(D_K\). Apply Ellenberg–Venkatesh's small-prime lemma with \(\xi<1/(2\cdot5\cdot(3-1))=1/20\) and let \(\xi\) approach \(1/20\). This gives
\[
 |\operatorname{Cl}(K)[5]|\ll_\varepsilon D_K^{9/20+\varepsilon}
 \ll_\varepsilon \operatorname{rad}(AB)^{9/10+\varepsilon}.
\]
For each squarefree \(R=\operatorname{rad}(AB)\le X\), there are \(4^{\omega(R)}\) options for the coprime cube-free pair \(A,B\). Use \(625\cdot5^{3\omega(A)}4^{\omega(R)}\ll_\varepsilon R^\varepsilon\) and sum over \(R\le X\) to obtain (2).

The threshold is \((10/21)/(19/10)=100/399\). The overall Carella condition on \(\operatorname{rad}(c)\) alone does not make the cube-free core's radical that small.

An arithmetic check is \(5^5+3^3=394\cdot2^3=3152\). For \(\theta^3=155236\), the degree-one prime over 5 is specified by \(\theta\equiv1\bmod5\), and \(N(788-3\theta)=394^2\cdot5^5\).

## Composite fifth bases in the nonsplit case

The same proof gives (1) with a factor of two for every integer \(p\in[P,2P]\) satisfying \(\gcd(c,p)=1\), provided \(A^2B\) is not a cube. For each rational prime \(\ell\mid p\), \(\ell\ne3\), the unique linear ideal above \(\ell\) has valuation \(5v_\ell(p)\), so its entire contribution enters \(\mathfrak a^5\) in place of \(\mathfrak p^5\).

If \(3\mid p\), view the three conjugates of \(\gamma\) in \(\overline{\mathbb Q}_3\), with \(v_3(3)=1\). Their pairwise differences have valuation \(1/2\) because \(3\nmid ABuw\) and \(v_3(1-\zeta_3)=1/2\). There is a unique conjugate with valuation above \(1/2\): at most one by the ultrametric inequality, and at least one since their valuations sum to \(5v_3(p)\). It is fixed by the local Galois group, so the corresponding conjugate of \(\theta\) belongs to \(\mathbb Q_3\). The other two conjugates generate \(\mathbb Q_3(\zeta_3)\) and have \(\gamma\)-valuation \(1/2\). Thus the degree-one ideal over 3 has valuation \(5v_3(p)-1\) in \((\gamma)\), and the ramified quadratic ideal over 3 has valuation one. Put the residue exponents four and one into \(\mathfrak b\), respectively, and put \(v_3(p)-1\) in the linear ideal of \(\mathfrak a\). This accounts for the extra factor of two in the count. The residual norm is now \(A^2\) or \(3^5 A^2\), and the latter only increases the lower bound for \(\lvert W^\ast\rvert\) in (4).

If a minor vanishes, \(z_1/z_2\in\mathbb Q\) still follows. Then \(\gamma_1/\gamma_2=(z_1/z_2)^5\) is rational, so \(u_1/w_1=u_2/w_2\). Each pair \((u_i,w_i)\) is coprime, which forces equality independently of the primality of \(p\).

The ideal-torsion estimate uses [Ellenberg–Venkatesh, §2.3, Lemma 3](https://math.stanford.edu/~akshay/research/sch.pdf). Fixed-coefficient finiteness follows from [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf). The dyadic comparison is with the [multiplicative count for the full window](multiplicative-sidon-fifth-power-windows.md).
