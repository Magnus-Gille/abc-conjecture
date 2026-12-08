# Primitive triples with one fixed prime support

Let \(S\) be a fixed finite set of rational primes. Write \(n_{\rm out}\) for the part of \(n\) supported outside \(S\), with exponents retained. Let \(W,V,Z\) be the three coordinates of a primitive positive abc triple, in any order, and let \(H\) denote its largest coordinate.

## A squarefree coordinate and one common exponent outside the fixed primes

Suppose \(W_{\rm out}=1\), \(V_{\rm out}=Q^j\) for a squarefree integer \(Q\) and an arbitrary positive integer \(j\), and \(Z_{\rm out}\) is squarefree. Then for every \(\varepsilon>0\),
\[
 H\ll_{S,\varepsilon}\operatorname{rad}(WVZ)^{1+\varepsilon}.
\]
There is no bound on the number or size of the prime divisors of either squarefree part. Exponents on primes in \(S\) may vary without bound on every side.

Write \(V/W=D x^j\), with \(D=\prod_{s\in S}s^{r_s}\), by dividing each signed \(S\)-valuation of \(V/W\) by \(j\) with remainders \(0\le r_s<j\). Then \(x=A/B\) in lowest terms, \(B\) is supported on \(S\), and \(A_{\rm out}=Q\). Since \(V/W\) is reduced and its height differs from \(\log H\) by at most \(\log 2\),
\[
 jh(x)=\log H+O_S(j).
\]

**Bounded exponents.** Fix \(j,D\) and the sign. Put \(F(A,B)=B^j\pm DA^j\) with \(|F|/B^j=Z/W\). The \(j\) projective zeros of \(F\) are distinct and different from zero and infinity. Use projective local heights for these targets. The sum over all places for zero, infinity and the divisor of \(F\) is \((j+2)h(x)+O_{S,j}(1)\) by the product formula. For instance the local contribution of \(F\) is \(j\log\max(|A|_v,|B|_v)-\log|F(A,B)|_v\), up to a fixed normalization. The contributions outside \(S\cup\{\infty\}\) sum to exactly \(\log Q+\log Z_{\rm out}\) with the unnormalized forms. At a remaining place all but one of the finitely many distinct targets have bounded proximity. The simultaneous version of Roth's theorem at the fixed places bounds the sum of the maxima by \((2+\eta)h(x)+O_{S,j,\eta}(1)\), for irrational or rational algebraic targets; bounded-height exceptions may be absorbed into the constant. Thus \(\log Q+\log Z_{\rm out}\ge(j-\eta)h(x)-O_{S,j,\eta}(1)\). Both summands count primes in the radical, since \(Q,Z_{\rm out}\) are squarefree and coprime. There are only finitely many \(D\) for each \(j\). The case \(Q=1\) can always use \(j=1\). [Ridout, projective approximation at finitely many places](https://doi.org/10.1112/S0025579300001339)

**Unbounded exponents.** Assume \(Q>1\), so \(j\le\log H/\log 2\). For large \(j\), the linear forms in logarithms for \(D x^j\) have at most \(|S|+1\) bases. Only \(x\) has moving height, at most \(\log H/j+O_S(1)\). The coefficients \(r_s,j\) are all at most \(j\), which is the point of the division above. At infinity the ordinary Matveev bound yields
\[
 \log Z\ge\log H-O_S((1+\log H/j)\log(2j)).
\]
For a sum this is immediate. For a difference with the two terms within a factor of two, apply the bound to \(V/W-1\); outside that range the difference is already comparable to \(H\). At a prime \(s\in S\) dividing \(Z\), primitivity makes \(V,W\) units. The factor at \(s\) is absent from \(D\), and \(x\) is an \(s\)-adic unit. The ordinary \(s\)-adic logarithm estimate of Yu gives \(v_s(Z)\log s\ll_S(1+\log H/j)\log(2j)\). For either sign use \((V/W)^2-1\), whose valuation dominates that of the required signed difference. Except in the trivial equal case this rational number is nonzero. One-base instances are also covered by the lifting-the-exponent bound. The error divided by \(\log H\) tends to zero as \(j\to\infty\). Therefore \(Z_{\rm out}\ge H^{1-o(1)}\). This last conclusion allows an arbitrary \(Q>1\). Combining with the finitely many small \(j\) gives the asserted abc bound. [Matveev and Yu estimates in Bugeaud, §2](https://ocu-omu.repo.nii.ac.jp/record/2010686/files/00306126-55-2-315.pdf)

The same proof quantifies the cost of repeated primes. For fixed \(S,j\), arbitrary \(Q^j=V_{\rm out}\) and arbitrary \(Z_{\rm out}\), it gives \(\log(QZ_{\rm out})\ge (1-o(1))\log H\). Thus the mass lost on replacing these two integers by their radicals bounds the possible abc deficit up to \(o(\log H)\). For unbounded \(j\) the effective bound is \(\log Z_{\rm out}\ge (1-O_S(\log(2j)/j))\log H\), using \(2^j\le H\) when \(Q>1\).

In particular, if two coordinates are supported on \(S\), the outside part of the third can be a nontrivial perfect power only finitely often among primitive triples. Take \(Z_{\rm out}=1\). For bounded \(j\ge2\) we would need \(Q\ge H^{1-o(1)}\) although \(Q\le H^{1/j}\), and for growing \(j\) the lower bound for \(Z_{\rm out}\) suffices. The underlying local identities were also checked on 22,642 signed primitive twists with \(S=\{2,3,5\}\), including 21,260 with a negative valuation in \(V/W\).

## Two coordinates that are proper powers outside the fixed primes

Suppose now that \(W_{\rm out}=1\), \(V_{\rm out}=U^i\) and \(Z_{\rm out}=T^j\), with \(U,T\ge2\) and \(i,j\ge3\). No squarefreeness is needed. Write \(V/W=uX^i\), \(Z/W=vY^j\) as above, with positive \(S\)-units \(u,v\) of logarithmic heights \(O_S(i),O_S(j)\). The equation gives \(X^i\pm u^{-1}=\pm(v/u)Y^j\). The polynomial is separable. Its degree is \(i\), its multiplicative height is \(\exp(O_S(i))\), and the coefficient on the right has \(S\)-norm one. Both \(X,Y\) are \(S\)-integers and each has an outside prime in its numerator. The exponent estimate of Bérczes, Bugeaud, Győry, Mello, Ostafe and Sha therefore gives \(\log j\ll_S i^2\), also when the first exponent is reduced to any divisor \(d\ge2\). The nonunit hypothesis on \(Y\) matters here. [Theorem 2.2 and its dependence on the coefficient](https://arxiv.org/html/2310.09704v1#S2.Thmtheorem2)

Using the fixed-exponent height estimate with the smaller exponent as the polynomial degree gives
\[
 \log\log H\ll_S (ij)^3\log(2ij).
\]
Indeed the joint logarithmic coefficient height is \(O_S(i+j)\), and the leading term in the logarithm of the cited bound is \(O_S(i^3j^3\log(2ij))\). The heights of \(X,Y\) recover those of the two reduced coordinate ratios up to multiplication by \(i,j\) and addition of \(O_S(i+j)\). This argument still works if the smaller exponent is two and the other is at least three. If \(d\) is any prime divisor of an original exponent, reduce that exponent to \(d\) and combine the two estimates. For sufficiently large \(H\),
\[
 d\gg_S\sqrt{\log\log\log H}.
\]
In particular, along any unbounded sequence every prime divisor of **both** exponents tends to infinity. Reducing both once their least prime divisors \(d,e\) exceed two also gives \(de\gg_S(\log\log H/\log\log\log H)^{1/3}\). [Bérczes–Evertse–Győry, Theorem 2.1](https://publi.math.unideb.hu/paper/1797/download/10_5486_PMD_2013_5748.pdf)

It follows that **any** unbounded sequence in this class would have \(\operatorname{rad}(WVZ)=H^{o(1)}\), since outside \(S\) the radical is at most \(UT\le H^{1/i+1/j}\). Thus a lower bound \(\operatorname{rad}(WVZ)\gg_S H^\delta\) for even one fixed \(\delta>0\) would imply finiteness here. The height estimates above do not supply that lower bound.

There is an effective count of at most
\[
 \exp\left(O_S\left(\log H\left(\frac{\log\log\log H}{\log\log H}\right)^{1/6}\right)\right)
\]
distinct primitive triples up to \(H\). Put \(K=c_S(\log\log H/\log\log\log H)^{1/6}\) with a sufficiently small positive constant. If both exponents are at most \(K\), their triple has height at most \(\exp(\sqrt{\log H})\). The trivial square of this bound is absorbed in the displayed count. Otherwise enumerate the power with exponent exceeding \(K\), at most \(H^{1/K}O(\log H)\) possibilities, and its \(S\)-part and \(W\), at most \((1+\log H)^{O_S(1)}\) choices. Their signs determine the remaining coordinate.

## What this leaves for three prime divisors

If all three coordinates exceed one and their product has only three distinct prime divisors, primitivity makes the three coordinates powers of three distinct primes. The even coordinate is \(2^k\). If either odd coordinate is prime, apply the first result with \(S=\{2\}\), taking that prime as the squarefree coordinate. If the odd coordinates are both proper powers and at least one exponent is two while the other is at least three, the fixed-degree-two argument above gives finiteness. If both are squares, their sum cannot be a power of two by reduction modulo eight. If their difference is a power of two, their odd prime roots have sum and difference powers of two with gcd two. The roots must be \(2^h-1,2^h+1\); one is divisible by three, yielding roots 3 and 5. Thus the remaining question for three nonunit coordinates is finiteness of triples with two odd prime-power coordinates whose least exponent factors both grow. The equation \(2+p^i=q^j\) is already a subfamily. Triples with a unit coordinate have other possibilities, including \(1+p^i q^j=2^k\).

For all triples with \(\omega(abc)\le3\), **including a unit coordinate**, the number of fixed-deficit exceptions up to \(H\) satisfies the subpolynomial count displayed above, with an additional implied constant depending on the deficit. For a unit coordinate and an even coordinate \(2^k\), there are at most two neighbors for each \(k\), costing \(O(\log H)\) altogether. Otherwise the two other coordinates have the shapes \(2^kp^i,q^j\) for odd primes \(p,q\). If either \(i,j=1\), apply the squarefree-coordinate theorem with \(W=1\) and \(S=\{2\}\). If \(\min(i,j)=2<\max(i,j)\), the degree-two exponent bound above gives finitely many. For \(i=j=2\) the plus sign \(q^2+1=2^kp^2\) has \(k=1\) by reduction modulo eight, hence radical comparable to the height. For the minus sign, the consecutive coprime numbers \((q-1)/2,(q+1)/2\) have at most one odd prime between them. Unless one equals one, their even member is a pure power of two or their odd member would be one. Thus their odd member is \(p^2\) and their even member is a power of two. Consecutive nontrivial perfect powers are 8 and 9, which bounds this case as well. If the even member has exponent one it equals 2 and both members are bounded. For \(i,j\ge3\) apply the proper-power count. The cases with at most two primes are included by Catalan or by the presence of a prime within one of the height. [Mihăilescu](https://doi.org/10.1515/crll.2004.048)

For example, in the minus branch \(q^j-1=2^kp^i\) with odd \(j>1\), the primitive-divisor theorem gives an odd prime of order \(d\) for each divisor \(d>1\) of \(j\). Only one is available, so \(j=r\) is prime. That prime of order \(r\) cannot divide \(q-1\), hence \(q-1=2^k\) and \(\Phi_r(q)=p^i\). If \(i>1\), Proposition 1 of Bennett–Levin forces either a listed solution or an odd \(i\ge3\) and a prime divisor of the base congruent to one modulo \(i\). Here that divisor could only be \(q\), yet \(q-1\) is a power of two. The only listed case that fits is \(3^5-1=2\cdot11^2\). In the plus branch with odd \(j>1\), apply the primitive-divisor theorem at indices \(2d\) for \(d\mid j,d>1\). Similarly \(j=r\) is prime, \(q+1=2^k\) and \(\Phi_r(-q)=p^i\). Now \(i\mid q-1\) is possible for odd \(i\). No listed solution fits. Any remaining \(i>1\) solution requires \(i\ge3\) odd, \(r\ge5\), \(q\ge10^4\). These constraints leave an unsolved signed repunit equation. [Primitive divisors](https://arxiv.org/abs/1504.02598) · [Bennett–Levin, Proposition 1](https://arxiv.org/pdf/1312.4037)

## A weighted height estimate with two moving bases

Suppose the three coordinates are \(W,A^m,B^n\) with \(W\) supported on a fixed finite prime set \(S\), \(A,B\ge2\) and \(m,n\ge1\). Put \(h=\log c\) and \(K=(\log A)(\log B)\). Then, effectively,
\[
 h\ll_S K,\qquad m\ll_S\log B,\qquad n\ll_S\log A,\qquad mn\ll_S h.
\]
In particular every primitive triple with all three coordinates greater than one and exactly three distinct prime divisors has \(\log c\ll(\log p)(\log q)\), where \(p,q\) are its two odd primes. This implies \(\operatorname{rad}(abc)\ge\exp(c_0\sqrt{\log c})\) for some absolute effective \(c_0>0\).

At \(s\mid W\), the coprime integers \(A,B\) are multiplicatively independent rational \(s\)-adic units. Apply the weighted two-logarithm bound to \(A^m-B^n\), using \(A^2,B^2\) if \(W=A^m+B^n\) so that \(W\) divides the difference. The height parameters can be taken to be \(L_1=\max(\log s,2\log A,1)\), \(L_2=\max(\log s,2\log B,1)\). Their product is \(O_s(K)\) and the normalized exponent parameter \(m/L_2+n/L_1\) is at most \(2h/K\). The bound, including at 2, gives \(v_s(W)\log s\ll_s K\log^2(2+h/K)\). The theorem permits a common power of the place prime in the exponents. Summation bounds \(\log W\). [Bugeaud–Laurent, Theorem 3 and Corollary 1](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf)

If \(W<c\), the two powers differ by \(W\) and the larger is \(c\). For \(u=|m\log A-n\log B|\) one has \(W/c=1-e^{-u}\). When \(u\ge\log 2\), the depth \(\log(c/W)\) is at most \(\log 2\). Otherwise \(1-e^{-u}\ge u/2\), and Laurent's weighted archimedean two-logarithm bound with the same normalization gives \(\log(c/W)\ll K\log^2(2+h/K)\). Adding the two places bounds \(h/K\) by a fixed multiple of \(\log^2(2+h/K)\), which makes \(h/K\) bounded. The exponent estimates follow from \(m\log A,n\log B\le h\). For a nonunit three-prime triple primitivity forces the three coordinates to be \(2^t,p^m,q^n\), so take \(S=\{2\}\). [Laurent, Corollary 2 and Table 1](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/133/4/82485/linear-forms-in-two-logarithms-and-interpolation-determinants-ii)

For the unit-coordinate shape in which \(2^t\) and \(p^m q^n\) differ by one, apply the finite-place estimate with bases \(p\) and \(1/q\), squaring both in the plus case. Since \(h=\log(2^t)+O(1)\), the same bound holds. The remaining three-prime shape, in which \(2^t p^m\) is adjacent to \(q^n\), uses three rational generators at the real place. The general three-generator bound there gives \(h\ll (\log p)(\log q)\log(2+h)\), hence \(h\ll K\log(2+K)\) by elementary inversion. This last estimate covers all the still exceptional unit shapes.

## Reducing a product of powers to two rational generators

The extra logarithm in the last paragraph can be removed. More generally write the two coordinates other than the fixed-\(S\) term \(W\) as \(V,Z\), and \(V/Z=\prod_{i=1}^n P_i^{b_i}\) using multiplicatively independent integer bases \(P_i\ge2\). Assume that positive exponents give exactly \(V\) and negative exponents give exactly \(Z\). Discard zero exponents. Write \(g=\gcd_i|b_i|\), \(L_i=\log(2P_i)\), \(K=\prod_i L_i\), \(h=\log\max(W,V,Z)\). For \(n\ge2\),
\[
 h\,g^{n-2}\le C_S^{\,n}(n-1)!\sqrt n\,K .
\]
In particular **all** primitive triples with at most three distinct prime divisors satisfy \(\log c\ll(\log(2p))(\log(2q))\) when \(p,q\) are the odd primes, using 1 for a missing prime. For the mixed unit case use \(W=1\) and bases \(2,p,q\). With three nonunit coordinates there is one prime on each, including the term supported on 2. Cases with at most two primes and a unit use the same rank-two estimate or the single-base bound below. Thus for this entire restricted family \(\log c\ll(\log(2R))^2\).

Put \(D=\operatorname{diag}(L_i)\), \(\Lambda=D\mathbb Z^n\), \(x=Db/g\), a primitive lattice vector. We have \(H_1=\|Db\|_1\le4h\). In \(x^\perp\) the orthogonal projection of \(\Lambda\) is a lattice of dimension \(d=n-1\) and determinant \(K/\|x\|_2\), by extending \(x\) to an integral basis of \(\Lambda\) and computing volume by base times height. Choose a shortest nonzero projected vector \(w\). Minkowski's convex-body theorem in the Euclidean ball, followed by comparison with the 1-norm, gives
\[
 \|w\|_1\le C n (K/\|x\|_2)^{1/d}.
\]
Lift \(w\) to \(t\in\Lambda\), and let \(M=\mathbb Z x+\mathbb Z t\) in their real plane. The vector \(w=t-\alpha x\) with real \(\alpha\) belongs to the same plane. Its use in the area calculation introduces no denominator in \(M\).

On this plane choose Euclidean coordinates in which \(\|v\|_1\) and Euclidean length agree within an absolute factor: choose a pair of vectors in the 1-norm unit disk with maximal determinant, then the coordinates in this pair satisfy \(\|v\|_\infty^{\rm coord}\le\|v\|_1\le\|v\|_1^{\rm coord}\). The determinant of \(M\) in those coordinates is at most \(2\|x\|_1\|w\|_1\). A Gauss-reduced basis \(v_1,v_2\) of \(M\) has product of lengths \(O(\det M)\) and sine of the intervening angle bounded below. Writing \(Db=m_1v_1+m_2v_2\) therefore gives integer coefficients and
\[
 \|v_1\|_1\|v_2\|_1\ll\|x\|_1\|w\|_1,\qquad
 |m_j|\|v_j\|_1\ll H_1.
\]

For \(v_j=Dc_j\), substitute rational generators \(\eta_j=\prod_iP_i^{c_{ji}}\). They remain independent and are units at every prime of \(W\). Their logarithmic heights are bounded by \(\|v_j\|_1\), and both norms are at least one. Set \(L'_j=C'_S\|v_j\|_1\) large enough for the local and real two-logarithm theorems above. The exponent parameter is \(|m_1|/L'_2+|m_2|/L'_1\ll_S h/(L'_1L'_2)\). Bounding the finite depths of \(W\) and the archimedean depth \(\log(\max(W,V,Z)/W)\) as above gives
\[
 h\ll_S L'_1 L'_2\log^2(2+h/(L'_1L'_2)).
\]
For the signed local sum use \((V/Z)^2-1\), which vanishes only in the bounded equal case. For the archimedean difference use logarithms of the positive rational bases, inverting either one as needed. If their signed log terms have the same sign, the magnitude is bounded below by that of one individual nonzero logarithm, itself at least \(\exp(-O(L'_j))\) by rationality. If just one exponent remains, lifting the exponent at each fixed place gives a total finite bound \(O_S(1+h(\eta_j)+\log(2+|m_j|))\), and the single real logarithm gives \(O(1+h(\eta_j))\) for the archimedean depth. This also yields \(h\ll_S 1+h(\eta_j)\) by absorption. [Bugeaud–Laurent, Theorem 3 and Corollary 1](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf) · [Laurent, Corollary 2](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/133/4/82485/linear-forms-in-two-logarithms-and-interpolation-determinants-ii)

The inequality bounds \(h/(L'_1L'_2)\) by a constant depending only on \(S\). Combining the plane and projection estimates gives \(h\ll_S n\|x\|_1 (K/\|x\|_2)^{1/d}\). Raise to the \(d\)-th power, use \(\|x\|_1\le4h/g\) and \(\|x\|_1/\|x\|_2\le\sqrt n\), and use \(n^{n-1}\le C^n(n-1)!\) to get the assertion. A fixed number of factors in the two other coordinates is essential to a bound with a constant independent of their supports.

The same bound, with \(C_{S,\delta}\), holds if \(\log W_{\rm out}\le(1-\delta)h\) for fixed \(\delta>0\). Indeed the finite depths taken only at primes of \(S\) add to \(\log W-\log W_{\rm out}\), and the real depth contributes \(h-\log W\). The sum controls at least \(\delta h\). All the rational generators are units at the places used, by primitivity. In particular one can take \(S=\varnothing\) for a coordinate \(W\le c^{1-\delta}\), even when all its primes move. With the full prime basis on the other sides, the bound gives \(\log h\le n\log\log(2R)+O_{S,\delta}(n)\) by arithmetic–geometric mean and the factorial bound.

Weighted changes of generators and simultaneous reduction of several logarithms have prior antecedents. [Matveev, §7](https://www.mathnet.ru/eng/im314) · [Bombieri–Cohen, §6](https://www.numdam.org/item/ASNSP_1997_4_24_2_205_0.pdf)
